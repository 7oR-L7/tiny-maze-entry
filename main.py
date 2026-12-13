import glob
p=glob.glob('/input/*')[0];s=open(p).read().split();i=1;o=[]
while i<len(s):
 R,C=map(int,s[i:i+2]);g='#'.join(s[i+2:i+2+R]);i+=R+2
 d=[-1]*len(g);q=[g.find('S')];d[q[0]]=0
 for x in q:
  for y in x-1,x+1,x-C-1,x+C+1:
   if 0<=y<len(g)and d[y]<0 and g[y]!='#':d[y]=d[x]+1;q+=y,
 o+=str(d[g.find('E')]),
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(o))
