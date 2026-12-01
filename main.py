import json,os,sys,urllib.request
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
B=20000
N=0
TT={}
KL=[0]*64
class X(Exception):pass
def post(p,b):
 q=urllib.request.Request(E+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:
  try:
   with urllib.request.urlopen(q) as r:return json.load(r)
  except Exception as e2:sys.exit(f"{p} {e2}")
def ix(r,f):return r*4+(f-(r&1))//2
def nm(i):
 r=i>>2;return chr(97+(i&3)*2+(r&1))+str(r+1)
def ps(s):
 return bytes((0,1,2,3,4)[".bBwW".index(c)] for c in s.split()[0])
def jp(b,i,p,r,f,P,s):
 O=[]
 D=((s,1),(s,-1)) if p&1 else ((1,1),(1,-1),(-1,1),(-1,-1))
 for dr,df in D:
  r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8:
   j=ix(r2,f2);q=b[j]
   if q and (q<3)!=(p<3):
    r3=r+2*dr;f3=f+2*df
    if 0<=r3<8 and 0<=f3<8:
     k=ix(r3,f3)
     if not b[k]:
      n=bytearray(b);n[i]=0;n[j]=0;n[k]=p
      if (p==1 and r3==7) or (p==3 and r3==0):O.append(P+(k,))
      else:
       R=jp(bytes(n),k,p,r3,f3,P+(k,),s)
       O+=R if R else [P+(k,)]
 return O
def gn(b,s):
 C=[];S=[]
 for i,p in enumerate(b):
  if p and (p<3)==(s>0):
   r=i>>2;f=(i&3)*2+(r&1)
   J=jp(b,i,p,r,f,(i,),s)
   if J:C+=J;continue
   D=((s,1),(s,-1)) if p&1 else ((1,1),(1,-1),(-1,1),(-1,-1))
   for dr,df in D:
    r2=r+dr;f2=f+df
    if 0<=r2<8 and 0<=f2<8:
     j=ix(r2,f2)
     if not b[j]:S.append((i,j))
 return C,S
def ap(b,P):
 n=bytearray(b);p=n[P[0]];n[P[0]]=0
 for a,c in zip(P,P[1:]):
  ra=a>>2;rc=c>>2
  if abs(rc-ra)==2:
   fa=(a&3)*2+(ra&1);fc=(c&3)*2+(rc&1)
   n[ix((ra+rc)//2,(fa+fc)//2)]=0
 r=P[-1]>>2
 n[P[-1]]=2 if p==1 and r==7 else 4 if p==3 and r==0 else p
 return bytes(n)
def ev(b,s):
 t=0
 for i,p in enumerate(b):
  if p:
   r=i>>2;f=(i&3)*2+(r&1)
   if p&1:v=100+9*(r if p<3 else 7-r)+(5 if 2<=f<=5 else 0)
   else:v=200+14-abs(2*f-7)-abs(2*r-7)
   t+=v if p<3 else -v
 return t*s
def cv(b,P):
 a=P[0];c=P[1]
 if abs((c>>2)-(a>>2))!=2:return 0
 ra=a>>2;fa=(a&3)*2+(ra&1);rc=c>>2;fc=(c&3)*2+(rc&1)
 q=b[ix((ra+rc)//2,(fa+fc)//2)]
 return 100 if q&1 else 200
def ab(b,s,d,a,be,pl):
 global N
 N+=1
 if N>B:raise X
 if d<=0:return qs(b,s,a,be,pl)
 K=(b,s,d);e=TT.get(K)
 if e:
  v,f,m=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 C,S=gn(b,s);M=C or S
 if not M:return pl-100000
 bm=e[2] if e else None
 M.sort(key=lambda P:(P==bm,cv(b,P)+(40 if P==KL[pl] else 0)),reverse=True)
 a0=a;bs=-10**9;bv=None
 for P in M:
  v=-ab(ap(b,P),-s,d-1,-be,-a,pl+1)
  if v>bs:bs=v;bv=P
  if bs>a:a=bs
  if a>=be:
   if not cv(b,P):KL[pl]=P
   break
 if abs(bs)<90000:TT[K]=(bs,0 if bs>a0 and bs<be else 1 if bs>=be else 2,bv)
 return bs
def qs(b,s,a,be,pl):
 global N
 N+=1
 if N>B:raise X
 st=ev(b,s)
 if st>=be:return be
 if st>a:a=st
 C,S=gn(b,s)
 if not C:return pl-100000 if not S else a
 for P in sorted(C,key=lambda P:cv(b,P),reverse=True):
  v=-qs(ap(b,P),-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:return be
 return a
def ch(b,s,legal):
 global N
 if len(legal)==1:return legal[0]
 M=[tuple(ix(int(m[i+1])-1,ord(m[i])-97) for i in range(0,len(m),2)) for m in legal]
 best=M[0];d=2;N=0
 while d<=32:
  try:
   bm=None;bs=-10**9
   for P in M:
    v=-ab(ap(b,P),-s,d-1,-10**9,10**9,1)
    if v>bs:bs=v;bm=P
   best=bm
  except X:break
  d+=1
 return "".join(nm(i) for i in best)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["colour"]=="black" else -1
  g=post("/move",{"game":g["game"],"move":ch(ps(g["position"]),s,g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
