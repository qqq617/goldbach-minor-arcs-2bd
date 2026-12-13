"""Intervals, binary refinements, and cutoff signs for the two boxes of 446."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from collections import Counter
from check_445 import C,complete


I=((5810,6030),(6810,7930),(8720,9030),(13480,14180),(14970,15270),(19720,20030),(29965,30280))
II=((4510,5430),(6710,7730),(11360,11680),(12960,13980),(20420,21030),(28965,29580))
plans=[
  [('13',1,1,'V',300,4600),('12',1,1,'V',4600,5650),
   ('03',0,0,'V',5650,5810),('02',0,0,'V',6030,6810),
   ('0',0,1,'D',7930,8720),('01',1,0,'V',9030,13480),
   ('0',0,0,'D',14180,14970),('1',1,1,'D',15270,19720),
   ('3',-1,1,'D',20030,25000)],
  [('13',1,1,'V',600,4100),('12',1,1,'V',4100,4510),
   ('03',0,0,'V',5430,6300),('02',0,0,'V',6300,6710),
   ('01',1,0,'V',7730,11360),('03',0,1,'V',11680,12500),
   ('02',0,1,'V',12500,12960),('01',1,1,'V',13980,17400),
   ('1',1,1,'D',17400,20420),('3',-1,1,'D',21030,25000)]]
def marker_check(s,f,q):
    h=2*q+f-100000
    return min(4*f-60,4*(99980-3*f-2*q+s),299920-4*q-5*f-2*s,
               134*(99980-q-f)-201*s-max(0,10*s-27*h,20*s-67*h))
def check_box(ix,mid):
    count=Counter()
    for shifts in product((-5,5),repeat=4):
      for p,e in product((49995,50000),(6245,6250)):
        x=[t+u for t,u in zip(mid,shifts)]
        q=p+e
        for col,i,ee,which,a,b in plans[ix]:
            n=sum(x[int(k)] for k in col)
            for j in (a,b):
                if i>=0:
                    l=(j if which=='D' else p-j)+ee*e
                    z=marker_check(x[i],n-l,q)
                    assert z>=0,(ix,x,p,e,col,j,z)
                else:
                    assert n+e+j-q>=15 and 2*(n+e)+j<=99980 and n+e+q<=99500
                count['j']+=1
        for d in ((290 if ix==0 else 590),3400):
            assert marker_check(x[1],x[1]+x[3]-q+d,q)>=0
            count['e']+=1
        assert complete([Q(s,100000) for s in x[:3]],Q(p,100000),Q(e,100000))+C>=Q([15630,15530][ix],100000)
        count['full']+=1
    print(ix,count)


def shapes(bands):
    edges=[]
    for i,j in combinations_with_replacement(range(len(bands)),2):
        x,X=bands[i]
        y,Y=bands[j]
        edges.extend((i,j,k) for k,(z,Z) in enumerate(bands) if x+y<=Z and X+Y>=z)
    print("merge edges",edges)
    pairs={(i,j) for i,j in combinations_with_replacement(range(len(bands)),2)
           if bands[i][0]+bands[j][0]<=50000 and bands[i][1]+bands[j][1]>=49995}
    out=set(pairs)
    cur=pairs
    while cur:
        new=set()
        for v in cur:
            for h,r in enumerate(v):
                rest=v[:h]+v[h+1:]
                for i,j,k in edges:
                    if k!=r or j>rest[0]:
                        continue
                    w=(i,j)+rest
                    if bands is I and i in [0,1] and 4 in rest:
                        assert 20030<bands[i][0]+bands[4][0]<=bands[i][1]+bands[4][1]<49995/2
                        continue
                    if bands is II and i==0 and 5 in rest:
                        assert (13980<49995-bands[i][1]-bands[5][1] and
                               50000-bands[i][0]-bands[5][0]<20420)
                        continue
                    new.add(w)
        out.update(new)
        cur=new
    return sorted(out)


def signs(v,bands,cut):
    out=0
    for bits in product((0,1),repeat=len(v)):
        lo=sum(bands[k][0]*b for k,b in zip(v,bits))
        hi=sum(bands[k][1]*b for k,b in zip(v,bits))
        assert hi<cut or lo>cut
        if hi<cut:
            out-=(-1)**sum(bits)
    return out


def finite():
    check_box(0,[15000,26000,29000,30000])
    check_box(1,[15600,26700,28700,29000])
    for bands,cut,want in (
       (I,15600,{(5,6):-1,(0,3,6):1,(4,4,5):1}),
       (II,15500,{(4,5):-1,(1,3,5):1,(1,1,1,5):-1})):
        out={v:signs(v,bands,cut) for v in shapes(bands)}
        print('signs',out)
        assert out==want


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(446,'SieveIntervalShapes')
