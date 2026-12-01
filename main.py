import json,os
from urllib.request import*
U=os.environ["MAKEFUN_ENV_URL"]
N=40000
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  c,d=r+a,f+b
  if 0<=c<8 and 0<=d<8:
   S[s].append(c*4+d//2);e,g=r+2*a,f+2*b
   if 0<=e<8 and 0<=g<8:J[s].append((c*4+d//2,e*4+g//2))
V=[[0]*32 for _ in range(5)];X=((1,2),(3,4))
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2;c=(4-abs(f-3.5))*2;d=(4-abs(r-3.5))*2
 V[1][s]=100+r*6+c+(6 if r<1 else 0);V[2][s]=300+c+d;V[3][s]=-100-(7-r)*6-c-(6 if r>6 else 0);V[4][s]=-300-c-d
E=0;T={};n=0;K={};H={}
class A(Exception):pass
def C(b,w,s,p,c,q,o):
 d=X[1-w];f=0;g=q==2 or q==4
 for x,y in J[s]:
  if not g and(y>s)==(w==1):continue
  if b[x]in d and b[y]==0:
   f=1;v=b[x];b[x]=0;b[y]=q;b[s]=0
   if q==1 and y>27:o.append((p+(y,),c+(x,)))
   elif q==3 and y<4:o.append((p+(y,),c+(x,)))
   else:C(b,w,y,p+(y,),c+(x,),q,o)
   b[s]=q;b[y]=0;b[x]=v
 if not f and c:o.append((p,c))
def G(b,w):
 m=X[w];d=X[1-w];c=[];q=[]
 for s in range(32):
  p=b[s]
  if p not in m:continue
  g=p==2 or p==4;h=0
  for x,y in J[s]:
   if not g and(y>s)==(w==1):continue
   if b[x]in d and b[y]==0:h=1;break
  if h:C(b,w,s,(s,),(),p,c)
  else:
   for t in S[s]:
    if not g and(t>s)==(w==1):continue
    if b[t]==0:q.append(((s,t),()))
 return c if c else q
def P(b,p,c):
 global E
 q=b[p[0]];E-=V[q][p[0]];b[p[0]]=0
 for x in c:E-=V[b[x]][x];b[x]=0
 z=q==1 and p[-1]>27 or q==3 and p[-1]<4;q+=z
 b[p[-1]]=q;E+=V[q][p[-1]];return(q,z)
def W(b,p,c,i,v):
 global E
 q,z=i;E-=V[q][p[-1]];b[p[-1]]=0;o=1 if q==2 and z else 3 if q==4 and z else q;b[p[0]]=o;E+=V[o][p[0]]
 for x,y in zip(c,v):b[x]=y;E+=V[y][x]
def Q(b,w,a,B,y):
 global n
 n+=1
 if n>N:raise A()
 t=E if w==0 else-E
 if t>=B:return B
 if t>a:a=t
 m=G(b,w)
 if not m:return-100000+y
 if not m[0][1]:return a
 m.sort(key=lambda m:-len(m[1]))
 for p,c in m:
  cp=[b[x]for x in c];i=P(b,p,c)
  try:v=-Q(b,1-w,-B,-a,y+1)
  finally:W(b,p,c,i,cp)
  if v>=B:return B
  if v>a:a=v
 return a
def R(b,w,d,a,B,y):
 global n
 n+=1
 if n>N:raise A()
 if d<=0:return Q(b,w,a,B,y)
 k=(bytes(b),w);e=T.get(k)
 if e is not None and e[0]>=d:
  _,v,f,_=e
  if f==0:return v
  if f==1 and v>=B:return v
  if f==2 and v<=a:return v
 m=G(b,w)
 if not m:return-100000+y
 t=e[3]if e is not None else None;g=K.get(y,())
 def o(x):
  p,c=x;s=-len(c)*100
  if t is not None and p==t:s-=10000
  if not c:s-=4000 if p in g else H.get((p[0],p[-1]),0)
  q=b[p[0]]
  if q==1 and p[-1]>27 or q==3 and p[-1]<4:s-=50
  return s
 m.sort(key=o);z=-100000;u=m[0];a0=a
 for p,c in m:
  cp=[b[x]for x in c];i=P(b,p,c)
  try:v=-R(b,1-w,d-1,-B,-a,y+1)
  finally:W(b,p,c,i,cp)
  if v>z:z=v;u=(p,c)
  if z>a:a=z
  if a>=B:
   if not c:
    l=K.setdefault(y,[])
    if p not in l:l.insert(0,p);del l[2:]
    H[(p[0],p[-1])]=H.get((p[0],p[-1]),0)+d*d
   break
 f=0 if z>a0 and z<B else(1 if z>=B else 2)
 T[k]=(d,z,f,u[0]);return z
def M(a,c):
 x,y=a//4,c//4
 if abs(y-x)!=2:return None
 return(x+y)//2*4+((a%4)*2+x%2+(c%4)*2+y%2)//4
def Y(s):
 q=s.split();b=[0]*32
 for i,c in enumerate(q[0]):b[i]="bBwW".find(c)+1
 return b,0 if q[1]=='b' else 1
def O(p,d):
 r=Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 with urlopen(r)as x:return json.load(x)
def Z(b,w,l):
 global E,n
 E=0
 for s in range(32):E+=V[b[s]][s]
 if len(l)==1:return l[0]
 p=[]
 for m in l:
  q=tuple((int(m[i+1])-1)*4+(ord(m[i])-97)//2 for i in range(0,len(m),2));c=tuple(x for x in(M(a,z)for a,z in zip(q,q[1:]))if x is not None);p.append((m,q,c))
 z=p[0][0];n=0;K.clear();H.clear()
 try:
  for d in range(1,41):
   s=[];a,B=-100000,100000
   for m,q,c in p:
    cp=[b[x]for x in c];i=P(b,q,c)
    try:v=-R(b,1-w,d-1,-B,-a,0)
    finally:W(b,q,c,i,cp)
    s.append((v,m))
    if v>a:a=v
   s.sort(key=lambda t:-t[0]);z=s[0][1]
 except A:pass
 return z
if __name__=="__main__":
 while 1:
  g=O("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,w=Y(g["position"]);m=Z(b,w,g["legal_moves"]);g=O("/move",{"game":g["game"],"move":m})
