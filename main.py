import glob,json,re
g=glob.glob('/input/*')[0]
d=json.load(open(g,'rb'))
n,o,h,m=d.values()
f=re.findall
w=lambda s:[x for x in f(r'\w+',s)if x[0].isupper()]
t=lambda s:{x.lower()for x in f(r'\w+',s)if x[2:]}
v=t(m)
c=[]
for l in h:
 if l[0]=='u'and v&t(l[6:]):c+=w(l[6:])
a='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
W=a[a.index(o)+1]
r=' '.join([W,n]+c)
json.dump({'reply':r,'remember':[' '.join(w(m))or n]},open(f'/output/{g[7:-3]}.out','w'))