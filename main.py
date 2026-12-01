import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
S=[[-1]*4 for _ in range(32)];J=[r[:] for r in S]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q][d]=x*4+(y>>1)
A=[0,0,2,4,7,11,16,0]
MP=[0]*32;KP=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=A[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f in(0,7):m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 MP[q]=m;KP[q]=3*(min(f,7-f)+min(r,7-r))-6
def jp(sq,st,kg,fi,la,oc,th,tk,cr,out):
 a=0
 for d in range(fi,la+1):
  l=J[sq][d]
  if l<0 or oc>>l&1:continue
  m=S[sq][d]
  if not th>>m&1:continue
  a=1;t=tk|1<<m
  if not kg and cr>>l&1:out.append((st,l,t,1))
  else:jp(l,st,kg,fi,la,oc&~(1<<m),th&~(1<<m),t,cr,out)
 if not a and tk:out.append((st,sq,tk,0))
def gn(B,W,K,sd):
 us=B if sd==0 else W;th=W if sd==0 else B;cr=0xF0000000 if sd==0 else 15;out=[];m=us
 D=lambda kg:(0,3) if kg else (0,1) if sd==0 else (2,3)
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1
  fi,la=D(kg)
  jp(q,q,kg,fi,la,(us|th)&~(1<<q),th,0,cr,out)
 if out:return out
 m=us
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l;kg=K>>q&1
  fi,la=D(kg)
  for d in range(fi,la+1):
   t=S[q][d]
   if t>=0 and not(us|th)>>t&1:out.append((q,t,0,0 if kg else 1 if cr>>t&1 else 0))
 return out
def ev(B,W,K,sd):
 a=p=0;m=B
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if K>>q&1:a+=175;p+=KP[q]
  else:a+=100;p+=MP[q]
 m=W
 while m:
  l=m&-m;q=l.bit_length()-1;m^=l
  if K>>q&1:a-=175;p-=KP[31-q]
  else:a-=100;p-=MP[31-q]
 n=B.bit_count()+W.bit_count();s=a+p+a*(24-n)//96
 return s if sd==0 else -s
T={};V=[0];C=[0];L=[[0,0] for _ in range(128)];E=TimeoutError;H={}
def ap(B,W,K,sd,v):
 f,t,c,r=v;X=((B if sd==0 else W)&~(1<<f))|1<<t;Y=(W if sd==0 else B)&~c;N=K&~c&~(1<<f)
 if r or K>>f&1:N|=1<<t
 return (X,Y,N) if sd==0 else (Y,X,N)
def sr(B,W,K,sd,dp,al,be,pl):
 V[0]+=1
 if V[0]>C[0]:raise E
 M=gn(B,W,K,sd)
 if not M:return pl-100000
 if dp<=0 and not M[0][2]:return ev(B,W,K,sd)
 ky=B|W<<32|K<<64|sd<<96;t=T.get(ky);tm=None
 if t and t[0]>=dp:
  if t[2]==0:return t[1]
  if t[2]==1 and t[1]>=be:return t[1]
  if t[2]==2 and t[1]<=al:return t[1]
  tm=t[3]
 def ok(v):return -(5000*(v==tm)+50*v[3]+100*(v[0]*32+v[1] in L[pl])+(1000+v[2].bit_count()*100 if v[2] else 0))-H.get((sd,v[0],v[1]),0)
 M.sort(key=ok);bs=-10**9;bm=M[0];fl=2;a=al;F=1
 for v in M:
  NB,NW,NK=ap(B,W,K,sd,v)
  if F:sc=-sr(NB,NW,NK,1-sd,dp-1,-be,-a,pl+1);F=0
  else:
   sc=-sr(NB,NW,NK,1-sd,dp-1,-a-1,-a,pl+1)
   if a<sc<be:sc=-sr(NB,NW,NK,1-sd,dp-1,-be,-a,pl+1)
  if sc>bs:
   bs=sc;bm=v
   if sc>a:a=sc;fl=0
   if a>=be:
    fl=1
    if not v[2]:
     L[pl][1]=L[pl][0];L[pl][0]=v[0]*32+v[1]
     H[(sd,v[0],v[1])]=H.get((sd,v[0],v[1]),0)+dp*dp
    break
 T[ky]=(dp,bs,fl,bm)
 return bs
def root(B,W,K,sd,bud):
 M=gn(B,W,K,sd)
 if len(M)==1:return M[0]
 if len(T)>300000:T.clear()
 bs=M[0]
 for d in range(1,17):
  V[0]=0;C[0]=bud
  try:
   M.sort(key=lambda v:v!=bs);a=-10**9;bb=M[0];al=-10**9
   for v in M:
    NB,NW,NK=ap(B,W,K,sd,v)
    sc=-sr(NB,NW,NK,1-sd,d-1,-10**9,-al,1)
    if sc>a:a=sc;bb=v
    if sc>al:al=sc
   bs=bb
  except E:break
  if a>90000:break
 return bs
def post(p,b):
 q=u.Request(U+p,data=json.dumps(b).encode())
 with u.urlopen(q) as r:return json.load(r)
def cap(p):
 c=0
 for a,b in zip(p,p[1:]):
  ra,rb=a>>2,b>>2
  if abs(rb-ra)==2:
   m=(ra+rb)//2;f=(a&3)+(b&3)+(ra&1)
   c|=1<<m*4+((f-(m&1))//2)
 return c
while (g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  P,sd,q=g["position"].split();B=W=K=0
  for i,ch in enumerate(P):
   if ch=="b":B|=1<<i
   elif ch=="B":B|=1<<i;K|=1<<i
   elif ch=="w":W|=1<<i
   elif ch=="W":W|=1<<i;K|=1<<i
  sd=0 if sd=="b" else 1
  mv=root(B,W,K,sd,8000);by={}
  for ms in g["legal_moves"]:
   p=[(int(ms[i+1])-1)*4+(ord(ms[i])-97>>1) for i in range(0,len(ms),2)];by[(p[0],p[-1],cap(p))]=ms
  g=post("/move",{"game":g["game"],"move":by[(mv[0],mv[1],mv[2])]})
