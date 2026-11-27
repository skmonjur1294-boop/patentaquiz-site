"""Run once patentiamo.it DNS points to GitHub Pages: moves URLs, emails and CNAME to the new domain."""
import glob, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
files = [p for p in root.rglob('*') if p.suffix in ('.html', '.xml', '.txt', '.py', '.json') and '.git' not in p.parts and p.name != 'switch-domain.py']
for p in files:
    s = p.read_text(); o = s
    s = s.replace('https://patentaquiz.com', 'https://patentiamo.it').replace('www.patentaquiz.com', 'www.patentiamo.it').replace('@patentaquiz.com', '@patentiamo.it').replace('patentaquiz.com', 'patentiamo.it')
    if s != o: p.write_text(s); print('updated', p.relative_to(root))
(root / 'CNAME').write_text('patentiamo.it\n'); print('CNAME -> patentiamo.it')
