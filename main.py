import os,json,urllib.request as u
E=os.environ;U=E['MAKEFUN_ENV_URL']
def post(p,d):
 r=u.urlopen(u.Request(U+p,json.dumps(d).encode(),{'Content-Type':'application/json'}),timeout=9)
 return json.load(r)
F=[(s%4)*2+((s//4)&1)for s in range(32)];K=[s//4 for s in range(32)]
N=[]
for s in range(32):
 d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  f=F[s]+df;r=K[s]+dr
  if 0<=f<8 and 0<=r<8:
   t=r*4+f//2;g=F[s]+2*df;h=K[s]+2*dr;j=h*4+g//2 if 0<=g<8 and 0<=h<8 else -1;d.append((t,j))
  else:d.append((-1,-1))
 N.append(d)
PB=tuple(6*K[s]+(10 if K[s]==0 else 0)+(3 if F[s] in(3,4)else 0)for s in range(32))
KB=tuple(4 if 2<=F[s]<=5 and 2<=K[s]<=5 else 0 for s in range(32))
def cap(b,sd,s,pa,o):
 c=0
 for t,j in N[s]:
  if j>=0 and b[t]*sd<0 and not b[j] and(abs(b[s])>1 or(K[j]-K[s])*sd>0):
   p=b[s];v=b[t];b[s]=0;b[t]=0;b[j]=p
   if(sd>0 and K[j]==7)or(sd<0 and K[j]==0):o.append(pa+[j])
   elif not cap(b,sd,j,pa+[j],o):o.append(pa+[j])
   b[s]=p;b[t]=v;b[j]=0;c+=1
 return c
def moves(b,sd):
 o=[]
 for s in range(32):
  if b[s]*sd>0:cap(b,sd,s,[s],o)
 if o:return o
 for s in range(32):
  p=b[s]
  if p*sd>0:
   for t,j in N[s]:
    if t>=0 and not b[t] and(abs(p)>1 or(K[t]-K[s])*sd>0):o.append([s,t])
 return o
def domv(b,m):
 p=b[m[0]];b[m[0]]=0;v=[]
 for a,c in zip(m,m[1:]):
  if abs(F[c]-F[a])==2:
   q=(K[a]+K[c])//2*4+((F[a]+F[c])//2)//2;v.append((q,b[q]));b[q]=0
 k=p*2 if(p==1 and K[m[-1]]==7)or(p==-1 and K[m[-1]]==0)else p;b[m[-1]]=k
 return m[0],m[-1],p,v
def unmv(b,z):
 s,e,p,v=z;b[e]=0;b[s]=p
 for q,x in v:b[q]=x
def ev(b,sd):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PB[i]
  elif p==-1:s-=100+PB[31-i]
  elif p==2:s+=300+KB[i]
  elif p==-2:s-=300+KB[31-i]
 return s*sd+4
ND=[0];CAP=25000;INF=10**9;TT={};KI={}
def sr(b,sd,d,a,be):
 ND[0]+=1
 if ND[0]>CAP:raise ValueError
 ms=moves(b,sd)
 if not ms:return-99999
 a0=a;e=0
 if d<=0:
  ms=[m for m in ms if abs(F[m[1]]-F[m[0]])==2]
  if not ms:return ev(b,sd)
 else:
  k=(tuple(b),sd);e=TT.get(k)
  if e and e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1 and e[1]>=be:return e[1]
   if e[2]==2 and e[1]<=a:return e[1]
 ms.sort(key=lambda m:(-len(m),-((K[m[-1]]==7)or(K[m[-1]]==0))))
 if d>0:
  k2=KI.get(d)
  if k2 and k2 in ms:ms.remove(k2);ms.insert(0,k2)
 if e and e[3]in ms:ms.remove(e[3]);ms.insert(0,e[3])
 v=-INF;bm=ms[0]
 for m in ms:
  z=domv(b,m);x=-sr(b,-sd,d-1,-be,-a);unmv(b,z)
  if x>v:v=x;bm=m
  if v>a:a=v
  if a>=be:
   if d>0 and len(m)==2:KI[d]=m
   break
 if d>0:
  TT[k]=(d,v,2 if v<=a0 else 1 if v>=be else 0,bm)
  if len(TT)>150000:TT.clear()
 return v
def sq(n):return(int(n[1])-1)*4+(ord(n[0])-97)//2
def parse(m):return[sq(m[i:i+2])for i in range(0,len(m),2)]
def name(s):return chr(97+F[s])+str(K[s]+1)
def root(b,sd,legal):
 ms=[parse(m)for m in legal]
 if len(ms)==1:return legal[0]
 ms.sort(key=lambda m:(-len(m),-((K[m[-1]]==7)or(K[m[-1]]==0))))
 bm=ms[0]
 for d in(2,4,6,8,10):
  if d==10 and ND[0]>12000:break
  ND[0]=0;dv=-INF;dm=bm
  try:
   for m in ms:
    z=domv(b,m);x=-sr(b,-sd,d-1,-INF,INF);unmv(b,z)
    if x>dv:dv=x;dm=m
  except ValueError:break
  bm=dm;ms.remove(bm);ms.insert(0,bm)
 return ''.join(name(s)for s in bm)
def board(pos):
 q=pos.split();b=[(0,1,2,-1,-2)['.bBwW'.index(c)]for c in q[0]]
 return b,1 if q[1]=='b' else -1
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   try:
    b,sd=board(g['position']);mv=root(b,sd,g['legal_moves'])
   except Exception:mv=g['legal_moves'][0]
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:
    try:g=post('/game',{})
    except Exception:return
if __name__=='__main__':main()
