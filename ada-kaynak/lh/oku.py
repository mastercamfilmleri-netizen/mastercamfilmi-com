import json,glob,os,collections
D=os.path.dirname(os.path.abspath(__file__))+'/s/';F=collections.Counter();n=0;low=[]
for p in sorted(glob.glob(D+'*.json')):
  d=json.load(open(p));c=[round((v['score'] or 0)*100) for v in d['categories'].values()];n+=1;a=d['audits']
  if min(c)<100:low.append((os.path.basename(p)[:-5],c,[a[k]['displayValue'] for k in('first-contentful-paint','largest-contentful-paint','total-blocking-time','cumulative-layout-shift')]))
  for v in d['categories'].values():
    for r in v['auditRefs']:
      x=a[r['id']]
      if r['weight'] and x['score'] is not None and x['score']<1:F[r['id']]+=1
print(n,'olcum; hiz/erisilebilirlik/iyi uygulama/SEO; 100 altinda kalan:',len(low))
for l in low[:14]:print(l)
print(F.most_common(12))
