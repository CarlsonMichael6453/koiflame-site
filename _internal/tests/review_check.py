"""Verify local HTML structure and links (no external service calls)."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit,unquote
class P(HTMLParser):
 def __init__(self):super().__init__();self.ids=set();self.dups=[];self.links=[];self.dialogs=[];self.triggers=[];self.images=[];self.videos=[];self.body=0;self.main=0;self.h1=0;self.robots=False;self.services_pending=False
 def handle_starttag(self,t,a):
  d=dict(a)
  if 'id'in d:
   if d['id'] in self.ids:self.dups.append(d['id'])
   self.ids.add(d['id'])
  if t=='body':self.body+=1
  if t=='main':self.main+=1
  if t=='h1':self.h1+=1
  if t=='html':self.services_pending=d.get('data-kf-services')=='ready' and d.get('data-kf-contact')=='pending'
  if t=='meta' and d.get('name')=='robots':self.robots='noindex' in d.get('content','')
  if t=='dialog':self.dialogs.append(d.get('id'))
  if 'data-trailer-dialog'in d:self.triggers.append(d['data-trailer-dialog'])
  if t=='img':self.images.append(d)
  if t=='video':
   self.videos.append(d); self.links.append(d['data-trailer-src'])
  if t in ['a','link','script','img','source','video','form']:
   for k in ['href','src','poster','action']:
    if k in d:self.links.append(d[k])
   for x in d.get('srcset','').split(','):
    if x.strip():self.links.append(x.strip().split()[0])
paths={f:P() for f in Path('.').glob('*.html')}
for f,p in paths.items():p.feed(f.read_text())
checks=0
for f,p in sorted(paths.items()):
 assert not p.dups,(f,p.dups)
 assert p.body==1 and p.main==1 and p.h1==1,(f,p.body,p.main,p.h1)
 # Launch prep: only 404.html stays noindex; public pages must be indexable.
 if f.name=='404.html': assert p.robots,(f,'404 should stay noindex')
 else: assert not p.robots,(f,'public page must not be noindex')
 assert p.services_pending,(f,'MailerLite should be on and the contact form off')
 assert '[PLACEHOLDER' not in f.read_text(),(f,'placeholder left')
 assert 'legal-draft' not in f.read_text(),(f,'draft banner left')
 assert all('alt'in x for x in p.images),f
 assert set(p.triggers)<=set(p.dialogs),(f,p.triggers,p.dialogs)
 assert all(v.get('preload')=='none' and 'autoplay' not in v and 'src' not in v and 'controls' in v and 'playsinline' in v for v in p.videos),f
 for url in p.links:
  u=urlsplit(url)
  if u.scheme or u.netloc:continue
  raw=unquote(u.path)
  if raw.startswith('/'): raw=raw.lstrip('/') or '.'
  target=f if not raw else Path(raw)
  assert target.exists(),(f,url)
  if u.fragment and target in paths:assert u.fragment in paths[target].ids,(f,url)
  checks+=1
 print(f,'OK',len(p.links),'references')
assert paths[Path('index.html')].triggers.count('trailer-azhurel')==2
for f in ('index.html','games.html'):
 assert set(paths[Path(f)].triggers)=={'trailer-azhurel','trailer-apron-pocket','trailer-lullavelle'}
for f,slug in [('azhurel.html','azhurel'),('apron-pocket.html','apron-pocket'),('diary.html','lullavelle')]:
 assert set(paths[Path(f)].triggers)=={f'trailer-{slug}'}
 assert len(paths[Path(f)].videos)==1
import hashlib,json
for entry in json.loads(Path('games/trailer-manifest.json').read_text()):
 assert hashlib.sha256(Path(entry['video']).read_bytes()).hexdigest()==entry['sha256']
 assert Path(entry['poster']).is_file()
 for f in entry['pages']:
  assert entry['video'] in [v['data-trailer-src'] for v in paths[Path(f)].videos]
assert Path('index.html').read_text().index('id="coming-soon"') < Path('index.html').read_text().index('id="legend"')
assert 'autoplay' not in Path('index.html').read_text().lower().split('<video',1)[1].split('</video>',1)[0]
assert 'preload="none"' in Path('index.html').read_text()
print(f'{len(paths)} pages; {checks} local link/asset references verified')
