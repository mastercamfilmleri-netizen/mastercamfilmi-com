# kullanim: python3 ekle.py il < metin ; metni son h2 bolumunden once ekler
import sys
f=f'mim/il/{sys.argv[1]}.txt';t=open(f).read().rstrip('\n');e=sys.stdin.read().strip('\n')
i=t.rindex('\n# ');open(f,'w').write(t[:i]+'\n'+e+t[i:]+'\n')
