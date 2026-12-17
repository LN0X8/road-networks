import os
from heapq import heappop,heappush
d=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output')
n=os.listdir(d)[0];a=list(map(int,open(d+'/'+n,'rb').read().split()));i=1;out=[]
for _ in range(a[0]):
 N,M,S=a[i],a[i+1],a[i+2];i+=3
 hubs=a[i:i+S];i+=S
 g=[[] for _ in range(N)]
 for _ in range(M):
  u,v,w=a[i],a[i+1],a[i+2];i+=3;g[u].append((v,w))
 dist=[-1]*N;h=[];cnt=tot=0
 for s in hubs:dist[s]=0;heappush(h,s)
 while h:
  x=heappop(h);u=x&8191;du=x>>13
  if du!=dist[u]:continue
  cnt+=1;tot+=du
  for v,w in g[u]:
   nd=du+w
   if dist[v]<0 or nd<dist[v]:dist[v]=nd;heappush(h,nd<<13|v)
 out.append(f"{cnt} {tot}")
open(o+'/'+n[:-3]+'.out','w').write('\n'.join(out))
