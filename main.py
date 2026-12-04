from re import*
from glob import*
from json import*
l=lambda i:findall(r'\w{3,}',i.lower())
j=lambda i:[f for f in i.split()if f!=f.lower()]
a=dict.fromkeys
for n in glob('/input/*'):
 w,o,g,d=load(open(n,'rb')).values();m=[w];p=0
 for y in g:
  if y<'d':p=l(y)[1:]
  elif{*l(d)}&{*l(y)[1:]}:m+=j(y)
 r=' '.join(a(m))+(' alone calm rant',' hug yay',' hype game nap')[ord(o[-2])%3]
 dump({'reply':r+' hey'*(l(r)==p),'remember':[*a(j(d))]},open(f'/output{n[6:-2]}out','w'))