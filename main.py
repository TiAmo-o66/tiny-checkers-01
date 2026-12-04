import json as j,os,urllib.request as u
E=os.getenv("MAKEFUN_ENV_URL") or exit("no env")
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   S[q*4+d]=x*4+y//2;x+=a;y+=b
   if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+y//2
P=[0]*32;K=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;m=[0,0,2,4,7,11,16,0][r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 P[q]=m;c=min(f,7-f)+min(r,7-r);K[q]=3*c-6
M=100000;L=10000;Y=(15<<28,15);D=[0];B=[0];T={};I=[[0,0]for _ in range(130)];H=[0]*2048
def q(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def V(b,w,k,s):
 m=p=0;x=b
 while x:
  l=x&-x;t=l.bit_length()-1;x^=l
  if k>>t&1:m+=200;p+=K[t]
  else:m+=100;p+=P[t]
 x=w
 while x:
  l=x&-x;t=l.bit_length()-1;x^=l;z=31-t
  if k>>t&1:m-=200;p-=K[z]
  else:m-=100;p-=P[z]
 n=(b|w).bit_count();v=m+p+int(m*(24-n)/96)
 return v if s==0 else -v
def G(b,w,k,s):
 us=b if s==0 else w;th=w if s==0 else b;oc=us|th;cr=Y[s];mv=[]
 def Z(g):return(0,1,2,3)if g else((0,1)if s==0 else(2,3))
 def jp(st,t,kg,ds,o2,h2,tk):
  an=0
  for d in ds:
   l=J[t*4+d]
   if l<0 or o2>>l&1:continue
   md=S[t*4+d]
   if not h2>>md&1:continue
   an=1;y=tk|1<<md
   if not kg and cr>>l&1:mv.append((st|l<<5|1024,y))
   else:jp(st,l,kg,ds,o2&~(1<<md),h2&~(1<<md),y)
  if not an and tk and (st|t<<5,tk) not in mv:mv.append((st|t<<5,tk))
 x=us
 while x:
  l=x&-x;t=l.bit_length()-1;x^=l;kg=k>>t&1;ds=Z(kg);jp(t,t,kg,ds,oc&~(1<<t),th,0)
 if mv:return mv,1
 x=us
 while x:
  l=x&-x;t=l.bit_length()-1;x^=l;kg=k>>t&1;ds=Z(kg)
  for d in ds:
   z=S[t*4+d]
   if z>=0 and not oc>>z&1:mv.append((t|z<<5|(1024 if not kg and cr>>z&1 else 0),0))
 return mv,0
def A2(m,c,b,w,k,s,t):
 f=m&31;z=m>>5&31;kg=k>>f&1
 if s==0:nb=b^(1<<f)|(1<<z);nw=w&~c
 else:nw=w^(1<<f)|(1<<z);nb=b&~c
 nk=k&~c
 if kg:nk^=(1<<f)|(1<<z)
 elif m>>10&1:nk|=1<<z
 return nb,nw,nk,0 if c else t+1
def R(b,w,k,s,t,g,d,a,be,pl):
 D[0]+=1
 if D[0]>=L:B[0]=1;return 0
 if t>=40:return 0
 mv,cp=G(b,w,k,s)
 if not mv:return -M+pl
 if g>=400:return 0
 if d<=0 and not cp:return V(b,w,k,s)
 y=(b,w,k,s,t);e=T.get(y);tm=-1;tc=0
 if e and e[0]>=d:
  v=e[2]
  if e[1]==1 or e[1]==2 and v>=be or e[1]==3 and v<=a:return v
  tm=e[3];tc=e[4]
 def o(m,c):
  if m==tm and c==tc:return 6000000
  if c:return 5000000+c.bit_count()*400+(c&k).bit_count()*300+(1024 if m>>10&1 else 0)
  if m>>10&1:return 4000000
  if m==I[pl][0]:return 3000001
  if m==I[pl][1]:return 3000000
  return H[s*1024+(m&1023)]
 mv.sort(key=lambda z:-o(z[0],z[1]));a0=a;bs=-M-1;bm=mv[0][0];bc=mv[0][1]
 for m,c in mv:
  nb,nw,nk,nq=A2(m,c,b,w,k,s,t);v=-R(nb,nw,nk,1-s,nq,g+1,d-1,-be,-a,pl+1)
  if B[0]:return 0
  if v>bs:bs=v;bm=m;bc=c
  if v>a:a=v
  if a>=be:
   if not c and not m>>10&1:
    if I[pl][0]!=m:I[pl][1]=I[pl][0];I[pl][0]=m
    H[s*1024+(m&1023)]+=d*d+1
   break
 T[y]=(d,1 if a0<bs<be else 2 if bs>=be else 3,bs,bm,bc)
 return bs
def P2(p,bo):
 r=u.Request(E+p,data=j.dumps(bo).encode())
 with u.urlopen(r) as x:return j.load(x)
def C(pos,lg,gp):
 bd=pos.split();s=0 if bd[1]=='b' else 1;t=int(bd[2]);b=w=k=0
 for i,ch in enumerate(bd[0]):
  if ch!='.':
   if ch in 'bB':b|=1<<i
   else:w|=1<<i
   if ch.isupper():k|=1<<i
 if len(lg)==1:return lg[0]
 rt=[];cr=Y[s]
 for mv in lg:
  pa=[q(mv[i:i+2]) for i in range(0,len(mv),2)];c=0
  for i in range(len(pa)-1):
   if abs(pa[i+1]-pa[i])>6:
    r1=pa[i]//4;f1=(pa[i]%4)*2+r1%2;r2=pa[i+1]//4;f2=(pa[i+1]%4)*2+r2%2;c|=1<<((r1+r2)//2*4+(f1+f2)//2//2)
  rt.append([pa[0]|pa[-1]<<5|(1024 if cr>>pa[-1]&1 and not k>>pa[0]&1 else 0),c,mv,0])
 D[0]=0
 if len(T)>800000:T.clear()
 for d in range(1,11):
  B[0]=0;al=-M-1
  for r in rt:
   nb,nw,nk,nq=A2(r[0],r[1],b,w,k,s,t);r[3]=-R(nb,nw,nk,1-s,nq,gp+1,d-1,-M-1,-al,1)
   if B[0]:break
   if r[3]>al:al=r[3]
  if B[0]:break
  rt.sort(key=lambda z:-z[3]);best=rt[0][2]
 return best
while 1:
 g=P2("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P2("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g["plies"])})
