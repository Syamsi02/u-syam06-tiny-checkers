import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
R=[s//4 for s in range(32)]
C=[(s%4)*2+(s//4)%2 for s in range(32)]
NB=[[] for _ in range(32)]
JM=[[] for _ in range(32)]
for s in range(32):
 r,f=R[s],C[s]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:
   NB[s].append(x*4+y//2)
   x2,y2=r+2*a,f+2*b
   if 0<=x2<8 and 0<=y2<8:JM[s].append((x*4+y//2,x2*4+y2//2))
def sq2nm(s):return F[C[s]]+str(R[s]+1)
def nm2sq(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def cap(b,cur,pc,s,pa,ta,va,ou):
 f=0
 for m,l in JM[cur]:
  if b[l]==0 and b[m]*s<0 and (abs(pc)==2 or (R[l]-R[cur])*s>0):
   f=1;v=b[m];b[m]=0;b[cur]=0;b[l]=pc
   if abs(pc)==1 and (R[l]==7 and s>0 or R[l]==0 and s<0):
    ou.append((pa+(l,),ta+(m,),pc,va+(v,)))
   else:cap(b,l,pc,s,pa+(l,),ta+(m,),va+(v,),ou)
   b[l]=0;b[cur]=pc;b[m]=v
 if not f and len(pa)>1:ou.append((pa,ta,pc,va))
def gen(b,s,co=False):
 cs=[]
 for i,p in enumerate(b):
  if p*s>0:cap(b,i,p,s,(i,),(),(),cs)
 if cs:return cs
 if co:return []
 ms=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  for t in NB[i]:
   if b[t]==0 and (abs(p)==2 or (R[t]-R[i])*s>0):ms.append(((i,t),(),p,()))
 return ms
def do(b,m):
 pa,ta,pc,va=m
 for x in ta:b[x]=0
 b[pa[0]]=0;v=pc
 if abs(pc)==1 and (R[pa[-1]]==7 and pc>0 or R[pa[-1]]==0 and pc<0):v=pc*2
 b[pa[-1]]=v
def un(b,m):
 pa,ta,pc,va=m
 b[pa[-1]]=0;b[pa[0]]=pc
 for x,v in zip(ta,va):b[x]=v
BM=tuple(100+5*R[i]+(2 if C[i] in(3,4) else 0)+(4 if R[i]==0 else 0) for i in range(32))
BK=tuple(180+6-abs(C[i]-3)-abs(R[i]-3) for i in range(32))
E=[0]*160
for i in range(32):
 E[96+i]=BM[i];E[128+i]=BK[i];E[32+i]=-BM[31-i];E[i]=-BK[31-i]
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:t+=E[(p+2)*32+i]
 return t*s
class A(Exception):pass
N=[0];CAP=30000;TT={};H={}
def qu(b,s,a,be,ms=None):
 N[0]+=1
 if N[0]>CAP:raise A
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 cs=ms if ms is not None else gen(b,s,True)
 for m in cs:
  if not m[1]:continue
  do(b,m);v=-qu(b,-s,-be,-a);un(b,m)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,s,d,a,be):
 N[0]+=1
 if N[0]>CAP:raise A
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 ms=gen(b,s)
 if not ms:return -9999-d
 if d==0:return qu(b,s,a,be,ms)
 ms.sort(key=lambda m:(-len(m[1]),-sum(map(abs,m[3])),-H.get((m[0][0],m[0][-1]),0)))
 if e: 
  try:ms.remove(e[3]);ms.insert(0,e[3])
  except ValueError:pass
 bv=-99999;bm=None;a0=a
 for m in ms:
  do(b,m);v=-sr(b,-s,d-1,-be,-a);un(b,m)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:
   if not m[1]:
    k2=(m[0][0],m[0][-1]);H[k2]=H.get(k2,0)+d*d
   break
 fl=2 if bv<=a0 else 1 if bv>=be else 0
 if len(TT)>150000:TT.clear()
 TT[k]=(d,bv,fl,bm)
 return bv
def mvstr(m):return "".join(sq2nm(x) for x in m[0])
def choose(b,s,legal):
 ms=gen(b,s)
 if len(ms)==1:return mvstr(ms[0])
 best=ms[0]
 for d in range(1,10):
  N[0]=0
  try:
   sc=[]
   for m in ms:
    do(b,m);v=-sr(b,-s,d-1,-99999,99999);un(b,m);sc.append((v,m))
   sc.sort(key=lambda x:-x[0]);ms=[m for _,m in sc];best=ms[0]
  except A:break
 return mvstr(best)
def post(p,bo):
 q=u.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
def bd(pos):
 mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
 return [mp[c] for c in pos.split()[0]]
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=bd(g["position"]);s=1 if g["position"].split()[1]=="b" else -1
  try:mv=choose(b,s,g["legal_moves"])
  except Exception:
   mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
