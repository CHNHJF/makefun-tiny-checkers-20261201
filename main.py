import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL","")
F="abcdefgh"
PM=[0,1,1,0,2,3,3,2,4,6,6,4,6,9,9,6,10,14,14,10,16,22,22,16,26,34,34,26,0,0,0,0]
PK=[0,2,2,0,2,5,5,2,4,8,8,4,6,10,10,6,6,10,10,6,4,8,8,4,2,5,5,2,0,2,2,0]
ST=[[-1]*4 for _ in range(32)]
JP=[[-1]*4 for _ in range(32)]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 for d,(dr,df) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  r1,f1=r+dr,f+df
  if 0<=r1<8 and 0<=f1<8:
   ST[s][d]=r1*4+(f1>>1)
   r2,f2=r1+dr,f1+df
   if 0<=r2<8 and 0<=f2<8:JP[s][d]=r2*4+(f2>>1)
def sqn(n):return (int(n[1])-1)*4+((ord(n[0])-97)>>1)
def nm(s):return F[(s%4)*2+(s//4)%2]+str(s//4+1)
def dirs(p):return range(4) if p%2==0 else (range(2) if p==1 else range(2,4))
def jd(b,s,p,pa,cp,out,sd):
 a=False
 for d in dirs(p):
  l=JP[s][d]
  if l<0 or b[l]:continue
  m=ST[s][d];q=b[m]
  if not q or (q-1)//2==sd:continue
  a=True;b[m]=0;b[s]=0;b[l]=p
  if (p==1 and l>=28) or (p==3 and l<4):out.append((tuple(pa+[l]),tuple(cp+[m])))
  else:jd(b,l,p,pa+[l],cp+[m],out,sd)
  b[m]=q;b[s]=p;b[l]=0
 if not a and len(pa)>1:out.append((tuple(pa),tuple(cp)))
def gen(b,sd):
 b=list(b);c=[]
 for s,p in enumerate(b):
  if p and (p-1)//2==sd:jd(b,s,p,[s],[],c,sd)
 if c:return c
 q=[]
 for s,p in enumerate(b):
  if p and (p-1)//2==sd:
   for d in dirs(p):
    l=ST[s][d]
    if l>=0 and not b[l]:q.append(((s,l),()))
 return q
def ap(b,mv):
 b=list(b);pa,cp=mv;p=b[pa[0]];b[pa[0]]=0
 for c in cp:b[c]=0
 b[pa[-1]]=p+1 if (p==1 and pa[-1]>=28) or (p==3 and pa[-1]<4) else p
 return tuple(b)
def ev(b,sd):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i]
  elif p==2:s+=300+PK[i]
  elif p==3:s-=100+PM[31-i]
  elif p==4:s-=300+PK[31-i]
 return (s if sd==0 else -s)+3
TT={};KL={};N=[0];BUD=20000
class AB(Exception):pass
def qs(b,sd,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise AB
 v=ev(b,sd)
 if v>=be:return be
 if v>al:al=v
 if pl>12:return al
 for mv in gen(b,sd):
  if not mv[1]:continue
  v=-qs(ap(b,mv),1-sd,-be,-al,pl+1)
  if v>=be:return be
  if v>al:al=v
 return al
def ab(b,sd,d,al,be,pl):
 N[0]+=1
 if N[0]>BUD:raise AB
 if d==0:return qs(b,sd,al,be,pl)
 k=(b,sd);e=TT.get(k);tm=None
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1:al=max(al,e[2])
  else:be=min(be,e[2])
  if al>=be:return e[2]
  tm=e[3]
 ms=gen(b,sd)
 if not ms:return -99999+pl
 kl=KL.get(pl,())
 ms.sort(key=lambda m:(m!=tm and m not in kl,-sum(300 if b[c] in(2,4) else 100 for c in m[1])))
 bs=-10**9;fl=2;bm=ms[0];i=0
 for mv in ms:
  dd=d-1-(i>3 and not mv[1] and d>3)
  if i:
   v=-ab(ap(b,mv),1-sd,dd,-al-1,-al,pl+1)
   if al<v<be:v=-ab(ap(b,mv),1-sd,d-1,-be,-al,pl+1)
  else:v=-ab(ap(b,mv),1-sd,d-1,-be,-al,pl+1)
  i+=1
  if v>bs:bs=v;bm=mv
  if v>al:al=v;fl=0
  if al>=be:
   fl=1
   if not mv[1]:KL[pl]=(mv,)+kl[:1]
   break
 TT[k]=(d,fl,bs,bm)
 return bs
def search(b,sd):
 ms=gen(b,sd)
 if len(ms)==1:return ms[0]
 N[0]=0;best=ms[0]
 try:
  for d in range(1,40):
   al=-10**9;bb=ms[0]
   for mv in ms:
    v=-ab(ap(b,mv),1-sd,d-1,-10**9,-al,1)
    if v>al:al=v;bb=mv
   best=bb;ms.remove(bb);ms.insert(0,bb)
   if N[0]>BUD:break
 except AB:pass
 return best
def post(p,bo):
 q=urllib.request.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
def board(p):
 s=p.split()[0];b=[0]*32
 for i,c in enumerate(s):b[i]=".bBwW".index(c)
 return tuple(b)
def main():
 if not U:sys.exit("MAKEFUN_ENV_URL is not set")
 while True:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b=board(g["position"]);sd=0 if g["position"].split()[1]=="b" else 1
   mv=search(b,sd)
   g=post("/move",{"game":g["game"],"move":"".join(nm(s) for s in mv[0])})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
if __name__=="__main__":main()
