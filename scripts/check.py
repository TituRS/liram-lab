"""Check static output paths, page structure, and preserved source text.
No dependencies; runs locally and in GitHub Actions.
"""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import argparse, json, re, sys
parser=argparse.ArgumentParser()
parser.add_argument('--source-audit',action='store_true',help='Additionally audit the original migration. Do not use this option for ongoing publishing after intentional content edits.')
args=parser.parse_args()
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'_site'
errors=[]

class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.text=[];self.refs=[];self.images=[];self.h1=0;self.iframes=[]
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='h1': self.h1+=1
        for key in ('src','href'):
            if d.get(key):self.refs.append(d[key])
        if tag=='img': self.images.append(d)
        if tag=='iframe': self.iframes.append(d)
    def handle_data(self,data):self.text.append(data)
def parse(text):
    p=Page();p.feed(text);return p
def norm(text):return re.sub(r'\s+','',text).casefold()

pages=json.loads((ROOT/'content/pages.json').read_text(encoding='utf-8'))
archive=json.loads((ROOT/'source/content.json').read_text(encoding='utf-8'))
by_slug={p['slug']:p for p in archive}
for p in pages:
    target=OUT/p['output']
    if not target.exists(): errors.append('Missing page '+str(target));continue
    rendered=parse(target.read_text(encoding='utf-8'))
    if rendered.h1!=1:errors.append(p['slug']+': expected exactly one h1')
    for ref in rendered.refs:
        u=urlsplit(ref)
        if u.scheme or u.netloc or not u.path or u.path.startswith('/'):continue
        dest=(target.parent/unquote(u.path)).resolve()
        if not dest.exists():errors.append(p['slug']+': missing local target '+ref)
    if any(not i.get('alt') for i in rendered.images):errors.append(p['slug']+': image missing alt text')
    if any(not i.get('title') for i in rendered.iframes):errors.append(p['slug']+': iframe missing title')
    # All text nodes from the original content body must survive somewhere in output.
    # Ignored nodes are source title text (replaced by the site's equivalent header),
    # Google Drive filenames (preserved in iframe titles/direct links), and whitespace.
    if not args.source_audit:continue
    if p['slug'] not in by_slug:continue
    source=by_slug[p['slug']]
    original=parse(source['html'])
    actual=norm(' '.join(rendered.text))
    source_title=norm(p['title'])
    filenames=[e.get('aria-label','').removeprefix('Drive, ') for e in source['embeds']]
    for text in original.text:
        n=norm(text)
        if not n or n in source_title or n==norm(original.text[0]) or text.strip() in filenames:continue
        pieces=text.split(' Our long-term goal') if p['slug']=='home' else [text]
        if any(norm(piece) not in actual for piece in pieces):errors.append(p['slug']+': missing source text '+repr(text[:90]))
    if len(rendered.iframes)!=len(source['embeds']):errors.append(p['slug']+': embed count changed')
if errors:
    print('\n'.join(errors));sys.exit(1)
print(f'PASS: {len(pages)} pages; local links and media paths; image alt text; iframe titles; one main heading per page.'+(' Original source text and embed counts audited.' if args.source_audit else ''))
