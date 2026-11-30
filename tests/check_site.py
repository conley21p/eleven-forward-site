from pathlib import Path
from html.parser import HTMLParser
import json,subprocess,sys,tempfile
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
 def __init__(self):super().__init__();self.refs=[];self.ids=[];self.tags=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs);self.tags.append((tag,attrs))
  if 'id'in attrs:self.ids.append(attrs['id'])
  for key in ['href','src']:
   if key in attrs:self.refs.append(attrs[key])
for file in (ROOT/'dist').rglob('*.html'):
 p=Page();p.feed(file.read_text());assert len(p.ids)==len(set(p.ids)),f'Duplicate IDs: {file}'
 for ref in p.refs:
  if ref.startswith('/') and not ref.startswith('//'):
   parts=urlsplit(ref);path,anchor=parts.path,parts.fragment;target=ROOT/'dist'/path.lstrip('/');target=target/'index.html' if target.is_dir() else target
   assert target.exists(),f'Broken local link {ref} in {file}'
   if anchor:
    linked=Page();linked.feed(target.read_text());assert anchor in linked.ids,f'Missing anchor {ref}'
with tempfile.TemporaryDirectory() as temp:
 c=json.loads((ROOT/'src/config.json').read_text());c['signupEnabled']=True
 config=Path(temp)/'bad.json';config.write_text(json.dumps(c))
 result=subprocess.run([sys.executable,str(ROOT/'scripts/build.py'),'--config',str(config),'--out',str(Path(temp)/'site')],capture_output=True,text=True)
 assert result.returncode!=0 and 'Launch blocked' in result.stderr
if 'id="Newsletter-footer"' in (ROOT/'dist/index.html').read_text():
 for route in ['index.html', 'collections/shop/index.html']:
  page=Page();page.feed((ROOT/'dist'/route).read_text())
  assert any(urlsplit(ref).path == '/assets/shopify/storefront.css' for ref in page.refs)
  assert '/assets/shopify/eleven.js' in page.refs
  assert 'updates-footer' in page.ids
  assert not any(tag=='form' and attrs.get('action','').startswith(('/contact','/cart')) for tag,attrs in page.tags)
  newsletter_inputs=[attrs for tag,attrs in page.tags if tag=='input' and attrs.get('id','').startswith('Newsletter-footer-')]
  assert {attrs['name'] for attrs in newsletter_inputs}=={'email','marketing_consent'}
  assert all('required' in attrs and 'disabled' in attrs for attrs in newsletter_inputs)
  assert all('disabled' in attrs for tag,attrs in page.tags if 'data-add' in attrs)
  assert all('data-quick-open' not in attrs for tag,attrs in page.tags)
 assert 'Disallow: /' in (ROOT/'dist/robots.txt').read_text()
 assert not (ROOT/'dist/survival-club/index.html').exists()
 assert '/survival-club/</loc>' not in (ROOT/'dist/sitemap.xml').read_text()
 redirects=(ROOT/'dist/_redirects').read_text().splitlines()
 for route in ('/survival-club/', '/pages/survival-club'):
  assert f'{route} /collections/shop/ 301' in redirects
 print('PASS: shared theme assets, local links, prelaunch controls, newsletter safeguards, and launch guard.')
 sys.exit(0)
raise AssertionError('Run npm run build:site to generate the shared storefront before checking it.')
