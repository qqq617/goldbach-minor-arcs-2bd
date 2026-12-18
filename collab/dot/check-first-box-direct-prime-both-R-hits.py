from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def subsets(tags):
    return [tuple(p for j,p in enumerate(tags) if mask & (1 << j))
            for mask in range(1 << len(tags))]


def check_output():
    direct_phases = partition_phases = nonzero_hits = 0
    for c,px,D1,s,t,a,b,Ag in ((29,5,7,11,13,2,3,17),
                              (43,7,11,17,19,3,2,23)):
        R, B = px*D1, s*t
        assert gcd(c,R*B*Ag*a*b)==gcd(Ag,R*B)==1
        ms = {0,1,2,4,R}
        ms.update(pow(c,-1,R)*Ag % R + ell*R for ell in (-1,0,1))
        for m,js,jt in product(sorted(ms), range(-2,3), range(-2,3)):
            x = c*m-Ag
            U_s = a*x+c*R*js
            U_t = b*x-c*R*jt
            assert x and U_s and U_t
            Hs = int(U_s%s==0)-F(1,s)
            Ht = int(U_t%t==0)-F(1,t)
            expected = int(x%R==0)*Hs*Ht
            direct = 0
            if x%R == 0:
                n = x//R
                assert gcd(n,c)==1 and m!=0
                nonzero_hits+=1
                for tags in subsets((s,t)):
                    I = prod(tags)
                    L = c*B//I
                    assert R*L*I == c*B*R
                    Xi = (L//c)*Ag*I*pow(R*B,-1,c)
                    if I%s:
                        Xi += (L//s)*I*js*pow(a*t,-1,s)
                    if I%t:
                        Xi -= (L//t)*I*jt*pow(b*s,-1,t)
                    if (n+Xi)%L==0:
                        direct+=F((-1)**len(tags),I)
                    direct_phases+=1
            assert expected==direct

            pooled = F(0)
            for ds in subsets((px,D1)):
                delta=prod(ds)
                real_delta_terms=tuple(p for p in (px,D1,s,t) if p not in ds)
                R0=R//delta
                Q=R0*B
                part=F(0)
                for tags in subsets(real_delta_terms):
                    I=prod(tags)
                    IB,IR=gcd(I,B),gcd(I,R0)
                    kap=R0//IR
                    L=c*(B//IB)
                    assert kap*L*I*delta==c*B*R
                    if x%kap:
                        continue
                    n=x//kap
                    assert F(n,L*I*delta)==F(x,c*B*R)
                    Xi=(L//c)*Ag*I*pow(Q,-1,c)
                    if I%s:
                        Xi+=(L//s)*I*delta*js*pow(a*t,-1,s)
                    if I%t:
                        Xi-=(L//t)*I*delta*jt*pow(b*s,-1,t)
                    if (n+Xi)%L==0:
                        part+=F((-1)**len(tags),I*delta)
                    partition_phases+=1
                local = prod(int(x%r==0)-F(1,r)
                             for r in (px,D1) if delta%r)
                assert part==local*Hs*Ht/delta
                pooled+=part
            assert pooled==direct
    return direct_phases, partition_phases, nonzero_hits


def check_corners():
    frame=tuple(tuple(map(F,z)) for z in (
        (".14995",".15005"),(".25995",".26005"),
        (".199815",".20006"),(".5624",".5625")))
    alpha=F(".018")
    out=[]
    for x,y,d,z in product(*frame):
        c=x+y+d
        f,h=c-z,c+z-1
        assert alpha+h-y < -F(".069")
        assert f-alpha < min(x,y,d)
        assert y-h-alpha > 0
        out.append((2*f-2*alpha+2*h-2*y,2*f-alpha+h-y,
                    2*f-3*alpha+h-y,2*f,2*f-y))
    maxima=tuple(map(max,zip(*out)))
    assert maxima==tuple(map(F, ("-.115460","-.009970","-.045970",
                                ".095520","-.164530")))
    return len(out),maxima


if __name__=="__main__":
    q,m=check_corners()
    print(f"{q} exact corners:", ", ".join(f"{float(v):.6f}" for v in m))
    print("direct phase checks, cross-gcd phase checks, true both-hit outputs:",
          *check_output())
