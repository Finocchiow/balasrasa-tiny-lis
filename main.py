import os;from bisect import*
n=os.listdir('/input')[0]
s=map(int,open('/input/'+n).read().split())
o=''
for _ in[0]*next(s):
 d=[]
 for _ in[0]*next(s):x=next(s);j=bisect_left(d,x);d[j:j+1]=x,
 o+='%d\n'%len(d)
open('/output/'+n[:-2]+'out','w').write(o[:-1])
