import os
d=os.listdir('/input')[0]
a=open('/input/'+d).read().split()
f=open('/output/'+d[:-2]+'out','w')
k=1
for _ in[0]*int(a[0]):
 r,c=map(int,a[k:k+2]);k+=2;h=c+1;b='#'*(h+1)
 g=b+'#'.join(a[k:k+r])+b;k+=r
 s,e=map(g.find,'SE');q=v={s};n=0
 while q and e not in q:
  n+=1;q={j for i in q for j in(i-1,i+1,i-h,i+h)if g[j]!='#'and j not in v};v|=q
 print(n*(e in q)or-1,file=f)
