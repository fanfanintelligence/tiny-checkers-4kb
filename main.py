import json,os,sys,urllib.request as U,urllib.error as UE
F="abcdefgh"
INF=99999
C=[0]
class X(Exception):pass
def gen(c,s):
 J=[];S=[]
 for i,p in enumerate(c):
  if not p or(p>0)==s:continue
  for k in(range(4)if abs(p)==2 else[0,1]if s else[2,3]):
   st,jd=TB[i*4+k]
   if st>=0 and not c[st]:
    d=c[:];d[i]=0;d[st]=2*p if(p==-1 and st>55)or(p==1 and st<8)else p
    S.append(([i,st],d,0))
   if jd>=0 and not c[jd]:
    m=(i+jd)//2;q=c[m]
    if q and(q>0)!=(p>0):
     d=c[:];d[i]=0;d[m]=0;q=abs(q)//2+1
     if(p==-1 and jd>55)or(p==1 and jd<8):d[jd]=2*p;J.append(([i,jd],d,q))
     else:d[jd]=p;J+=jm(d,jd,p,[i,jd],q)
 return J or S
def jm(c,cur,p,pa,g):
 o=[]
 for k in range(4)if abs(p)==2 else[0,1]if p<0 else[2,3]:
  jd=TB[cur*4+k][1]
  if jd>=0 and not c[jd]:
   m=(cur+jd)//2;q=c[m]
   if q and(q>0)!=(p>0):
    d=c[:];d[cur]=0;d[m]=0;g2=g+abs(q)//2+1
    if(p==-1 and jd>55)or(p==1 and jd<8):d[jd]=2*p;o.append((pa+[jd],d,g2))
    else:d[jd]=p;o+=jm(d,jd,p,pa+[jd],g2)
 return o or[(pa,c,g)]
def ev(c,s):
 t=0
 for i,p in enumerate(c):
  if p:
   a=abs(p);v=(130+KP[i])if a==2 else 100+PM[i if p<0 else i^56]
   t+=v if p<0 else-v
 return t if s else-t
def ab(c,s,t,al,be,d):
 C[0]-=1
 if C[0]<0:raise X
 if t>=40:return 0
 mv=gen(c,s)
 if not mv:return-8000-d
 if not d:return ev(c,s)*(41-t)//10
 v=-INF
 for pa,cc,g in sorted(mv,key=lambda m:(-m[2],((m[0][-1]>>3)-(m[0][0]>>3))*(1 if m[1][m[0][-1]]>0 else-1))):
  r=-ab(cc,not s,0 if g else t+1,-be,-al,d-1)
  if r>v:v=r
  if v>al:al=v
  if al>=be:break
 return v
def pick(c,s,t,bud):
 mv=gen(c,s)
 if len(mv)<2:return mv[0][0]if mv else[]
 C[0]=bud;bm=mv[0][0];d=1
 try:
  while d<=10:
   al=-INF
   for pa,cc,g in sorted(mv,key=lambda m:(-m[2],((m[0][-1]>>3)-(m[0][0]>>3))*(1 if m[1][m[0][-1]]>0 else-1))):
    r=-ab(cc,not s,0 if g else t+1,-INF,-al,d-1)
    if r>al:al=r;bm=pa
   d+=1
 except X:pass
 return bm
TB=[]
for i in range(64):
 r,f=divmod(i,8)
 for a,b in((1,1),(1,-1),(-1,-1),(-1,1)):
  u=[-1,-1]
  if 0<=r+a<8 and 0<=f+b<8:
   u[0]=(r+a)*8+f+b
   if 0<=r+2*a<8 and 0<=f+2*b<8:u[1]=(r+2*a)*8+f+2*b
  TB.append(u)
PM=[min(i%8,7-i%8)+(i//8)*2+(3 if i<8 else 0)for i in range(64)]
KP=[min(i%8,7-i%8)+min(i//8,7-i//8)for i in range(64)]
ENV=os.environ.get("MAKEFUN_ENV_URL")
if ENV:
 def P(p,b):
  r=U.Request(ENV+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
  try:return json.load(U.urlopen(r))
  except UE.HTTPError as e:sys.exit(f"{p} {e.code} {e.read()[:200]}")
 POOL=80000000;G=0
 while True:
  g=P("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   if g["game"]!=G:G=g["game"];GP=1500000
   c=[0]*64;ps=g["position"].split()
   for i,ch in enumerate(ps[0]):
    r=i//4
    v=".bBwW".find(ch)
    if v>=0:c[r*8+(i%4)*2+r%2]=[0,-1,-2,1,2][v]
   s=ps[1]=="b"
   bud=max(25000,min(900000,GP,POOL//(1+(g["games"]-g["game"])*10)))
   m=pick(c,s,g["no_capture_plies"],bud)
   print("DBG",g["game"],g["position"],s,bud-C[0],"".join(F[x%8]+str(x//8+1)for x in m),file=sys.stderr)
   u=max(0,bud-C[0]);POOL-=u;GP-=u
   g=P("/move",{"game":g["game"],"move":"".join(F[x%8]+str(x//8+1)for x in m)})
  print(f"game {g['game']}: {g['outcome']} by {g['reason']} pool {POOL} left {g.get('clock_left_ms')}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
