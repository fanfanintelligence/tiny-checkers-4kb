import random, importlib.util, sys
spec=importlib.util.spec_from_file_location("m","repo/main.py");m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

# independent reference move generator (deliberately different style)
def ref_gen(bd,side):
    # bd: dict sq->p ; returns list of sorted square-int paths
    def dirs(p):
        if abs(p)==2: return [(1,1),(1,-1),(-1,1),(-1,-1)]
        return [(-1,1),(-1,-1)] if p>0 else [(1,1),(1,-1)]
    jumps=[];steps=[]
    for sq,p in bd.items():
        if (p>0)==(side): continue
        r,f=sq//8,sq%8
        for dr,df in dirs(p):
            r1,f1=r+dr,f+df; r2,f2=r+2*dr,f+2*df
            if 0<=r1<8 and 0<=f1<8:
                s1=r1*8+f1
                if s1 not in bd:
                    nb2=dict(bd);del nb2[sq]
                    np2=2*p if (p>0 and r1==0)or(p<0 and r1==7) else p
                    nb2[s1]=np2
                    steps.append(([sq,s1],nb2))
                if 0<=r2<8 and 0<=f2<8:
                    s2=r2*8+f2
                    if s2 not in bd and s1 in bd and (bd[s1]>0)!=(p>0):
                        nb=dict(bd); del nb[s1]
                        np_=2*p if (p==1 and (r2==0 if p>0 else r2==7)) else p
                        nb[s2]=np_
                        if np_==p:
                            # continue jumping same piece
                            def cont(cur,pw,board,path):
                                res=[]
                                for dr,df in dirs(pw):
                                    r,c=cur//8,cur%8
                                    r1,c1=r+dr,c+df;r2,c2=r+2*dr,c+2*df
                                    if 0<=r1<8 and 0<=c1<8 and 0<=r2<8 and 0<=c2<8:
                                        s1=r1*8+c1;s2=r2*8+c2
                                        if s2 not in board and s1 in board and (board[s1]>0)!=(pw>0):
                                            b2=dict(board);del b2[s1]
                                            np2=2*pw if (pw==1 and (r2==0 if pw>0 else r2==7)) else pw
                                            b2[s2]=np2
                                            if np2==pw:
                                                res+=cont(s2,pw,b2,path+[s2])
                                            else:
                                                res.append((path+[s2],b2))
                                return res or [(path,board)]
                            jumps+=cont(s2,np_,nb,[sq,s2])
                        else:
                            jumps.append(([sq,s2],nb))
    return jumps if jumps else steps

def board_from_pos(pos):
    ps=pos.split();bd={}
    for i,ch in enumerate(ps[0]):
        if ch!='.':
            r=i//4;f=(i%4)*2+r%2
            bd[r*8+f]=[0,-1,-2,1,2][".bBwW".find(ch)]
    return bd, ps[1]=='b'

def rand_game(seed, maxplies=200):
    rnd=random.Random(seed)
    bd,side=board_from_pos("bbbbbbbbbbbb........wwwwwwwwwwww b 0")
    t=0
    for pl in range(maxplies):
        gl=m.gen([bd.get(i,0) for i in range(64)],side)
        a=sorted(tuple(p) for p,_,_ in gl)
        b=sorted(tuple(pp) for pp,c in ref_gen(bd,side))
        if a!=b:
            return ("MISMATCH",seed,pl,bd,side,a,b)
        if not a: return ("WIN",seed,side)
        path,child,_=rnd.choice(m.gen([bd.get(i,0) for i in range(64)],side))
        bd={i:p for i,p in enumerate(child) if p}
        t+=1
        side=not side
    return ("CAP",seed,t)

bad=0
for s in range(300):
    r=rand_game(s)
    if r[0]=="MISMATCH":
        bad+=1; print(r); 
        if bad>3: break
print("done, mismatches:",bad)
