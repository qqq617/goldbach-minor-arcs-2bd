"""Joint-character-vector energy and exact native closed-frame corners."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

def chars(p,g):
    logs={pow(g,j,p):j for j in range(p-1)}
    assert len(logs)==p-1
    return [tuple(0 if x==0 else exp(2j*pi*k*logs[x]/(p-1)) for x in range(p))
            for k in range(1,p-1)]
U,V=7,11; m=U*V; phi=(U-1)*(V-1)
left,right=chars(U,3),chars(V,2)
G=((0,0),(0,4),(1,0),(2,7),(4,3),(3,1))
for a in (1,2,8,15,19,29,37,71):
    if gcd(a,m)!=1:
        continue
    vec={x:sum(left[i][a%U]*right[j][a%V]*left[i][x%U].conjugate()*right[j][x%V].conjugate()
            for i,j in G)/phi for x in range(m) if gcd(x,m)==1}
    assert abs(sum(abs(x)**2 for x in vec.values())-F(len(G),phi))<1e-10
    for z in range(m):
        if gcd(z,m)==1:
            continue
        val=sum(w*exp(2j*pi*((x*z)%m)/m) for x,w in vec.items())
        assert abs(val)<1e-9

co=((".259950",".260050"),(".199815",".200060"),("0",".002620"),
    (".499950",".500000"),(".499950",".500000"),(".062450",".062500"),
    (".062450",".062500"))
corners=tuple(product(*(tuple(map(F,p)) for p in co)))
ans={}
for n,d,a,pi,po,ei,eo in corners:
    P=d+a; J=eo-a; R=po-d; I=ei-a+pi-d; S=J+R
    H=P+I+S+n-1; FF=n-P; K=H+I; B=2*n+2*I+S
    for v,lam in ((0,0),(0,1),(1,0)):
        b=J*(1-v-lam); C=n+R+b; L=2*n+R+b
        M=max(0,FF+n-J) if b else n
        E=2*H-lam*J
        base=(F(".261")-n-R)/2+lam*J+(L+M+E)/2+I-B
        for j,z in enumerate((base+C,base+I+(K-lam*J)/2)):
            ans[v,lam,j]=max(ans.get((v,lam,j),-100),z)
for mask,vals in (((0,0),("-.0168325","-.0029225")),
                  ((0,1),("-.07689","-.03304")),
                  ((1,0),("-.10683","-.03304"))):
    assert tuple(ans[(*mask,j)] for j in range(2))==tuple(map(F,vals))
print(len(corners),"exact corners and complete joint Gauss-vector checks")
