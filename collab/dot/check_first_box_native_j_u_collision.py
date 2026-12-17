"""Exact CRT grouping and closed-frame powers for J's same-u-ratio block."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def cp(r,k):
    return r-1 if k%r==0 else -1


def grouping():
    cells=principal=0
    for u,r,ps,qs in ((5,7,(2,3),(11,13,17)),(7,11,(2,3,5),(13,17,19)),
                       (11,17,(2,3,5,7),(13,19,23))):
        for p,Q,k,z in product(ps,qs,range(-15,16),range(1,r)):
            gam=k*pow(Q,-1,u)%u
            lam=gam*pow(p,-1,u)%u
            assert gam==lam*p%u
            m1=k*pow(p*Q*u,-1,r)*z%r
            m2=k*pow(Q*u,-1,r)*(z*pow(p,-1,r))%r
            assert m1==m2
            kk=(k-gam*Q)//u
            assert (k-gam*Q)%u==0
            assert (k*pow(Q*u,-1,r)-gam*pow(u,-1,r))%r==kk*pow(Q,-1,r)%r
            if not gam:
                assert k%u==0 and kk==k//u
            else:
                # The exact finite prime-cycle vector of sum_{z!=0} zeta_r^{k z/(uQ)}.
                poly=[0]*r
                for x in range(1,r):
                    poly[k*x*pow(u*Q,-1,r)%r]+=1
                assert tuple(a-poly[-1] for a in poly[:-1])==(cp(r,k),)+(0,)*(r-2)
                principal+=1
            cells+=1
    return cells,principal


def overlap():
    cells=0
    for u,ps,Q,k in ((5,(1,2,3,4),11,2),(5,(1,2,3,4),11,5),
                     (7,(1,2,3,4,5,6),13,2),(7,(1,2,3,4,5,6),13,7)):
        for p,p1 in product(ps,repeat=2):
            a=k*pow(p*Q,-1,u)%u
            b=k*pow(p1*Q,-1,u)%u
            assert (a==b)==(p==p1 or k%u==0)
            cells+=1
    return cells


def corners():
    pars=((F(".25995"),F(".26005")),(F(".29989"),F(".300185")),
          (F(".199815"),F(".20006")),(F(".06245"),F(".0625")),
          (F(0),F(".00262")),(F(".5624"),F(".5625")))
    vals=[]
    for y,vb,d,e,a,q in product(*pars):
        S=vb+e
        R=e-a
        V=S-R
        h=y+S+q-1
        f=y-d
        C=y+vb
        J=C-d
        x_np0=-d
        x_np1=e+S+h-y-d-3*R
        x_pr=2*e+2*h-y-d-R
        assert J+y+R+2*V+2*h-3*C==x_pr
        x_z0=R-y
        x_z1=e+S+h-2*y-2*R
        assert x_np1+(R-f)==x_z1
        vals.append((x_np0,x_np1,x_pr,x_z0,x_z1))
    best=tuple(max(x[j] for x in vals) for j in range(5))
    assert max(best)<F("-.024")
    print("normalized nonprincipal constants/shape, joint principal, zero constants/shape",
          *(float(z) for z in best))


if __name__=="__main__":
    print("exact multiplicative routing / principal cycles", *grouping())
    print("same-template overlap cells",overlap())
    corners()
