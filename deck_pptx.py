"""Native editable PPTX core. Imported lazily by deck.py; no browser needed for editing."""
from copy import deepcopy
from io import BytesIO
from pathlib import Path
import base64
import json
import os
import re
import tempfile
from html import escape

# Render subprocess can use a separate environment without python-pptx.
if __name__ == '__main__':
    import sys
    if len(sys.argv) != 5 or sys.argv[1] != '--render':
        sys.exit('Use deck.py export')
    from playwright.sync_api import sync_playwright
    import pymupdf
    with sync_playwright() as p:
        b = p.chromium.launch()
        source_uri = Path(sys.argv[2]).resolve().as_uri()
        context = b.new_context(java_script_enabled=False, service_workers='block')
        blocked = []

        def offline(route):
            if route.request.url == source_uri and route.request.is_navigation_request():
                route.continue_()
            else:
                blocked.append(route.request.url)
                route.abort()

        context.route('**/*', offline)
        page = context.new_page()
        page.goto(source_uri)
        data = page.pdf(prefer_css_page_size=True, print_background=True)
        b.close()
        if blocked:
            sys.exit('External resource rejected during PDF render')
    with pymupdf.open(stream=data, filetype='pdf') as pdf:
        if len(pdf) != int(sys.argv[4]):
            sys.exit('PDF page count mismatch')
    Path(sys.argv[3]).write_bytes(data)
    sys.exit(0)

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls, qn
from pptx.util import Inches, Pt

CORE = ('cover', 'section', 'content', 'two-column', 'chart', 'timeline', 'closing')
DEFAULT = 'cover,section,content,chart,timeline,closing'
PALETTES = {'navy': ('06152D', '0A2F68'), 'blue-red': ('0A2F68', '661E39'),
            'light': ('FFFFFF', 'ECEFF6')}


def gradient(slide, kind):
    fill = slide.background.fill
    fill.gradient()
    fill.gradient_angle = 325
    for stop, color in zip(fill.gradient_stops, PALETTES[kind]):
        stop.color.rgb = RGBColor.from_string(color)


def text(slide, name, value, x, y, w, h, size=22, color='FFFFFF', bold=False):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    shape.name = name
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    tf.text = value
    for p in tf.paragraphs:
        p.font.name = 'Arial'
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = RGBColor.from_string(color)
        p.space_after = Pt(12)
    return shape


def add(prs, kind, title=None):
    if kind not in CORE:
        raise ValueError('Unknown core layout: ' + kind)
    # Empty layout avoids inheriting decorative master objects in user files.
    layout = min(prs.slide_layouts, key=lambda l: len(l.placeholders))
    # python-pptx uses count + 1, which can collide after an in-process removal.
    candidate = f'/ppt/slides/slide{len(prs.slides) + 1}.xml'
    if any(str(part.partname) == candidate for part in prs.part.package.iter_parts()):
        raise ValueError('Unsafe slide path after removal; save and reopen before adding')
    slide = prs.slides.add_slide(layout)
    for s in list(slide.shapes):
        s._element.getparent().remove(s._element)
    slide._element.set('showMasterSp', '0')
    dark = kind in ('cover', 'section', 'closing')
    gradient(slide, 'blue-red' if dark else 'light')
    ink = 'FFFFFF' if dark else '0A2F68'
    titles = {'cover': 'A clearer path forward', 'section': 'From insight to action',
              'content': 'Focus on the next decision', 'two-column': 'Evidence and next steps',
              'chart': 'Progress, measured consistently', 'timeline': 'A practical delivery sequence',
              'closing': 'Agree the next step'}
    text(slide, 'MechaDeck label', 'MECHADECK  /  FICTIONAL WORKSHOP', .65, .45, 11.8, .4, 11, ink)
    hero = kind in ('cover', 'section', 'closing')
    text(slide, 'Title', title or titles[kind], .65, 2.1 if hero else 1.05,
         11.6, 1.8 if hero else 1.1, 42 if hero else 29, ink, True)
    if hero:
        text(slide, 'Subtitle', 'A fictional example. Replace with approved content.', .68, 4.35, 9.4, 1, 20, 'FFFFFF')
    elif kind == 'content':
        text(slide, 'Body', '• Establish a shared baseline\n• Test one focused improvement\n• Review evidence before scaling', .7, 2.7, 11.6, 3.4, 25, '1B2333')
    elif kind == 'two-column':
        text(slide, 'Evidence', 'What we know\nA fictional pilot suggests a simpler process can help.', .7, 2.65, 5.4, 3.5, 24, '1B2333')
        text(slide, 'Next steps', 'What we will test\nDefine an owner, a measure and a review date.', 7, 2.65, 5.4, 3.5, 24, '1B2333')
    elif kind == 'chart':
        data = CategoryChartData()
        data.categories = ['Pilot A', 'Pilot B', 'Pilot C']
        data.add_series('Fictional completion (%)', [35, 58, 76])
        chart = slide.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(.8), Inches(2.55),
                                       Inches(11.7), Inches(3.9), data).chart
        chart.font.name = 'Arial'
        chart.font.size = Pt(16)
        chart.has_legend = False
        chart.value_axis.minimum_scale = 0
        chart.value_axis.maximum_scale = 100
        chart.plots[0].has_data_labels = True
        chart.plots[0].data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
        chart.series[0].format.fill.solid()
        chart.series[0].format.fill.fore_color.rgb = RGBColor.from_string('0B59C8')
        chart.series[0].format.line.fill.background()
    elif kind == 'timeline':
        for i, (label, body) in enumerate([('01 / Align', 'Agree the baseline'), ('02 / Test', 'Run a focused pilot'), ('03 / Learn', 'Review the evidence')]):
            x = .7 + i * 4.05
            box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(2.85), Inches(3.75), Inches(2.6))
            box.name = 'Timeline panel ' + str(i + 1)
            box.fill.solid()
            box.fill.fore_color.rgb = RGBColor.from_string('FFFFFF')
            box.line.color.rgb = RGBColor.from_string('D5DEEB')
            text(slide, label, label, x + .22, 3.15, 3.3, .6, 24, '0A2F68', True)
            text(slide, body, body, x + .22, 4.05, 3.3, 1, 20, '4D5B70')
    text(slide, 'Footer', 'FICTIONAL DATA  •  Replace before presenting', .68, 6.95, 11.8, .3, 10, ink)
    # Fit core coordinates to the existing deck without changing its page size.
    sx, sy = prs.slide_width / Inches(13.333333), prs.slide_height / Inches(7.5)
    for s in slide.shapes:
        s.left, s.top = round(s.left * sx), round(s.top * sy)
        s.width, s.height = round(s.width * sx), round(s.height * sy)
    return slide


def save(prs, path):
    from deck import backup
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = BytesIO()
    prs.save(data)  # Serialize before touching the original.
    if path.exists():
        backup(path)
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix='.' + path.name, suffix='.tmp')
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data.getvalue())
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    print(f'OK: {path} ({len(prs.slides)} slides)')


def index(value, length):
    n = int(value)
    if not 1 <= n <= length:
        raise ValueError(f'Position must be 1..{length}')
    return n - 1


def replace_text(shape, value):
    if not shape.has_text_frame:
        raise ValueError('Shape has no text frame; choose a text shape from list')
    # Preserve the first paragraph/run formatting; the selected frame becomes plain text.
    p = shape.text_frame.paragraphs[0]
    props = deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    shape.text_frame.clear()
    p = shape.text_frame.paragraphs[0]
    run = p.add_run()
    run.text = value
    if props is not None:
        run._r.insert(0, props)


def theme(slide):
    # Deliberately local: no shared master mutation, no removal/replacement of user objects.
    gradient(slide, 'light')
    for shape in slide.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                p.font.name = 'Arial'
                for r in p.runs:
                    r.font.name = 'Arial'


def dispatch(a):
    if a.cmd == 'new':
        out = Path(a.out)
        if not out.suffix:
            out = out.with_suffix('.pptx')
        if out.exists() and not a.force:
            raise ValueError('Output exists; use --force to back it up and replace it')
        kinds = (a.slides or DEFAULT).split(',')
        if not kinds or any(k not in CORE for k in kinds):
            raise ValueError('Core layouts: ' + ','.join(CORE))
        prs = Presentation()
        prs.slide_width, prs.slide_height = Inches(13.333333), Inches(7.5)
        prs.core_properties.author = ''
        prs.core_properties.last_modified_by = ''
        prs.core_properties.title = a.title or 'MechaDeck fictional workshop'
        for i, kind in enumerate(kinds):
            add(prs, kind, a.title if i == 0 else None)
        save(prs, out)
        return
    path = Path(a.deck)
    prs = Presentation(path)
    if a.cmd == 'list':
        for i, slide in enumerate(prs.slides, 1):
            print(f'Slide {i}')
            for s in slide.shapes:
                value = s.text if s.has_text_frame else ('[native chart]' if s.has_chart else '[non-text]')
                print(f'  shape {s.shape_id}: {s.name!r} {value!r}')
        return
    if a.cmd == 'set-text':
        slide = prs.slides[index(a.n, len(prs.slides))]
        s = next((s for s in slide.shapes if s.shape_id == int(a.selector)), None)
        if s is None:
            raise ValueError('Shape ID not found; use list')
        replace_text(s, a.text)
    elif a.cmd == 'add':
        pos = index(a.pos, len(prs.slides) + 1)
        add(prs, a.id)
        ids = prs.slides._sldIdLst
        node = ids[-1]
        ids.remove(node)
        ids.insert(pos, node)
    elif a.cmd == 'remove':
        if len(prs.slides) < 2:
            raise ValueError('Keep at least one slide')
        node = prs.slides._sldIdLst[index(a.n, len(prs.slides))]
        prs.part.drop_rel(node.rId)
        prs.slides._sldIdLst.remove(node)
    elif a.cmd == 'move':
        i, j = index(a.src, len(prs.slides)), index(a.dst, len(prs.slides))
        ids = prs.slides._sldIdLst
        node = ids[i]
        ids.remove(node)
        ids.insert(j, node)
    elif a.cmd in ('bg', 'theme'):
        targets = list(prs.slides) if a.target == 'all' else [prs.slides[index(a.target, len(prs.slides))]]
        if a.cmd == 'bg' and a.kind not in PALETTES:
            raise ValueError('PPTX backgrounds: ' + ','.join(PALETTES))
        for slide in targets:
            theme(slide) if a.cmd == 'theme' else gradient(slide, a.kind)
    elif a.cmd in ('export', 'pdf'):
        out = Path(a.out) if a.out else path.with_suffix('.pdf')
        if out.resolve() == path.resolve():
            raise ValueError('Export must not overwrite source PPTX')
        export(prs, out)
        return
    else:
        raise ValueError('PPTX supports new/list/set-text/add/remove/move/bg/theme/export/pdf')
    save(prs, path)


def export(prs, out):
    """Semantic export from current PPTX, not a PowerPoint renderer. Fail on unsupported objects."""
    from deck import backup, write_atomic
    if out.suffix.lower() not in ('.html', '.pdf'):
        raise ValueError('Export output must end in .html or .pdf')
    # OOXML is untrusted, including values python-pptx does not parse itself.
    for part in prs.part.package.iter_parts():
        element = getattr(part, '_element', None)
        if element is not None:
            for color in element.iter():
                if color.tag == qn('a:srgbClr'):
                    if re.fullmatch(r'[0-9A-Fa-f]{6}', color.get('val', '')) is None:
                        raise ValueError('Invalid OOXML color: expected exactly six hex digits')
    slides = []
    warnings = []
    for i, slide in enumerate(prs.slides, 1):
        nodes = []
        for s in slide.shapes:
            if s.shape_type == MSO_SHAPE_TYPE.GROUP:
                raise ValueError(f'Slide {i}: group export unsupported; ungroup a copy in PowerPoint first')
            x, y = s.left / prs.slide_width * 960, s.top / prs.slide_height * 540
            w, h = s.width / prs.slide_width * 960, s.height / prs.slide_height * 540
            style = f'left:{x:.2f}px;top:{y:.2f}px;width:{w:.2f}px;height:{h:.2f}px;'
            body = ''
            if s.has_chart:
                # Native chart data is retained, not a screenshot. Arbitrary chart geometry is not reproduced.
                chart = s.chart
                categories = [c.label for c in chart.plots[0].categories]
                body = '<table><caption>Chart data (semantic export)</caption><thead><tr><th>Series</th>' + ''.join(f'<th>{escape(c)}</th>' for c in categories) + '</tr></thead><tbody>'
                for series in chart.series:
                    body += '<tr><th>' + escape(series.name) + '</th>' + ''.join(f'<td>{escape(str(v))}</td>' for v in series.values) + '</tr>'
                body += '</tbody></table>'
                warnings.append(f'Slide {i}: chart exported as data table')
            elif s.has_table:
                body = '<table>' + ''.join('<tr>' + ''.join('<td>' + escape(c.text) + '</td>' for c in row.cells) + '</tr>' for row in s.table.rows) + '</table>'
            elif s.shape_type == MSO_SHAPE_TYPE.PICTURE:
                if any((s.crop_left, s.crop_top, s.crop_right, s.crop_bottom)):
                    raise ValueError(f'Slide {i}: cropped picture export unsupported')
                body = f'<img alt="{escape(s.name, quote=True)}" src="data:{escape(s.image.content_type, quote=True)};base64,{base64.b64encode(s.image.blob).decode()}">'
            elif s.has_text_frame:
                for p in s.text_frame.paragraphs:
                    size = p.font.size
                    color = None
                    try:
                        if p.font.color.type is not None:
                            color = str(p.font.color.rgb)
                    except AttributeError:
                        pass
                    if p.runs:
                        size = p.runs[0].font.size or size
                        c = p.runs[0].font.color
                        if c.type is not None:
                            try:
                                color = str(c.rgb)
                            except AttributeError:
                                pass
                    fs = size.pt if size else 18
                    bold = p.font.bold or (p.runs and p.runs[0].font.bold)
                    body += f'<p style="font-size:{fs:.2f}px;font-weight:{700 if bold else 400};color:#{escape(color or "1B2333", quote=True)}">{escape(p.text)}</p>'
                if s.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
                    style += 'background:#fff;border:1px solid #d5deeb;border-radius:7px;'
            else:
                raise ValueError(f'Slide {i}: unsupported shape {s.name!r}; export in PowerPoint for full fidelity')
            nodes.append(f'<div class="object" style="{escape(style, quote=True)}">{body}</div>')
        # Read explicit gradient stops without changing inherited source backgrounds.
        stops = slide._element.xpath('.//p:bg//a:gs/a:srgbClr')
        bg = ('linear-gradient(125deg,' + ','.join('#' + e.get('val') for e in stops) + ')') if stops else '#fff'
        if not stops:
            warnings.append(f'Slide {i}: inherited/non-gradient background approximated as white')
        slides.append(f'<section aria-label="Slide {i}" style="background:{escape(bg, quote=True)}">' + ''.join(nodes) + '</section>')
    html = '<!doctype html><html lang="en"><meta charset="utf-8"><title>MechaDeck PPTX export</title><style>body{margin:0;background:#ddd;font-family:Arial,sans-serif}section{position:relative;width:960px;height:540px;overflow:hidden;margin:20px auto;break-after:page}.object{position:absolute;box-sizing:border-box;overflow:hidden}p{white-space:pre-wrap;margin:0 0 12px;line-height:1.25}p:last-child{margin-bottom:0}img{width:100%;height:100%}table{border-collapse:collapse;width:100%;font-size:18px;background:#fff;color:#1b2333}th,td{text-align:left;border-bottom:1px solid #d5deeb;padding:12px}caption{text-align:left;padding:12px}@page{size:960px 540px;margin:0}@media print{body{background:#fff}section{margin:0;print-color-adjust:exact;-webkit-print-color-adjust:exact}}</style><body>' + ''.join(slides) + '</body></html>'
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.suffix.lower() == '.html':
        if out.exists():
            backup(out)
        write_atomic(out, html)
    else:
        # Optional second interpreter permits a separate browser environment; never shell-evaluate it.
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / 'deck.html'
            source.write_text(html, encoding='utf-8')
            result = Path(tmp) / 'deck.pdf'
            subprocess.run([os.environ.get('MECHA_RENDER_PYTHON', sys.executable), str(Path(__file__).resolve()),
                            '--render', str(source), str(result), str(len(slides))], check=True)
            if out.exists():
                backup(out)
            fd, name = tempfile.mkstemp(dir=out.parent, suffix='.tmp')
            try:
                with os.fdopen(fd, 'wb') as f:
                    f.write(result.read_bytes())
                os.replace(name, out)
            finally:
                if os.path.exists(name):
                    os.unlink(name)
    for warning in warnings:
        print('WARN:', warning)
    print(f'OK: {out} ({len(slides)} slides; semantic HTML/Chromium, NOT PowerPoint rendering)')


# Separate entry point uses only browser dependencies, not python-pptx.
