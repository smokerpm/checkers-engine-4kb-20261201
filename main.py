import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
N=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;L=[]
 for dr in(-1,1):
  for df in(-1,1):
   a=r+dr;c=f+df
   if 0<=a<8 and 0<=c<8:
    j=a*4+c//2;b=r+2*dr;d=f+2*df
    L.append((dr,j,b*4+d//2 if 0<=b<8 and 0<=d<8 else -1))
 N.append(L)
def sq(n):return (int(n[1])-1)*4+(ord(n[0])-97)//2
def nm(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
def gen(b,s):
 C=[]
 def jp(i,p,pa,ca):
  ex=False
  for dr,j,k in N[i]:
   if abs(p)==1 and dr!=s:continue
   if k>=0 and b[j]*s<0 and b[k]==0:
    ex=True;v=b[j];b[j]=0;b[i]=0
    cr=abs(p)==1 and (i//4+2*dr==7 if s>0 else i//4+2*dr==0)
    b[k]=2*s if cr else p
    if cr:C.append((pa+(k,),ca+(j,)))
    elif not jp(k,b[k],pa+(k,),ca+(j,)):C.append((pa+(k,),ca+(j,)))
    b[k]=0;b[j]=v;b[i]=p
  return ex
 for i,p in enumerate(b):
  if p*s>0:jp(i,p,(i,),())
 if C:return C
 Q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for dr,j,k in N[i]:
    if abs(p)==1 and dr!=s:continue
    if b[j]==0:Q.append(((i,j),()))
 Q.sort(key=lambda m:((m[0][1]//4==7 if s>0 else m[0][1]//4==0),m[0][1]//4 if s>0 else 7-m[0][1]//4),reverse=True)
 return Q
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   v=250 if abs(p)==2 else 100+((i//4) if p>0 else 7-i//4)*6+(3 if i%4 in(1,2) else 0)
   t+=v if p>0 else -v
 return t*s
BG=16000
D=0
T={}
class A(Exception):pass
def ap(b,m,s):
 p=b[m[0][0]];cs=[]
 for c in m[1]:cs.append(b[c]);b[c]=0
 b[m[0][0]]=0
 cr=abs(p)==1 and ((m[0][-1]//4)==7 if s>0 else (m[0][-1]//4)==0)
 b[m[0][-1]]=2*s if cr else p
 return p,cs
def un(b,m,p,cs):
 b[m[0][-1]]=0;b[m[0][0]]=p
 for c,v in zip(m[1],cs):b[c]=v
def sr(b,s,d,a,be):
 global D
 D+=1
 if D>BG:raise A
 ms=gen(b,s)
 if not ms:return -9999-d
 if d<=0:
  if d<-8 or not ms[0][1]:return ev(b,s)
  ms=[m for m in ms if m[1]]
 key=(tuple(b),s)
 e=T.get(key)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>a:a=e[1]
  if e[2]==2 and e[1]<be:be=e[1]
  if a>=be:return e[1]
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 best=-99999;bm=None;fl=2
 for m in ms:
  p,cs=ap(b,m,s)
  v=-sr(b,-s,d-1,-be,-a)
  un(b,m,p,cs)
  if v>best:best=v;bm=m
  if v>a:a=v
  if a>=be:fl=1;break
 else:fl=0
 if len(T)<200000:T[key]=(d,best,fl,bm)
 return best
def choose(pos,legal):
 b=[0]*32;mp={'b':1,'B':2,'w':-1,'W':-2}
 for i,ch in enumerate(pos.split()[0]):b[i]=mp.get(ch,0)
 s=1 if pos.split()[1]=='b' else -1
 ms=gen(b,s)
 sm={}
 for m in ms:sm[''.join(nm(x) for x in m[0])]=m
 ok=[x for x in legal if x in sm]
 if not ok:return legal[0]
 if len(ok)==1:return ok[0]
 global D
 D=0;best=ok[0];bd=1
 while bd<=14:
  try:
   cur=None;al=-99999
   for x in ok:
    m=sm[x];p,cs=ap(b,m,s)
    v=-sr(b,-s,bd-1,-99999,-al)
    un(b,m,p,cs)
    if v>al:al=v;cur=x
   best=cur;bd+=1
   ok.remove(cur);ok.insert(0,cur)
  except A:break
 return best
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  mv=choose(g["position"],g["legal_moves"])
  try:g=post("/move",{"game":g["game"],"move":mv})
  except Exception:
   g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
