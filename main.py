from bisect import*
from glob import*
f=glob('/input/*')[0]
o=''
for s in open(f).readlines()[2::2]:
 d=[]
 for x in map(int,s.split()):i=bisect_left(d,x);d[i:i+1]=[x]
 o+=f'{len(d)}\n'
open(f.replace('in','out'),'w').write(o)
