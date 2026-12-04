"""Y30 独立复核 062：t=1/2, eta=1/16, sigma=0 的单长右分量，左侧 a0(指数 al) 与三个长光滑段 x>=y>=u。
判据：(A) Maynard III 5.3 窗：某实际左子积 nu 满足 7/16<nu<9/16；
      (B) D28：两左段 + 右 1/2 + 7/16 > 3/2；
      (C) 029 另一尖点（062 第二支的公式，只在 y=u, x=9/16-y 上用）。
网格步长 1/S，打印未覆盖点。"""
from fractions import Fraction as F
from itertools import combinations
import sys
S=int(sys.argv[1]) if len(sys.argv)>1 else 128
lo,hi=F(7,16),F(9,16)
def covered(al,x,y,u):
    atoms=[al,x,y,u]
    for k in (1,2,3):
        for c in combinations(range(4),k):
            nu=sum(atoms[i] for i in c)
            if lo<nu<hi: return 'A'
    for a,b in combinations([x,y,u],2):
        if a+b+F(1,2)+F(7,16)>F(3,2): return 'B'
    if y==u and x==F(9,16)-y:
        z=y; D=F(1,2)-x
        if D<z and 2*D<F(1,2):
            spec=-F(1,2)+F(3,2)*z+max(D/2,F(7,64)*z)+max(F(1,4)-z,0)
            if spec<0: return 'C'
    return None
bad=[];n=0
for i in range(0,S//4+1):
    al=F(i,S)
    for j in range(1,S+1):
        x=F(j,S)
        for k in range(1,j+1):
            y=F(k,S); u=1-al-x-y
            if u<=0 or u>y: continue
            n+=1
            if not covered(al,x,y,u): bad.append((al,x,y,u))
print('points',n,'uncovered',len(bad))
for b in bad[:20]: print([str(t*32) for t in b])
