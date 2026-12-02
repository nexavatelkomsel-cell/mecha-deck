"""Allowlist-only public ZIP; output kept outside the public workspace."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
ROOT=Path(__file__).resolve().parent

def main():
    subprocess.run([sys.executable,str(ROOT/'check_privacy.py')],check=True)
    names=['.gitignore','README.md','SKILL.md','requirements.txt','deck.py','deck_pptx.py','check_pptx.py','variants.py','catalog.json','build_gallery.py','package_kit.py','check_runtime.py','check_privacy.py','check_skill.py','check_visual.py','index.html','cover-variants.html','example-deck.html','templates/components.html']
    names += [str(p.relative_to(ROOT)) for directory in ['styles','assets','docs','examples'] for p in (ROOT/directory).rglob('*') if p.is_file() and p.suffix in {'.css','.js','.svg','.json','.md','.png','.pdf'}]
    files=[ROOT/n for n in sorted(set(names)) if (ROOT/n).is_file()]
    assert all(not p.is_symlink() and '.bak' not in p.name for p in files)
    out=ROOT.parent/'.mecha-private'/'packages';out.mkdir(parents=True,exist_ok=True)
    archive=out/f'mecha-deck-{time.time_ns()}.zip'
    with ZipFile(archive,'w',ZIP_DEFLATED) as z:
        for p in files:z.write(p,p.relative_to(ROOT))
    with ZipFile(archive) as z:
        assert z.testzip() is None
        assert all(z.read(str(p.relative_to(ROOT)))==p.read_bytes() for p in files)
    manifest={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    manifest_path=archive.with_suffix('.manifest.json')
    manifest_path.write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'status':'PASS','files':len(files),'sha256':hashlib.sha256(archive.read_bytes()).hexdigest(),'archive':str(archive),'manifest':str(manifest_path),'manifest_sha256':hashlib.sha256(manifest_path.read_bytes()).hexdigest()}))
if __name__=='__main__':main()
