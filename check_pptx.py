"""Run with python-pptx installed; MECHA_RENDER_PYTHON may select browser runtime."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch
from io import BytesIO
import zipfile
import deck_pptx as core
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE
from pptx.util import Inches

ROOT = Path(__file__).resolve().parent

def run(*args):
    result = subprocess.run([sys.executable, str(ROOT / 'deck.py'), *map(str, args)], capture_output=True, text=True)
    assert result.returncode == 0, (args, result.stdout, result.stderr)
    print(result.stdout.strip())


def security_checks(tmp, source):
    prs = Presentation(source)
    out = tmp / 'protected.pdf'
    out.write_bytes(b'original output')
    backup = tmp / 'protected.backup'
    backup.write_bytes(b'older backup')

    def fail(*args, **kwargs):
        raise OSError('injected failure')

    def expect_failure(action, error=OSError):
        try:
            action()
        except error:
            return
        raise AssertionError('Expected failure')

    # Serialization failure must precede backup or original mutation.
    pptx = tmp / 'protected.pptx'
    pptx.write_bytes(source.read_bytes())
    original = pptx.read_bytes()
    with patch.object(prs, 'save', side_effect=OSError('injected save failure')):
        with patch('deck.backup', side_effect=fail):
            expect_failure(lambda: core.save(prs, pptx))
    assert pptx.read_bytes() == original and backup.read_bytes() == b'older backup'
    # Replacement failures preserve original and exact-byte new backup; no temp leaks.
    def copy_backup(path):
        shutil.copyfile(path, backup)
    before = set(tmp.iterdir())
    with patch('deck.backup', side_effect=copy_backup), patch.object(core.os, 'replace', side_effect=fail):
        expect_failure(lambda: core.save(prs, pptx))
    assert pptx.read_bytes() == original and backup.read_bytes() == original
    assert set(tmp.iterdir()) == before
    with patch('deck.backup', side_effect=copy_backup), patch.object(core.os, 'replace', side_effect=fail):
        expect_failure(lambda: core.export(prs, out))
    assert out.read_bytes() == backup.read_bytes() == b'original output'
    assert set(tmp.iterdir()) == before

    # Malicious gradient and text colors survive ZIP serialization, then are rejected.
    for location in ('gradient', 'text'):
        for value in ('FFFFFF" onmouseover="window.executed=1', '12345', '1234567', 'GG0000', ''):
            evil = Presentation(source)
            slide = evil.slides[0]
            colors = slide._element.xpath('.//p:bg//a:srgbClr' if location == 'gradient' else './/a:solidFill/a:srgbClr')
            assert colors
            colors[0].set('val', value)
            data = BytesIO()
            evil.save(data)
            loaded = Presentation(BytesIO(data.getvalue()))
            expect_failure(lambda: core.export(loaded, out.with_suffix('.html')), ValueError)
            expect_failure(lambda: core.export(loaded, out), ValueError)
            assert out.read_bytes() == b'original output'
    assert not out.with_suffix('.html').exists()

    # In-process remove/add must reject collision without changing the package.
    unsafe = Presentation(source)
    node = unsafe.slides._sldIdLst[1]
    unsafe.part.drop_rel(node.rId)
    unsafe.slides._sldIdLst.remove(node)
    paths = [str(s.part.partname) for s in unsafe.slides]
    expect_failure(lambda: core.add(unsafe, 'content'), ValueError)
    assert [str(s.part.partname) for s in unsafe.slides] == paths
    data = BytesIO()
    unsafe.save(data)
    with zipfile.ZipFile(data) as archive:
        assert len(archive.namelist()) == len(set(archive.namelist()))

    # Actual browser route rejects network and secondary local-file requests.
    for resource in ('ht' + 'tp://127.0.0.1:9/blocked', source.as_uri()):
        html = tmp / 'network.html'
        html.write_text('<img src="' + resource + '">')
        result = subprocess.run([os.environ.get('MECHA_RENDER_PYTHON', sys.executable),
                                 str(ROOT / 'deck_pptx.py'), '--render', str(html), str(out), '1'],
                                capture_output=True, text=True)
        assert result.returncode != 0 and 'External resource rejected' in result.stderr, result.stderr
        assert out.read_bytes() == b'original output'
    print('PASS: serialized malicious gradient/text colors rejected; offline PDF; failed PPTX/PDF writes preserve bytes and clean temps; remove/add path collision rejected')


def main():
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / 'source.pptx'
        run('new', source)
        prs = Presentation(str(source))
        assert len(prs.slides) == 6
        assert abs(prs.slide_width / prs.slide_height - 16 / 9) < .001
        assert any(s.has_chart for slide in prs.slides for s in slide.shapes)
        for slide in prs.slides:
            assert any(s.has_text_frame and s.text for s in slide.shapes)
            assert slide._element.xpath('.//p:bg//a:gradFill')
            for s in slide.shapes:
                assert not (s.left < Inches(.05) and s.width < Inches(.35) and s.height > Inches(7))
                assert s.shape_type != MSO_SHAPE_TYPE.PICTURE
        security_checks(Path(tmp), source)
        # User-like, non-MechaDeck presentation; edits operate on a copy.
        user = Presentation()
        slide = user.slides.add_slide(user.slide_layouts[6])
        box = slide.shapes.add_textbox(Inches(1), Inches(1), Inches(6), Inches(2))
        box.text = 'User-owned content'
        sentinel = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(6), Inches(1))
        sentinel.text = 'Untouched content'
        untouched_xml = sentinel._element.xml
        advanced = user.slides.add_slide(user.slide_layouts[6])
        # Native chart plus embedded workbook on an untouched slide.
        from pptx.chart.data import CategoryChartData
        from pptx.enum.chart import XL_CHART_TYPE
        data = CategoryChartData()
        data.categories = ['Synthetic A', 'Synthetic B']
        data.add_series('Synthetic', [17, 29])
        chart = advanced.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(1), Inches(1), Inches(5), Inches(4), data).chart
        chart_xml = chart.part.blob
        workbook = chart.part.chart_workbook.xlsx_part.blob
        original = Path(tmp) / 'user.pptx'
        user.save(str(original))
        before = original.read_bytes()
        copy = Path(tmp) / 'copy.pptx'
        shutil.copy2(original, copy)
        prefix = ('--deck', copy)
        run(*prefix, 'list')
        run(*prefix, 'set-text', 1, box.shape_id, 'Updated content')
        preserved = Presentation(copy).slides[1].shapes[0].chart
        assert preserved.part.blob == chart_xml
        assert preserved.part.chart_workbook.xlsx_part.blob == workbook
        print('PASS: untouched advanced chart XML and embedded workbook preserved')
        run(*prefix, 'add', 2, 'two-column')
        run(*prefix, 'move', 2, 3)
        run(*prefix, 'remove', 2)
        assert Presentation(str(copy)).slides[0].shapes[1]._element.xml == untouched_xml
        run(*prefix, 'theme', 'all')
        run(*prefix, 'bg', 'all', 'light')
        edited = Presentation(str(copy))
        assert len(edited.slides) == 2
        assert edited.slides[0].shapes[0].text == 'Updated content'
        assert original.read_bytes() == before
        run('--deck', source, 'export', Path(tmp) / 'deck.html')
        run('--deck', source, 'export', Path(tmp) / 'deck.pdf')
        # Export subprocess verifies page count using PyMuPDF.
        assert (Path(tmp) / 'deck.pdf').read_bytes().startswith(b'%PDF')
    print('PASS: 6 editable gradient slides; native chart; no left rail; copy edit/add/remove/move/theme; HTML/PDF export and PDF page count')

if __name__ == '__main__':
    main()
