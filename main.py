import json,os
from urllib.request import Request,urlopen
XY=[(2*(i%4)+(i//4&1),i//4) for i in range(32)]
NM=[chr(97+x)+str(y+1) for x,y in XY]
def ID(x,y):
 return y*4+x//2 if -1<x<8 and -1<y<8 else -1
DR=((-1,1),(1,1),(-1,-1),(1,-1))
NB=[[(ID(x+dx,y+dy),ID(x+2*dx,y+2*dy)) for dx,dy in DR] for x,y in XY]
CEN=(2,4,5,3,3,5,4,2)
MB=[100+y*6+CEN[x] for x,y in XY]
MW=[MB[ID(x,7-y)] for x,y in XY]
KB=[292+CEN[x] for x,y in XY]
def dirs(p):
 return (0,1) if p=='b' else (2,3) if p=='w' else (0,1,2,3)
def caps(b,i,path,out):
 p=b[i];f='wW' if p in 'bB' else 'bB';grew=False
 for d in dirs(p):
  a,l=NB[i][d]
  if a>=0 and l>=0 and b[a] in f and b[l]=='.':
   grew=True;t=b[a];b[a]='.';b[i]='.';b[l]=p
   if (p=='b' and l>=28) or (p=='w' and l<4):out.append(path+[l])
   else:caps(b,l,path+[l],out)
   b[a]=t;b[i]=p;b[l]='.'
 if not grew and len(path)>1:out.append(path)
def gen(b,s,cap=False):
 j=[];q=[]
 for i in range(32):
  p=b[i]
  if p in ('bB' if s=='b' else 'wW'):
   caps(b,i,[i],j)
   if not cap:
    for d in dirs(p):
     a=NB[i][d][0]
     if a>=0 and b[a]=='.':q.append([i,a])
 return j if j or cap else q
def apply(b,m):
 b=b[:];p=b[m[0]];b[m[0]]='.'
 for u,v in zip(m,m[1:]):
  if abs(XY[u][0]-XY[v][0])==2:b[ID((XY[u][0]+XY[v][0])//2,(XY[u][1]+XY[v][1])//2)]='.'
 if p=='b' and m[-1]>=28:p='B'
 if p=='w' and m[-1]<4:p='W'
 b[m[-1]]=p
 return b
SG={'b':MB,'B':KB,'w':[-v for v in MW],'W':[-v for v in KB]}
def ev(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p!='.':t+=SG[p][i];n+=1
 if n<12:t+=t*(12-n)//72
 return t if s=='b' else -t
INF=10**7;MATE=10**5
TT={};KL=[[None,None] for _ in range(96)]
ND=[0];BUD=[0]
class TO(Exception):pass
def mscore(b,m,tm,ply):
 if tm is not None and m==tm:return 1<<22
 u,v=m[0],m[1]
 if abs(XY[u][0]-XY[v][0])==2:
  w=b[ID((XY[u][0]+XY[v][0])//2,(XY[u][1]+XY[v][1])//2)]
  return (1<<20)+(100+200*(w<'a'))*16-(100+200*(b[u]<'a'))
 if KL[ply][0]==m:return 1<<17
 if KL[ply][1]==m:return 1<<16
 return 0
def order(b,ms,tm,ply):
 return sorted(ms,key=lambda m:-mscore(b,m,tm,ply))
def qs(b,s,a,be,ply):
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 js=gen(b,s,True)
 if not js:return -MATE+ply if not gen(b,s) else ev(b,s)
 o='w' if s=='b' else 'b'
 for m in order(b,js,None,ply):
  v=-qs(apply(b,m),o,-be,-a,ply+1)
  if v>a:a=v
  if a>=be:break
 return a
def sr(b,s,dep,a,be,ply):
 if dep<=0:return qs(b,s,a,be,ply)
 ND[0]+=1
 if ND[0]>BUD[0]:raise TO
 k=''.join(b)+s;e=TT.get(k);tm=None;a0=a
 if e:
  tm=e[3]
  if e[0]>=dep:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 ms=gen(b,s)
 if not ms:return -MATE+ply
 o='w' if s=='b' else 'b';best=-INF;bm=None
 for n,m in enumerate(order(b,ms,tm,ply)):
  nb=apply(b,m);jump=abs(XY[m[0]][0]-XY[m[1]][0])==2
  if n==0:v=-sr(nb,o,dep-1,-be,-a,ply+1)
  else:
   d=dep-1-(1 if dep>=3 and n>=3 and not jump else 0)
   v=-sr(nb,o,d,-a-1,-a,ply+1)
   if v>a and (d<dep-1 or v<be):v=-sr(nb,o,dep-1,-be,-a,ply+1)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:
   if not jump and KL[ply][0]!=m:KL[ply][1]=KL[ply][0];KL[ply][0]=m
   break
 TT[k]=(dep,best,0 if a0<best<be else 1 if best>a0 else 2,bm)
 return best
def pick(b,s,legal):
 by={''.join(NM[i] for i in m):m for m in gen(b,s)}
 ms=[by[x] for x in legal if x in by] or list(by.values())
 if len(ms)==1:return ms[0]
 n=sum(1 for p in b if p!='.')
 BUD[0]=(22000,12000,6500,3800)[(n>7)+(n>12)+(n>18)]
 TT.clear()
 for r in KL:r[0]=r[1]=None
 ND[0]=0;prev=bm=ms[0];o='w' if s=='b' else 'b'
 for dep in range(1,64):
  try:
   cand=order(b,ms,prev,0);a=-INF
   for m in cand:
    v=-sr(apply(b,m),o,dep-1,-INF,-a,1)
    if v>a:a=v;bm=m
   prev=bm;ms=cand
  except TO:break
 return bm
U=os.environ['MAKEFUN_ENV_URL']
def post(p,d):
 q=Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(urlopen(q))
while True:
 g=post('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  z=g['position'].split();m=pick(list(z[0]),z[1],g['legal_moves'])
  g=post('/move',{'game':g['game'],'move':''.join(NM[i] for i in m)})
