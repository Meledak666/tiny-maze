from glob import*
p=glob('/input/*')[0]
l=open(p).read().split()
o=''
i=1
while i<len(l):
 r,c=int(l[i]),int(l[i+1]);i+=2
 g='\n'.join(l[i:i+r]);i+=r
 w=c+1;e=g.index('E')
 d={g.index('S'):0};q=[*d]
 for x in q:
  for y in x-1,x+1,x-w,x+w:
   if 0<=y<len(g)and g[y]>'#'and y not in d:d[y]=d[x]+1;q+=[y]
 o+=str(d.get(e,-1))+'\n'
open(p.replace('in','out'),'w').write(o)
