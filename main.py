from bisect import*
from glob import*
f=glob('/input/*')[0]
s=iter(map(int,open(f).read().split()))
o=''
for _ in[0]*next(s):
 a=[]
 for _ in[0]*next(s):
  x=next(s);i=bisect_left(a,x);a[i:i+1]=[x]
 o+=str(len(a))+'\n'
open('/output/'+f[7:-2]+'out','w').write(o)
