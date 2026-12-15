import os
try:n=os.listdir('/input')[0];d=open('/input/'+n).read()
except:n=0;d=open(0).read()
t=d.split();i=1;s=''
for _ in range(int(t[0])):
 R,C=map(int,t[i:i+2]);i+=2;C+=2
 g='#'*C+''.join(f'#{r}#'for r in t[i:i+R])+'#'*C;i+=R
 x=g.find('S');q=[(x,0)];v={x};a=-1
 for x,d in q:
  if g[x]=='E':a=d;break
  for y in x-1,x+1,x-C,x+C:
   if g[y]>'#'and y not in v:v.add(y);q+=[(y,d+1)]
 s+=f'{a}\n'
if n:open('/output/'+n[:-2]+'out','w').write(s)
else:print(s,end='')
