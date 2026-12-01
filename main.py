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
def jp(a,c):return ((K[a]+K[c])//2)*4+((F[a]+F[c])//2)//2
def domv(b,m):
 b=b[:];p=b[m[0]];b[m[0]]=0
 for a,c in zip(m,m[1:]):
  if abs(K[c]-K[a])==2:b[jp(a,c)]=0
  b[c]=p;b[a]=0
 if p==1 and K[m[-1]]==7:b[m[-1]]=2
 if p==-1 and K[m[-1]]==0:b[m[-1]]=-2
 return b
def nm(s):return chr(97+F[s])+str(K[s]+1)
def board(p):
 q=p.split();b=[(0,1,2,-1,-2)['.bBwW'.index(c)]for c in q[0]]
 return b,1 if q[1]=='b' else -1
def ev(b):
 t=0
 for s in range(32):
  p=b[s]
  if p==1:t+=100+6*K[s]+(3 if F[s] in(3,4)else 0)+(10 if K[s]==0 else 0)
  elif p==-1:t-=100+6*(7-K[s])+(3 if F[s] in(3,4)else 0)+(10 if K[s]==7 else 0)
  elif p==2:t+=300+(4 if 2<=F[s]<=5 and 2<=K[s]<=5 else 0)
  elif p==-2:t-=300+(4 if 2<=F[s]<=5 and 2<=K[s]<=5 else 0)
 return t
T={};KL={};ND=[0];CAP=25000
class AB(Exception):pass
def srch(b,sd,d,al,be):
 ND[0]+=1
 if ND[0]>CAP:raise AB
 ms=moves(b,sd)
 if not ms:return -9999
 if d<=0:
  v=sd*ev(b)
  cs=[m for m in ms if abs(K[m[1]]-K[m[0]])==2]
  if not cs:return v
  if v>=be:return v
  if v>al:al=v
  for m in cs:
   x=-srch(domv(b,m),-sd,d-1,-be,-al)
   if x>al:al=x
   if al>=be:return al
  return al
 key=(tuple(b),sd,d);e=T.get(key)
 if e:
  s,f,mv=e
  if f==0:return s
  if f==1 and s>=be:return s
  if f==2 and s<=al:return s
 else:mv=None
 kl=KL.get(d,())
 def sc(m):
  if m==mv:return 9000
  if abs(K[m[1]]-K[m[0]])==2:return 1000+abs(b[jp(m[0],m[1])])*100
  if m in kl:return 500
  return 0
 ms.sort(key=sc,reverse=True)
 best=-99999;bm=None;fl=2
 for m in ms:
  x=-srch(domv(b,m),-sd,d-1,-be,-al)
  if x>best:best=x;bm=m
  if best>al:al=best
  if al>=be:fl=1;break
 if fl==1 and bm:
  kl=KL.get(d,[])
  if bm not in kl:KL[d]=[bm]+kl[:1]
 T[key]=(best,fl,bm)
 return best
def root(b,sd):
 T.clear();KL.clear()
 ms=moves(b,sd)
 if len(ms)==1:return ''.join(nm(s)for s in ms[0])
 best=ms[0];ND[0]=0
 for d in range(1,11):
  bb=best
  try:
   al=-99999;be=99999
   om=[best]+[m for m in ms if m!=best]
   om.sort(key=lambda m:0 if m==best else(1 if abs(K[m[1]]-K[m[0]])==2 else 2))
   for m in om:
    x=-srch(domv(b,m),-sd,d-1,-be,-al)
    if x>al:al=x;bb=m
    if al>=be:break
   best=bb
  except AB:break
 return ''.join(nm(s)for s in best)
def main():
 while True:
  g=post('/game',{})
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   try:
    b,sd=board(g['position']);mv=root(b,sd)
    if mv not in g['legal_moves']:mv=g['legal_moves'][0]
   except Exception:mv=g['legal_moves'][0]
   try:g=post('/move',{'game':g['game'],'move':mv})
   except Exception:
    try:g=post('/game',{})
    except Exception:return
if __name__=='__main__':main()
