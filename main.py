import json,os,time,urllib.request as U
NB=[];SQ=[];MID={}
for i in range(32):
 r,c=divmod(i,4);o=r&1
 NB.append([i+3+o if r<7 and c>=1-o else -1,i+4+o if r<7 and c<4-o else -1,i-5+o if r and c>=1-o else -1,i-4+o if r and c<4-o else -1])
 SQ.append(chr(97+c*2+o)+str(r+1))
for a in range(32):
 for d in range(4):
  k=NB[a][d]
  if k>=0 and NB[k][d]>=0:MID[a,NB[k][d]]=k
ADV=[0,3,6,11,18,27,40]
def J(b,i,p,D,en,path,used,out):
 f=0
 for d in D:
  k=NB[i][d]
  if k<0 or b[k] not in en or k in used:continue
  l=NB[k][d]
  if l<0 or(b[l]!='.'and l not in path):continue
  f=1;q=path+[l]
  if(p=='b'and l>27)or(p=='w'and l<4)or not J(b,l,p,D,en,q,used|{k},out):out.append(tuple(q))
 return f
def G(b,s):
 me,en,fd=('bB','wW',(0,1))if s=='b'else('wW','bB',(2,3));Jm=[];T=[]
 for i in range(32):
  p=b[i]
  if p not in me:continue
  D=range(4)if p in'BW'else fd
  if not J(b,i,p,D,en,[i],set(),Jm):
   for d in D:
    k=NB[i][d]
    if k>=0 and b[k]=='.':T.append((i,k))
 return Jm or T
def A(b,s,pc,m):
 b=b[:];p=b[m[0]];b[m[0]]='.';cap=0
 for x,y in zip(m,m[1:]):
  k=MID.get((x,y))
  if k is not None:b[k]='.';cap=1
 e=m[-1]
 if p=='b'and e>27:p='B'
 elif p=='w'and e<4:p='W'
 b[e]=p
 return b,'w'if s=='b'else'b',0 if cap else pc+1
def E(b,s):
 v=0
 for i,p in enumerate(b):
  if p=='.':continue
  r,c=divmod(i,4);g=p in'bB';sg=1 if g else-1;rr=r if g else 7-r
  if p in'BW':v+=sg*(300+3*max(0,6-abs(2*r-7)-abs(2*c-3)))
  else:v+=sg*(100+ADV[rr]+(5 if c in(1,2)else 0)+(7 if rr==0 else 0))
 return v if s=='b'else-v
TT={};ND=0;BUD=8000;KIL={};HIS={}
def S(b,s,pc,d,a,w,ply,seen):
 global ND;ND+=1
 if pc>=80 or ply>50:return 0
 key=(''.join(b),s)
 if ply and key in seen:return 0
 ms=G(b,s)
 if not ms:return ply-10000
 if d<=0 and(ms[0][0],ms[0][1])not in MID:return E(b,s)
 if ND>BUD:return E(b,s)
 hit=TT.get(key);tm=None
 if hit:
  if hit[0]>=d:
   sc,fl,tm=hit[1],hit[2],hit[3]
   if fl==0 or(fl==1 and sc>=w)or(fl==2 and sc<=a):return sc
  else:tm=hit[3]
 def ok(m):
  v=HIS.get((m[0],m[-1]),0)/8+(60 if m==tm else 0)+(50 if KIL.get(ply)==m else 0)
  for x,y in zip(m,m[1:]):
   k=MID.get((x,y))
   if k is not None:v+=10+(3 if b[k]in'BW'else 1)
  return v
 ms.sort(key=ok,reverse=True)
 best=-99999;bm=ms[0];a0=a
 for m in ms:
  nb,ns,npc=A(b,s,pc,m)
  sc=-S(nb,ns,npc,d-1,-w,-a,ply+1,seen)
  if sc>best:best,bm=sc,m
  if sc>a:a=sc
  if a>=w:
   KIL[ply]=m;HIS[m[0],m[-1]]=HIS.get((m[0],m[-1]),0)+1;break
 if ND<=BUD:TT[key]=(d,best,1 if best>=w else 2 if best<=a0 else 0,bm)
 return best
def choose(pos,L,seen):
 global ND
 b,s,pc=pos.split();b=list(b);pc=int(pc)
 ms=G(b,s);st={''.join(SQ[i]for i in m):m for m in ms}
 cand=[st[x]for x in L if x in st]
 if not cand:
  bv=-99999;bx=L[0]
  for x in L:
   m=tuple(SQ.index(x[i:i+2])for i in range(0,len(x),2))
   nb,ns,npc=A(b,s,pc,m);sc=-S(nb,ns,npc,3,-99999,99999,1,seen)
   if sc>bv:bv,bx=sc,x
  return bx
 if len(cand)<2:return''.join(SQ[i]for i in cand[0])
 if len(TT)>300000:TT.clear()
 bm=cand[0]
 for d in range(1,30):
  ND=0;a=-99999;cur=bm
  for m in sorted(cand,key=lambda m:m!=bm):
   nb,ns,npc=A(b,s,pc,m)
   sc=-S(nb,ns,npc,d-1,-99999,-a,1,seen)
   if sc>a:a,cur=sc,m
   if ND>BUD:break
  if ND>BUD:break
  bm=cur
 return''.join(SQ[i]for i in bm)
if __name__=='__main__':
 EU=os.environ['MAKEFUN_ENV_URL'].rstrip('/')
 def post(p,o):
  q=U.Request(EU+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
  return json.loads(U.urlopen(q,timeout=30).read())
 seen=set();gid=None
 while 1:
  try:g=post('/game',{})
  except Exception:time.sleep(1);continue
  st=g.get('status')
  if st=='done':break
  if st!='your_move':time.sleep(.3);continue
  if g.get('game')!=gid:gid=g.get('game');seen=set()
  while g.get('status')=='your_move':
   pos=g['position'];L=g['legal_moves']
   bb,ss,_=pos.split();seen.add((bb,ss))
   try:m=choose(pos,L,seen)
   except Exception:m=L[0]
   g=post('/move',{'game':g['game'],'move':m})
