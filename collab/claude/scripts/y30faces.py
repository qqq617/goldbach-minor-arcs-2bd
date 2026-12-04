"""Y30：独立复核 066（平方根端面上的三长左段）与 069 的两行分槽。
066 判据（按 066 所写形状实现）：
  (W) Maynard III 5.3：若 (2) 成立，任一左子积 nu ∈ (1/2-H+2j, 1/2+H)（子积与补积都是子集，故自动含反射）；
  (D) D28：两左光滑段之和 s > 1/2+B；
  (C) 029 另一尖点：x 最长作 Poisson，D=l-x，z=y，0<D<y，2D<l，谱 -1/4+y/2+max(D/2,7y/64)+j<0。
用法：python3 y30faces.py S   （网格步长 1/S）"""
from fractions import Fraction as F
from itertools import combinations
import sys
S=int(sys.argv[1]) if len(sys.argv)>1 else 192
def cover(al,x,y,u,j,h,v):
    B=h+j; H=h-v; ell=F(1,2)+j
    atoms=[al,x,y,u]
    if H>2*j and 2*H>B and 5*h+12*j-5*v<F(1,2):
        for k in (1,2,3):
            for c in combinations(range(4),k):
                nu=sum(atoms[i] for i in c)
                if F(1,2)-H+2*j<nu<F(1,2)+H: return 'W'
    for a,b in combinations([x,y,u],2):
        if a+b>F(1,2)+B: return 'D'
    D=ell-x
    if 0<D<y and 2*D<ell:
        if -F(1,4)+y/2+max(D/2,F(7,64)*y)+j<0: return 'C'
    return None
def scan(j,h,v):
    bad=[]
    for i in range(0,S//4+1):
        al=F(i,S)
        for a in range(1,S):
            x=F(a,S)
            for b in range(1,a+1):
                y=F(b,S); u=1-al-x-y
                if u<=0 or u>y: continue
                if not cover(al,x,y,u,j,h,v): bad.append((al,x,y,u))
    return bad
cases=[(0,F(1,32),0),(0,F(3,64),0),(0,F(1,16),0),(0,F(5,64),0),
       (F(1,128),F(1,16),0),(F(1,64),F(1,16),0),(F(1,64),F(1,16),F(1,64))]
for j,h,v in cases:
    bad=scan(j,h,v)
    curve=(F(1,4)-3*h/2, F(1,4)+h/2)
    pairs=set()
    for (al,x,y,u) in bad:
        for p in (x+y,x+u,y+u): pairs.add(p)
    rng=(float(min(pairs)),float(max(pairs))) if pairs else None
    print('j=%s h=%s v=%s uncovered=%d  pair-sum range %s  066(1) curve al=%s x=%s'%(j,h,v,len(bad),rng,curve[0],curve[1]),
          '  sample',[tuple(str(t) for t in b) for b in bad[:2]])
