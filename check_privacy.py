"""Scan every publishable byte, PDF text/metadata and image metadata."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
# Exact documentation/repository citations only; never allow an entire host.
URLS = {
 'http://www.w3.org/2000/svg',
 'https://github.com/nexavatelkomsel-cell/mecha-deck.git',
 'git@github.com:nexavatelkomsel-cell/mecha-deck.git',
 'https://playwright.dev/python/docs/browsers',
 'https://code.claude.com/docs/en/skills', 'https://code.claude.com/docs/en/memory', 'https://code.claude.com/docs/en/setup',
 'https://support.claude.com/en/articles/12512180-use-skills-in-claude',
 'https://support.claude.com/en/articles/12512198-how-to-create-custom-skills',
 'https://support.claude.com/en/articles/12512176-what-are-skills',
 'https://developers.openai.com/codex/skills/', 'https://developers.openai.com/codex/cli/',
 'https://developers.openai.com/codex/guides/agents-md/', 'https://learn.chatgpt.com/docs/build-skills',
 'https://help.openai.com/en/articles/10169521-using-projects-in-chatgpt',
 'https://help.openai.com/en/articles/8843948-knowledge-in-gpts',
 'https://hermes-agent.nousresearch.com/docs/user-guide/features/skills',
 'https://hermes-agent.nousresearch.com/docs/user-guide/features/context-files',
 'https://hermes-agent.nousresearch.com/docs/llms.txt',
 'https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-microsoft-365-copilot-chat',
 'https://support.microsoft.com/en-us/microsoft-365-copilot/what-copilot-license-do-i-have',
 'https://support.microsoft.com/en-us/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts',
}
def strip_citations(text):
    return re.sub(r'https?://[^\s<>\"\x27)]+|git@github\.com:[^\s<>\"\x27)]+',
                  lambda m:'' if m[0] in URLS else m[0],text)
def secret_like(text):
    # Generic rules only; never embed original-value fixtures, even encoded.
    return bool(re.search(r'-----begin [a-z ]*private key-----|(?:api[_-]?key|access[_-]?token|password)\s*[:=]\s*["\x27][^"\x27\s]{12,}["\x27]', text, re.I))

def main():
    assert secret_like('password = ' + chr(34) + 'synthetic-test-value' + chr(34))
    assert secret_like('-----BEGIN ' + 'PRIVATE KEY-----')
    assert not secret_like('Fictional workshop')
    for url in URLS:
        assert strip_citations('(' + url + ')') == '()'
        for altered in (url + '/extra', url + '?extra=1', url.replace('copilot', 'not-copilot')):
            if altered != url:
                assert strip_citations(altered) == altered
    failures=[]; count=pdfs=images=0
    # Local runtimes are gitignored and excluded by package_kit's exact allowlist.
    public_roots = [p for p in ROOT.iterdir() if p.name not in {'.git', '.venv', '.browsers', '__pycache__'}]
    paths = (p for root in public_roots for p in (root.rglob('*') if root.is_dir() else [root]))
    for path in paths:
        if not path.is_file():continue
        rel=path.relative_to(ROOT)
        if any(p in {'.git','__pycache__','dist'} for p in rel.parts):continue
        if path.is_symlink() or any(p in {'.venv','.browsers','source','audit','backups'} or '.bak' in p for p in rel.parts):failures.append(str(rel));continue
        count+=1
        data=path.read_bytes()
        if path.suffix=='.pdf':
            pdfs+=1
            import pymupdf
            with pymupdf.open(path) as pdf:
                data+=('\n'.join(p.get_text() for p in pdf)+json.dumps(pdf.metadata)).encode()
        if path.suffix=='.png':
            images+=1
            assert data.startswith(b'\x89PNG\r\n\x1a\n'),rel
        text=data.decode('utf-8',errors='ignore')
        # Remove only complete exact citations. A suffix/query or another URL still fails.
        text=strip_citations(text)
        text=text.casefold()
        if rel.as_posix()=='check_privacy.py':text=re.sub(r'/(?:opt/data|home)/','',text)
        if secret_like(text):failures.append(str(rel)+': secret-like material')
        if re.search(r'(?:[a-z]:\\users\\|/home/[^/]+/|/opt/data/|https?://)',text):failures.append(str(rel)+': personal path or external URL')
    assert not failures,failures
    print(f'PASS: {count} public files; {pdfs} PDF text/metadata; {images} PNG byte scans; exact citation exceptions only')
if __name__=='__main__':main()
