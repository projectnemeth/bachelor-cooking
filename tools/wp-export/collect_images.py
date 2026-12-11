import sys; sys.path.insert(0,'/home/claude/scripts'); from norm import norm
import json,glob,re,sys
D='/home/claude/wpdump'; O='/home/claude/orig'
posts=[]
for f in sorted(glob.glob(D+'/posts_*.json')): posts+=json.load(open(f))
media={}
for f in glob.glob(D+'/media_*.json'):
    for m in json.load(open(f)): media[m['id']]=m
pm=json.load(open(O+'/postmeta.json'))
SZ=re.compile(r'-(\d+x\d+|scaled)(?=\.\w+$)')
def base(u):
    u=u.split('?')[0].replace('http://','https://').replace('www.','')
    return SZ.sub('',u)
used=set(); srcvariants=set()
for p in posts:
    c=norm(p['content']['rendered'])
    for u in re.findall(r'(?:src|href)="(https?://(?:www\.)?bachelorcooking\.us/wp-content/uploads/[^"]+)"',c):
        if re.search(r'\.(jpe?g|png|gif|webp)$',u,re.I): used.add(base(u)); srcvariants.add(u.split('?')[0])
    for u in pm[p['slug']]['gallery']: used.add(base(u))
    fm=media.get(p['featured_media'])
    if fm: used.add(base(fm['source_url']))
used.add('https://bachelorcooking.us/wp-content/uploads/2014/05/Bachelor_Cooking_logo.png')
# map base -> best download url (original from media library if available)
bymedia={}
for m in media.values():
    bymedia[base(m['source_url'])]=m
res={}
for b in sorted(used):
    m=bymedia.get(b)
    if m:
        # prefer 'scaled' source_url or a ~1536 size to save bandwidth
        sizes=m.get('media_details',{}).get('sizes',{})
        cand=[(v['width'],v['source_url']) for v in sizes.values() if 1000<=v['width']<=1800]
        url=min(cand)[1] if cand else m['source_url']
    else: url=b
    res[b]=url
json.dump({'images':res,'srcvariants':sorted(srcvariants)},open(O+'/images.json','w'),indent=0)
print(len(res), sum(1 for b in res if b in bymedia), len(srcvariants))
