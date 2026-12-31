# ilce sayfalari + Hakkimizda : kur4 icinden, hizmet sayfalari kurulmadan once ILCE okunur
import glob
def ilce_oku():
  R=[];x=None
  for f in sorted(glob.glob(S+'mim/ilce/*.txt')):
    for z in open(f).read().split('\n'):
      z=z.replace("'",'’').strip()
      if not z:continue
      if z[0]=='@':
        a,s,y,f_,k=z[1:].split('|');x=dict(a=a,s=s+'-cam-filmi',y=y,f=f_,k=k.split(','),m=[],c=[],q=[]);R.append(x)
      elif z[:2]=='# ':x['m'].append([z[2:],''])
      elif z[:2]=='L ':x['l']=z[2:]
      elif z[:2]=='D ':x['d']=z[2:]
      elif z[:2]=='N ':x['n']=z[2:].split('|')
      elif z[:2]=='* ':x['c'].append(z[2:].split('|'))
      elif z[:2]=='? ':x['q'].append(z[2:].split('|'))
      else:x['m'][-1][1]+=('</p><p>' if x['m'][-1][1] else '')+z
  for x in R:
    assert len(x['d'])<=160 and len(x['m'])>=4 and len(x['c'])==4 and len(x['q'])>=3 and len(x['n'])==2,(x['a'],len(x['d']),len(x['m']),len(x['c']),len(x['q']))
  return R
ILCE=ilce_oku()
ILS={x['a']:x['s'] for x in ILCE}
def ilce_menu():
  o=''
  for y in('Avrupa','Anadolu'):
    o+=f'<li class="gb2">{y} Yakası</li>'+''.join(f'<li><a href="@{ILS[a]}/">{a}</a></li>' for a in (AVR if y=='Avrupa' else AND_))
  return o
AVR='Arnavutköy Avcılar Bağcılar Bahçelievler Bakırköy Başakşehir Bayrampaşa Beşiktaş Beylikdüzü Beyoğlu Büyükçekmece Çatalca Esenler Esenyurt Eyüpsultan Fatih Gaziosmanpaşa Güngören Kağıthane Küçükçekmece Sarıyer Silivri Sultangazi Şişli Zeytinburnu'.split()
AND_='Adalar Ataşehir Beykoz Çekmeköy Kadıköy Kartal Maltepe Pendik Sancaktepe Sultanbeyli Şile Tuzla Ümraniye Üsküdar'.split()
assert set(AVR+AND_)==set(ILS)
