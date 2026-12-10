from bisect import*
from glob import*
f=glob('/input/*')[0]
w=open(f.replace('in','out'),'w').write
for s in [*open(f)][2::2]:
 d=[]
 for x in map(int,s.split()):i=bisect_left(d,x);d[i:i+1]=x,
 w(f'{len(d)}\n')
