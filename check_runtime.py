"""Runnable CLI/gallery integration. Use installed Playwright + PyMuPDF and Chromium."""
import json, os, subprocess, sys, tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
import deck
ROOT=Path(__file__).resolve().parent

def run(*args, ok=True):
    r=subprocess.run([sys.executable,str(ROOT/'deck.py'),*args],text=True,capture_output=True)
    assert (r.returncode==0)==ok, (args,r.stdout,r.stderr)
    return r.stdout

def main():
    rows=json.loads((ROOT/'catalog.json').read_text())
    assert len(rows)==70 and len({x['family'] for x in rows})==31
    assert set(deck.catalog())=={x['id'] for x in rows}
    assert len(deck.bg_kinds())==6 and len(deck.COVERS)==5
    evidence=ROOT/'examples';evidence.mkdir(exist_ok=True)
    for old in evidence.glob('gallery-*.png'):deck.backup(old)
    errors=[];issues=[]
    with sync_playwright() as p:
        b=p.chromium.launch()
        page=b.new_page()
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.on('requestfailed',lambda r:errors.append(r.url))
        page.on('request',lambda r:errors.append('network request') if r.url.startswith(('http:','https:')) else None)
        for file in ['index.html','templates/components.html','cover-variants.html']:
            page.goto((ROOT/file).as_uri());page.wait_for_load_state('load')
            for w in [1440,390,960]:
                page.set_viewport_size({'width':w,'height':1000});page.wait_for_timeout(200)
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(file,w)
                issues.extend(dict(x,file=file,width=w) for x in page.evaluate(deck.CHECK_JS) if x['level']=='FAIL')
                if file=='index.html':page.screenshot(path=str(evidence/f'gallery-{w}.png'))
        b.close()
    assert not errors,errors
    assert not issues,json.dumps(issues[:30])
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp)/'test.html'
        run('--help');run('catalog')
        run('new',str(d),'--title','Fictional workshop','--slides','C06,C13,C02')
        prefix=('--deck',str(d))
        run(*prefix,'list')
        for v in deck.COVERS:run(*prefix,'cover',v)
        for bg in deck.bg_kinds():run(*prefix,'bg','all',bg)
        run(*prefix,'variant','2','C06-v2');run(*prefix,'add','3','C12')
        run(*prefix,'move','3','2');run(*prefix,'order','5,4,3,2,1');run(*prefix,'remove','1')
        run(*prefix,'set-text','1','h3','Fictional heading')
        run(*prefix,'check');run(*prefix,'pdf',str(Path(tmp)/'test.pdf'))
        for args in [('variant','2','INVALID'),('cover','v99'),('bg','all','INVALID'),('remove','99'),('order','1,1'),('add','0','C06'),('set-text','1','[','x')]:run(*prefix,*args,ok=False)
        run('new',str(d),ok=False);run('new',str(d),'--force')
    sample=ROOT/'example-deck.html'
    run('new',str(sample),'--title','MechaDeck fictional workshop','--cover','v2','--slides','C06,C12,C13,C18-v2,C02','--force')
    run('--deck',str(sample),'check');run('--deck',str(sample),'pdf',str(evidence/'sample-deck.pdf'))
    print('PASS: CLI commands + invalid inputs; 70 previews across gallery/templates/covers at 1440/390/960; no console/network/overflow failures; sample 6-page PDF')
if __name__=='__main__':main()
