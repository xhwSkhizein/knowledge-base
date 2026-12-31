"""Validate static output, including every original file and local picture."""
from pathlib import Path
from urllib.parse import urlsplit,unquote
import hashlib,json,sys
from bs4 import BeautifulSoup
from archives import ROOT

out=Path(sys.argv[1]).resolve()
records=json.loads((ROOT/'source-records/manifest.json').read_text())
assets=json.loads((ROOT/'source-records/assets.json').read_text())
errors=[]
for r in records:
 if r['status']=='archived':
  p=out/'sources'/r['id']/r['archive_file']
  if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=r['sha256']:errors.append('Original missing or modified: '+str(p))
for a in assets:
 p=out/a['destination'].removeprefix('content/')
 if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=a['sha256']:errors.append('Image missing or modified: '+str(p))
pages=list(out.rglob('index.html'))
for p in pages:
 s=BeautifulSoup(p.read_text(),'html.parser')
 if not s.find('main',id='main'):errors.append('Missing main landmark: '+str(p))
 for el in s.select('a[href],img[src],iframe[src],link[href],script[src]'):
  val=el.get('href',el.get('src',''));u=urlsplit(val)
  if el.name in ('img','iframe','script','link') and not val.startswith('/'):errors.append(f'Unexpected remote active resource: {p}: {val}')
  if u.scheme or not u.path.startswith('/'):continue
  q=out/unquote(u.path).lstrip('/')
  if q.is_dir():q=q/'index.html'
  if not q.is_file():errors.append(f'Broken local link: {p}: {val}')
 if s.select('article script, article iframe, article form, article object, article embed'):errors.append('Active original HTML: '+str(p))
 if len(s.select('h1'))!=1:errors.append('Expected one page title: '+str(p))
if errors:raise SystemExit('\n'.join(errors))
print(f'Checked {len(pages)} rendered pages, {sum(r["status"]=="archived" for r in records)} originals and {len(assets)} local images')
