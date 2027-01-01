# google onizleme listesi: ana sayfa + hizmet + ilce + blog
import re,glob,os,base64,io,html
from PIL import Image
S='/tmp/claude-0/s/583914717325/scratchpad/';O=S+'ada-son/';R={'Ana sayfa':[],'Hizmetler':[],'İlçeler':[],'Blog yazıları':[]};C={}
src=open(S+'mim/kur4.py').read()
HZ='aynali buzlu kumlama dekoratif ofis isyeri balkon ev bina gunes-kontrol iceriyi-gostermeyen'.split()
for p in sorted(glob.glob(O+'**/index.html',recursive=True)):
  r=os.path.relpath(p,O)[:-10].strip('/');t=open(p).read()
  if 'http-equiv="refresh"' in t:continue
  k='Ana sayfa' if not r else 'Hizmetler' if r[:-10] in HZ and r.endswith('-cam-filmi') else 'İlçeler' if r.endswith('-cam-filmi') else 'Blog yazıları' if '"@type": "Article"' in t else None
  if not k:continue
  ti=re.search('<title>(.*?)</title>',t)[1];ds=re.search('name="description" content="(.*?)"',t)[1];g=re.search(r'paylas/([\w-]+\.jpg)',t)[1]
  if g not in C:
    b=io.BytesIO();Image.open(O+'assets/paylas/'+g).resize((400,210)).save(b,'JPEG',quality=70);C[g]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
  R[k].append((r,ti,ds,g))
ix={g:i for i,g in enumerate(C)}
h='<!doctype html><html lang="tr"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Google görünümü</title><style>body{font:16px/1.45 system-ui,sans-serif;margin:0 auto;max-width:720px;padding:20px 16px;color:#202124}h2{margin:36px 0 10px}article{display:grid;grid-template-columns:1fr 130px;gap:14px;padding:16px 0;border-top:1px solid #ddd}small{color:#5f6368;word-break:break-all}b{display:block;color:#1a0dab;font-weight:500;font-size:19px;line-height:1.3;margin:3px 0}p{margin:0;color:#474747;font-size:15px}i{display:block;width:130px;height:90px;border-radius:10px;background-size:cover;background-position:center}'+''.join(f'.g{ix[g]}{{background-image:url({d})}}' for g,d in C.items())+'</style><h1>Google’da görünecek başlık, açıklama ve görseller</h1><p>Google bazen başlığı, açıklamayı ya da görseli kendi seçtiğiyle değiştirebilir.</p>'
for k,l in R.items():
  print(k,len(l),'en uzun baslik',max(len(html.unescape(x[1])) for x in l),'aciklama',max(len(html.unescape(x[2])) for x in l))
  h+=f'<h2>{k} ({len(l)})</h2>'+''.join(f'<article><div><small>adacamfilmi.com/{r}</small><b>{t}</b><p>{d}</p></div><i class="g{ix[g]}"></i></article>' for r,t,d,g in l)
os.makedirs(S+'gonder',exist_ok=True);open(S+'gonder/google-gorunumu.html','w').write(h);print(os.path.getsize(S+'gonder/google-gorunumu.html'))
