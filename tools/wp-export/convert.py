import sys; sys.path.insert(0,'/home/claude/scripts'); from norm import norm
import json,glob,re,os,html,datetime
from markdownify import markdownify as md
D='/home/claude/wpdump'; O='/home/claude/orig'; R='/home/claude/bachelor-cooking'
posts=[]
for f in sorted(glob.glob(D+'/posts_*.json')): posts+=json.load(open(f))
media={}
for f in glob.glob(D+'/media_*.json'):
    for m in json.load(open(f)): media[m['id']]=m
cats={c['id']:c for c in json.load(open(D+'/categories_1.json'))}
tags={t['id']:t for t in json.load(open(D+'/tags_1.json'))}
pm=json.load(open(O+'/postmeta.json'))
SZ=re.compile(r'-(\d+x\d+|scaled)(?=\.\w+$)')
UP=re.compile(r'https?://(?:www\.)?bachelorcooking\.us/wp-content/uploads/([^"\s)\]]+?\.(?:jpe?g|png|gif|webp))',re.I)
def localimg(u):
    m=UP.match(u); 
    return '/wp-content/uploads/'+SZ.sub('',m.group(1)) if m else u
def q(s): return json.dumps(s,ensure_ascii=False)
DATE=re.compile(r'^[A-Z][a-z]+ \d{1,2}, \d{4}$')
os.makedirs(R+'/content/posts',exist_ok=True)
redirect_variants={}
for p in posts:
    slug=p['slug']; c=norm(p['content']['rendered'])
    # record sized src variants -> base (for redirects)
    for u in re.findall(r'src="([^"]+)"',c):
        m=UP.match(u)
        if m and SZ.search(m.group(1)): redirect_variants['/wp-content/uploads/'+m.group(1)]=localimg(u)
    # protect iframes / embeds
    keep=[]
    def stash(m):
        keep.append(m.group(0)); return '<p>KEEPRAW%dKEEPRAW</p>'%(len(keep)-1)
    c=re.sub(r'<iframe.*?</iframe>',stash,c,flags=re.S)
    c=re.sub(r'\s(srcset|sizes)="[^"]*"','',c)
    c=re.sub(r'<script.*?</script>','',c,flags=re.S)
    body=md(c,heading_style='ATX',bullets='-',strip=['span'])
    body=UP.sub(lambda m: localimg(m.group(0)),body)
    body=re.sub(r'https?://(?:www\.)?bachelorcooking\.us/(?!wp-content)','/',body)
    body=re.sub(r'\[(!\[[^\]]*\]\(/wp-content/uploads/[^)]+\))\]\(/wp-content/uploads/[^)]+\)',r'\1',body)
    body=re.sub(r'\n{3,}','\n\n',body).strip()+'\n'
    for i,k in enumerate(keep):
        k=k.replace('src="//','src="https://')
        body=body.replace('KEEPRAW%dKEEPRAW'%i,k)
    meta=pm[slug]
    t=meta['time']; s=meta['servings']
    if DATE.match(t): t=''
    fm=media.get(p['featured_media'])
    img=localimg(fm['source_url']) if fm else (localimg(meta['gallery'][0]) if meta['gallery'] else '')
    gallery=[localimg(u) for u in meta['gallery']]
    desc=html.unescape(re.sub('<[^>]+>','',p['excerpt']['rendered'])).replace('…','').replace('[…]','').strip()
    desc=re.sub(r'\s+',' ',desc)
    desc=re.split(r'\s*(?:Prep Time|Ingredients)\b',desc)[0]
    if not re.search(r'[.!?"”]$',desc) and re.search(r'[.!?]',desc): desc=desc[:max(desc.rfind('. '),desc.rfind('! '),desc.rfind('? '))+1]
    lines=['---',
      'title: '+q(html.unescape(p['title']['rendered'])),
      'date: '+p['date'],
      'lastmod: '+p['modified'],
      'slug: '+q(slug),
      'description: '+q(desc),
      'categories: '+q([cats[i]['slug'] for i in p['categories']]),
      'tags: '+q([tags[i]['slug'] for i in p['tags']]),
    ]
    if t: lines.append('time: '+q(t))
    if s: lines.append('servings: '+q(s))
    if meta['featured']: lines.append('featured: true')
    if img: lines.append('image: '+q(img))
    if gallery:
        lines.append('gallery:'); lines+=['  - '+q(g) for g in gallery]
    lines.append('---')
    open(f'{R}/content/posts/{slug}.md','w').write('\n'.join(lines)+'\n\n'+body)
# taxonomy term pages with original titles
for kind,coll in (('categories',cats),('tags',tags)):
    for t in coll.values():
        d=f"{R}/content/{kind}/{t['slug']}"; os.makedirs(d,exist_ok=True)
        open(d+'/_index.md','w').write('---\ntitle: '+q(html.unescape(t['name']))+'\nslug: '+q(t['slug'])+'\n---\n')
json.dump(redirect_variants,open(O+'/redirect_variants.json','w'),indent=0)
print(len(posts),'posts;',len(redirect_variants),'sized image urls')
