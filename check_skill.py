"""Validate public skill links and catalog integrity after documentation is written."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def main():
    rows=json.loads((ROOT/'catalog.json').read_text())
    assert len(rows)==70 and len({r['family'] for r in rows})==31
    for name in ['index.html','templates/components.html']:
        text=(ROOT/name).read_text()
        assert {r['id'] for r in rows}==set(re.findall(r'<section class="g-item" id="([^"]+)"',text))
    path=ROOT/'SKILL.md'
    assert path.is_file(),'SKILL.md must be written before final skill check'
    text=path.read_text()
    assert re.search(r'^name:\s*mecha-deck\s*$',text,re.M),'skill name must be mecha-deck'
    assert 'deck.py' in text
    for target in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)',text):
        if ':' not in target:assert (ROOT/target).exists(),target
    print('PASS: skill identity, local links, 31 families, 70 catalog/template/gallery IDs')
if __name__=='__main__':main()
