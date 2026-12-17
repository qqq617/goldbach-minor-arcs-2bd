#!/usr/bin/env python3
"""Exact finite checks for the shifted Kl2 pair operator. No third-party packages."""
from collections import Counter
from itertools import product
from fractions import Fraction as F

def eq(a,b,p):
    diff=[a[i]-b[i] for i in range(p)]
    return len(set(diff))==1  # Phi_p(X)=1+...+X^(p-1).

def inv(a,p):
    return pow(a%p,-1,p)

def leg(x,p):
    a=pow(x%p,(p-1)//2,p)
    return -1 if a==p-1 else a

def tests():
    m_count=gram_count=conv_count=0
    for p in (3,5,7,11,13):
        U=range(1,p)
        for delta in U:
            transformed={}
            for xi,x in product(range(p),repeat=2):
                literal=Counter((z-w-delta*x*inv(w,p))%p for z,w in product(U,repeat=2)
                           if (x*inv(z,p)-x*inv(w,p)+xi)%p==0)
                if xi and x:
                    rhs=Counter((x*xi*inv(v*(v-xi),p)-delta*v)%p for v in U if v!=xi)
                elif xi:
                    rhs=Counter()
                elif x:
                    rhs=Counter({0:-1})
                else:
                    rhs=Counter({0:1})
                assert eq(literal,rhs,p)
                m_count+=1
            for xi,omega in product(U,range(p)):
                transformed[xi,omega]=[
                    v for v in U if v!=xi and (omega*v*(v-xi)-xi)%p==0]
                assert len(transformed[xi,omega])<=2
            for xi,xi2 in product(U,repeat=2):
                actual=Counter((delta*(w-v))%p for omega in range(p)
                               for v in transformed[xi,omega]
                               for w in transformed[xi2,omega])
                rankone=Counter((delta*(w-v))%p for v,w in product((0,xi),(0,xi2)))
                actual.update(rankone)
                conic=Counter((delta*(w-v))%p for v,w in product(range(p),repeat=2)
                              if (xi2*v*(v-xi)-xi*w*(w-xi2))%p==0)
                assert actual==conic
                diff=xi2-xi
                gamma=delta*diff*inv(4,p)%p
                mod=delta*diff*inv(2,p)%p
                rhs=Counter((mod+gamma*(z+inv(z,p)))%p for z in U)
                for k in rhs:
                    rhs[k]*=leg(xi*xi2,p)
                assert eq(conic,rhs,p)
                gram_count+=1
            for mode in range(p):
                roots=[z for z in U if delta*(z+inv(z,p))*inv(4,p)%p==mode]
                expct=Counter((delta*t*(z+inv(z,p))*inv(4,p)-mode*t)%p
                              for t,z in product(range(p),U))
                assert eq(expct,Counter({0:p*len(roots)}),p)
                assert 0<=len(roots)<=2
                conv_count+=1
    return m_count,gram_count,conv_count

def masks():
    count = deg = 0
    for u,p,J in ((5,11,19),(7,13,23),(11,17,25)):
        for a,b,c,d in product(range(1,J+1),repeat=4):
            if (a-b)%u or (c-d)%u:
                continue
            dn1,dn2=(b-a)//u,(d-c)//u
            assert max(abs(dn1),abs(dn2))<p/2
            even=all(v%2==0 for v in Counter((a%p,b%p,c%p,d%p)).values())
            internal=(a-b)%p==(c-d)%p==0
            same=(a-c)%p==(b-d)%p==0
            crossed=(a-d)%p==(b-c)%p==0
            assert even==(internal or same or crossed)
            if internal:
                assert a==b and c==d
            if same:
                assert dn1==dn2
            if crossed:
                assert dn1==-dn2
            if even and (not dn1 or not dn2):
                assert not dn1 and not dn2
            count+=1
            deg+=int(even)
    return count,deg

def floors():
    e=[F(-1)]*8
    for q,n,p,w in product(map(F,(".5624",".5625")),map(F,(".28995",".29005")),
                           map(F,(".262265",".26306")),(0,1)):
        s,f=q-p,n-p
        h=2*q+f-1
        r=w*f
        base=h-(s+f)/2-2*r
        generic_u_even=base+(2*h-p+(n-s)/2-3*r/2)/2
        e[0]=max(e[0],generic_u_even)
        e[1]=max(e[1],base+(h-p-r)/2) # two adjoints
        e[2]=max(e[2],base+(2*h+n/2-p-s-r)/2) # one adjoint
        e[3]=max(e[3],generic_u_even+(r-h)/2) # exact integer coincidence
        e[4]=max(e[4],generic_u_even-n/2) # all four same u scale
        e[5]=max(e[5],base+(n/2-p)/2) # R even, internal
        e[6]=max(e[6],base+(h+n/2-p-s)/2) # R even, crossed
        e[7]=max(e[7],base+(2*h-p-s-r)/2) # both local constants
    assert e==list(map(F,(".00788125","-.065965","-.0671775","-.06851125",
                          "-.13714375","-.069845","-.14357","-.13969")))
    return tuple(e)

if __name__ == "__main__":
    print("exact first FFT / conic Gram / convolution modes:",tests())
    print("literal U pair/R even intersection cases:",masks())
    print("conditional normalized signed Type I corner values:",floors())
