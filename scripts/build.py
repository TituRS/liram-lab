"""Build the static lab website. Standard-library Python; no install step."""
from pathlib import Path
import argparse, html, json, shutil, re, os

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--output',default='_site')
args=parser.parse_args()
OUT=(ROOT/args.output).resolve()
if OUT==ROOT or ROOT not in OUT.parents:
    raise SystemExit('Output must be a subdirectory of the website project.')
OUT.mkdir(parents=True,exist_ok=True)
site=json.loads((ROOT/'site.json').read_text(encoding='utf-8'))
pages=json.loads((ROOT/'content/pages.json').read_text(encoding='utf-8'))
by_slug={p['slug']:p for p in pages}
esc=lambda s:html.escape(str(s),quote=True)

def canonical_url(page):
    path = '' if page['slug'] == 'home' else page['output']
    return site['public_url'] + path

def url(slug,prefix): return prefix+by_slug[slug]['output']
def links(items,prefix,cls=''):
    return ''.join(f'<a class="{cls}" href="{esc(url(i["slug"],prefix))}">{esc(i["label"])}</a>' for i in items)
def profiles(prefix):
    return '<div class="profiles">'+''.join(f'<a href="{esc(i["url"])}" target="_blank" rel="noopener">{esc(i["label"])}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 3h7v7m0-7L10 14M10 3H3v18h18v-7"/></svg></a>' for i in site['profiles'])+'</div>'

def research_tiles(prefix):
    return ''.join(f'<a class="research-tile" href="{esc(url(t["slug"],prefix))}"><span class="research-image"><img src="{prefix}{esc(t["image"])}" alt="{esc(t["label"])} research figure" loading="lazy"></span><span>{esc(t["label"])}</span></a>' for t in site['research_topics'])

def shell(page,body,prefix):
    nav=''
    for item in site['navigation']:
        active=page['slug']==item['slug'] or (item['slug']=='research' and page['slug'].startswith('research/')) or (item['slug']=='resources' and page['slug']=='facilities')
        classes=[]
        if active and page['slug']!=item['slug']:classes.append('section-active')
        if item['slug']=='events':classes.append('nav-events')
        nav+=f'<a href="{esc(url(item["slug"],prefix))}"'+(' class="'+' '.join(classes)+'"' if classes else '')+(' aria-current="page"' if page['slug']==item['slug'] else '')+'>'+esc(item['label'])+'</a>'
    title=site['full_name'] if page['slug']=='home' else page['title']
    heading=f'<header class="page-heading"><h1>{esc(title)}</h1></header>'
    hero=''
    if page['slug']=='home':
        heading=''
        h=site['hero']
        hero=f'''<section class="hero" aria-labelledby="home-title"><img class="hero-image" src="{prefix}{esc(h['image'])}" alt="{esc(h['alt'])}" style="object-position:{esc(h['position'])}" fetchpriority="high"><div class="hero-copy"><h1 id="home-title">{esc(title)}</h1><p>{esc(site['institution'])}</p><a href="#research-areas" class="hero-link">Explore our research <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h16m-6-6 6 6-6 6"/></svg></a></div><span class="hero-caption">{esc(h['caption'])}</span></section>'''
    if page['slug'] == 'home':
        page_title = f"{site['name']} | Dr. Shiyao Lin's Research Group at UT Arlington"
    else:
        page_title = f"{title} | {site['name']} at UT Arlington"
    canonical = ''
    if page['slug'] in by_slug:
        canonical = f'<link rel="canonical" href="{esc(canonical_url(page))}">'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(page_title)}</title>
{canonical}
<meta name="google-site-verification" content="0NEqJBpU5R6aJVEdxVp_CEaxbAfIN-lmyyEWDQths08" />
<meta name="description" content="{esc(site['description'])}"><meta name="theme-color" content="#062247">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/styles.css?v=2"></head>
<body class="page-{esc(page['slug'].replace('/','-'))}">
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header">
<div class="identity"><a class="university" href="{esc(site['institution_url'])}"><img src="{prefix}{esc(site['logo'])}" alt="{esc(site['institution'])}" width="90" height="20"></a>
<a class="lab-brand" href="{prefix}index.html"><span>{esc(site['name'])}</span><span>{esc(site['full_name'])}</span></a></div>
<details class="nav-container" open><summary>Menu</summary><nav aria-label="Main navigation">{nav}</nav></details>
</header>
<main id="main" tabindex="-1">{hero}<div class="page-content">{heading}
{body}
</div></main>
<footer class="site-footer"><div class="footer-inner"><a class="footer-brand" href="{prefix}index.html">{esc(site['name'])}</a><p>{esc(site['full_name'])}<br>{esc(site['institution'])}</p><div class="footer-links"><a href="{prefix}research.html">Research</a><a href="{prefix}members.html">Team</a><a href="{prefix}join.html">Connect with the lab</a>{f'<a href="{esc(page["source_url"])}">Original page</a>' if page.get('source_url') else ''}</div></div></footer>
<script src="{prefix}assets/site.js?v=2" defer></script></body></html>'''

for page in pages:
    prefix='../' if '/' in page['output'] else ''
    body=(ROOT/'content'/page['content']).read_text(encoding='utf-8').replace('{{root}}',prefix)
    if page['slug']=='home':
        # Only replace explicit placeholders. Editable prose never controls layout.
        body=body.replace('{{research_topics}}',research_tiles(prefix)).replace('{{profiles}}',profiles(prefix))
        body=body.replace('{{latest_updates}}',(ROOT/'content/updates.html').read_text(encoding='utf-8').replace('{{root}}',prefix))
    elif page['slug']=='research':
        body='<div class="topic-links research-index">'+links(site['research_topics'],prefix)+'</div>'+body
    if page['slug']=='publications':
        body='<div class="publication-tools"><label for="publication-search">Find a publication</label><input id="publication-search" type="search" placeholder="Search author, title, journal, or year"><p id="publication-status" role="status" aria-live="polite"></p></div>'+body
    if page['slug'].startswith('research/'):
        body='<a class="back-link" href="'+prefix+'research.html">All research</a>'+body
    dest=OUT/page['output']; dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(shell(page,body,prefix),encoding='utf-8')

shutil.copytree(ROOT/'assets',OUT/'assets',dirs_exist_ok=True)
(OUT/'.nojekyll').touch()
sitemap_entries = '\n'.join(f'  <url><loc>{esc(canonical_url(page))}</loc></url>' for page in pages)
(OUT/'sitemap.xml').write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    f'{sitemap_entries}\n</urlset>\n',
    encoding='utf-8',
)
notfound={'slug':'not-found','title':'Page not found','source_url':'https://sites.google.com/umich.edu/shiyao-lin-uta/home'}
# A root-relative 404 needs the deployment base for a project Pages site.
base=os.environ.get('PAGES_BASE_PATH','').rstrip('/')+'/'
(OUT/'404.html').write_text(shell(notfound,'<p>This page may have moved. Use the navigation to find the lab’s research, members, and facilities.</p>',base),encoding='utf-8')
print(f'Built {len(pages)} pages + 404 into {OUT}')
