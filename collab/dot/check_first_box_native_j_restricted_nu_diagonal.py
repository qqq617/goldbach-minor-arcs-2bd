"""Exact cyclotomic and rational checks for the restricted-nu J diagonal."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd


def divpoly(a,b):
    a=list(a)
    out=[0]*(len(a)-len(b)+1)
    for j in range(len(out)-1,-1,-1):
        q=a[j+len(b)-1]
        out[j]=q
        for i,v in enumerate(b):
            a[i+j]-=q*v
    assert not any(a)
    return tuple(out)


@lru_cache(None)
def cyclo(n):
    p=(-1,)+(0,)*(n-1)+(1,)
    for d in range(1,n):
        if n%d==0:
            p=divpoly(p,cyclo(d))
    return p


def red(a,n):
    a=list(a)
    phi=cyclo(n)
    deg=len(phi)-1
    for j in range(len(a)-1,deg-1,-1):
        q=a[j]
        for i,v in enumerate(phi):
            a[i+j-deg]-=q*v
    return tuple(a[:deg])


def units(c):
    return [i for i in range(c) if gcd(i,c)==1]


def corr():
    cells=0
    for c in (15,21,35,55,77):
        U=units(c)
        inv={i:pow(i,-1,c) for i in U}
        for m,n,t in product((0,1,2,3,5),repeat=3):
            lhs=[0]*c
            rhs=[0]*c
            for x,y in product(U,repeat=2):
                base=(m*inv[x]-n*inv[y])%c
                inc=(y-x-t)%c
                for j in range(c):
                    lhs[(base+j*inc)%c]+=1
                if inc==0:
                    rhs[base]+=c
            assert red(lhs,c)==red(rhs,c)
            cells+=1
    return cells


def primitive_p_parseval():
    cells=0
    for u,r,ps in ((5,7,(2,3)),(7,11,(2,3,5)),(11,13,(2,3,5,7))):
        c=u*r
        U=units(c)
        for k in (1,2,u,r):
            for weights in product((-1,0,1,2),repeat=len(ps)):
                lp=[0]*c
                for i,j in product(range(len(ps)),repeat=2):
                    dv=(k*(pow(ps[i],-1,c)-pow(ps[j],-1,c)))%c
                    for x in U:
                        lp[(dv*pow(x,-1,c))%c]+=weights[i]*weights[j]
                actual=red(lp,c)
                same=sum(w*w for w in weights)
                diff=sum(weights)**2-same
                loc=(u-1 if k%u==0 else -1)*(r-1 if k%r==0 else -1)
                expected=(u-1)*(r-1)*same+loc*diff
                assert actual==(expected,)+(0,)*(len(actual)-1)
                if k%u==0 or k%r==0:
                    assert expected<=c*same
                cells+=1
    return cells


def corners():
    params=((F(".25995"),F(".26005")),(F(".29989"),F(".300185")),
            (F(".199815"),F(".20006")),(F(".06245"),F(".0625")),
            (F(0),F(".00262")),(F(".5624"),F(".5625")))
    worst=[]
    for y,vb,d,e,a,q in product(*params):
        rho=e-a
        sigma=vb+e
        h=y+sigma+q-1
        f=y-d
        c0=y+vb
        jd=f+vb
        v=sigma-rho
        first=h+(rho-sigma-e)/2
        shape=F(3,2)*h-y-rho
        w_unit=h+(c0+f-rho)/2-y-v
        assert w_unit==first-d/2
        assert v+h-e<c0
        assert d<min(y,vb)
        r_gap=rho+c0/2-jd
        w_nonunit=first-y/2
        w_t0=max(first,shape)+(rho-d)/2
        worst.append((r_gap,w_unit,w_nonunit,w_t0))
    vals=tuple(max(x[i] for x in worst) for i in range(4))
    assert vals[0]==F("-.01736")
    assert vals[1]<F("-.0958")
    assert vals[2]<F("-.1258")
    assert vals[3]<F("-.0645")
    print("R sqrt(c)/J, unit diag, nonunit diag, zero shift",*(float(x) for x in vals))


if __name__=="__main__":
    print("exact composite additive correlations",corr())
    print("distinct p / k-nonunit Parseval",primitive_p_parseval())
    corners()
