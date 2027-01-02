# metin ici linkler: her sayfada her hizmete en cok bir kez, toplam en cok 6
KL=[(r'içeriyi göstermeyen (?:cam )?film\w*','iceriyi-gostermeyen'),(r'güneş kontrol (?:cam )?film\w*','gunes-kontrol'),(r'aynalı (?:cam )?film\w*','aynali'),(r'buzlu (?:cam )?film\w*|buzlu bant\w*','buzlu'),(r'kumlama (?:cam )?film\w*|kumlama (?:şerit|logo)\w*','kumlama'),(r'dekoratif (?:cam )?film\w*','dekoratif'),(r'cam balkon\w*','balkon'),(r'toplantı oda\w*','ofis'),(r'vitrin\w*','isyeri'),(r'yatak odası\w*','ev'),(r'cam cephe\w*','bina')]
KLX=[(r'(?:güvenlik|emniyet) (?:cam )?film\w*|lamine cam\w*','guvenlik-cam-filmi/'),(r'gece (?:ışık yanarken )?içeriyi göster\w*(?: (?:cam )?film\w*)?|gece gizliliğ\w*|gece görünürlüğ\w*','gece-iceriyi-gostermeyen-cam-filmi/'),(r'çift cam\w*(?: (?:cam )?film\w*)?|ısıcam\w*','cift-cama-cam-filmi-yapilir-mi/'),(r'pencere (?:cam )?film\w*|pencere(?:ler|niz|nin|ye)?\w*','pencere-cam-filmi/'),(r'dışarıdan içeriyi göster\w*(?: cam| film)*\w*|tek yönlü\w*|dışarıdan görün\w*','disaridan-iceriyi-gostermeyen-cam-filmi/'),(r'mahremiyet\w*(?: (?:cam )?film\w*)?|gizlilik (?:iste|gerek|sağla)\w*','mahremiyet-cam-filmi/'),(r'ısı yalıtım\w*(?: (?:cam )?film\w*)?|ısı kayb\w*|güneş ısısı\w*|klima\w*','isi-yalitimli-cam-filmi/'),(r'dükk[aâ]n cam\w*(?: kaplama\w*)?|dükk[aâ]n\w*|mağaza cam\w*','dukkan-cam-kaplama/'),(r'gece testi\w*|ışık fark\w*','aynali-cam-filmi-gece-gosterir-mi/'),(r'(?:orta|mat) bant\w*|tam kaplama\w*','buzlu-cam-ofis-bant-mi-tam-kaplama-mi/'),(r'vektör\w*|(?:çizim|logo) dosya\w*','kumlama-logo-icin-dosya-hazirlama/'),(r'low-e cam\w*|kaplamalı cam\w*|cam tipi\w*','cam-filmi-nedir/'),(r'ışık geçirgen\w*|koyu (?:film|ton)\w*','gunes-kontrol-filminde-ton-secimi/'),(r'kumaş\w* sol\w*|rengi sol\w*','esyalar-neden-solar/')]+KL+[(r'metraj hesaplama\w*','#metraj'),(r'500 TL \+ KDV’den başlar','#fiyatlar'),(r'mat (?:film|yüzey)\w*','buzlu'),(r'güneş film\w*','gunes-kontrol'),(r'(?:mat )?desen\w*','dekoratif'),(r'logo\w*','kumlama'),(r'(?:mağaza|dükkân|iş yeri)\w*','isyeri'),(r'balkon\w*','balkon'),(r'ofis\w*','ofis'),(r'(?:apartman|plaza|cephe)\w*','bina'),(r'gizlilik\w*','iceriyi-gostermeyen'),(r'(?:salon|banyo)\w*','ev'),(r'ton(?:u|lu)? seç\w*','gunes-kontrol-filminde-ton-secimi/'),(r'solma\w*','esyalar-neden-solar/')]
def iclink(t,self,d,mx=6,KL=KL):
  var=set();say=0
  def par(m):
    nonlocal say
    b=m[2]
    if '<a ' in b:return m[0]
    for kr,s in KL:
      if say>=mx:break
      if s==self or s in var:continue
      q=re.search(r'(?<![\w>-])(?:'+kr+')',b,re.I)
      if q and b[:q.start()].count('<')==b[:q.start()].count('>') and b[:q.start()].count('<a ')==b[:q.start()].count('</a>'):
        b=b[:q.start()]+f'<a class="il" href="{d+s if s[0]=="#" or s[-1]=="/" else d+s+"-cam-filmi/"}">{q[0]}</a>'+b[q.end():];var.add(s);say+=1
    return m[1]+b+'</p>'
  return re.sub(r'(<p>)(.*?)</p>',par,t,flags=re.S),say
BD={'aynali':'iceriyi-gostermeyen gunes-kontrol bina','buzlu':'kumlama ofis iceriyi-gostermeyen','kumlama':'buzlu isyeri dekoratif','dekoratif':'kumlama buzlu ofis','ofis':'buzlu gunes-kontrol kumlama','isyeri':'gunes-kontrol kumlama aynali','balkon':'gunes-kontrol aynali ev','ev':'gunes-kontrol buzlu balkon','bina':'aynali gunes-kontrol ofis','gunes-kontrol':'aynali balkon bina','iceriyi-gostermeyen':'aynali buzlu ev'}
AD_={h['s'][:-10]:h['a']+' cam filmi' for h in HZ}
top=0
TERS={}
for y,l in IL.items():
  for x in l:TERS.setdefault(x,[]).append(y)
RB={r['s']:r for r in REHBER}
YED={'isyeri':['guvenlik-cam-filmi','dukkan-cam-kaplama'],'iceriyi-gostermeyen':['disaridan-iceriyi-gostermeyen-cam-filmi','mahremiyet-cam-filmi','aynali-cam-filmi-gece-gosterir-mi'],'ofis':['buzlu-cam-ofis-bant-mi-tam-kaplama-mi'],'ev':['pencere-cam-filmi','gece-iceriyi-gostermeyen-cam-filmi','esyalar-neden-solar'],'buzlu':['gece-iceriyi-gostermeyen-cam-filmi','pencere-cam-filmi'],'gunes-kontrol':['cift-cama-cam-filmi-yapilir-mi','pencere-cam-filmi'],'bina':['guvenlik-cam-filmi','gunes-kontrol-filminde-ton-secimi'],'balkon':['gunes-kontrol-filminde-ton-secimi']}
for s in ['']+[h['s'] for h in HZ]+EK:
  if s in('hizmetler','blog','uygulamalar'):continue
  p=O+(s+'/' if s else '')+'index.html';t=open(p).read();d='../' if s else ''
  if s=='':
    i=t.index('id="hizmetler"');j=t.index('id="fiyatlar"');a,n=iclink(t[i:j],None,d,8);t=t[:i]+a+t[j:]
    i=t.index('id="yazilar"');j=t.index('</main>');a,m=iclink(t[i:j],None,d,8);t=t[:i]+a+t[j:];n+=m
  elif s=='sorular':
    i=t.index('</section>');j=t.index('id="teklif"');a,n=iclink(t[i:j],None,d,11);t=t[:i]+a+t[j:]
  elif s=='iletisim':continue
  else:
    me=s[:-10] if s.endswith('-cam-filmi') and s not in BB else None
    i=t.index('<article>');j=t.index('</article>',i);a,n=iclink(t[i:j],me or (s+'/' if s in BB else None),d,18 if me or s in BB else 6,KLX if me or s in BB else KL);t=t[:i]+a+t[j:]
    if me:
      kt='<div><h3>Birlikte düşünün</h3><ul>'+''.join(f'<li>{ic("ok")}<a href="{d}{x}-cam-filmi/">{AD_[x]}</a></li>' for x in BD[me].split())+'</ul></div>'
      i=t.index('</aside>');t=t[:i]+kt+t[i:]
      l=list(dict.fromkeys(TERS.get(me,[])+YED.get(me,[])))
      for x in ['cam-filmi-nedir','gunes-kontrol-filminde-ton-secimi','buzlu-cam-ofis-bant-mi-tam-kaplama-mi']:
        if len(l)<3 and x not in l:l.append(x)
      by='<section class="s"><div class="w"><div class="hd"><h2>İlgili yazılar</h2></div>'+bk([RB[x] for x in l[:3]]).replace('@assets',d+'assets').replace('href="@',f'href="{d}')+'</div></section>'
      i=t.rindex('<section class="s z">');t=t[:i]+by+t[i:]
  top+=n;open(p,'w').write(t)
print('metin ici link',top)
