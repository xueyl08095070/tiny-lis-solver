from bisect import*
s=iter(map(int,open(0).read().split()))
for _ in[0]*next(s):
 a=[]
 for _ in[0]*next(s):
  x=next(s);i=bisect_left(a,x);a[i:i+1]=[x]
 print(len(a))
