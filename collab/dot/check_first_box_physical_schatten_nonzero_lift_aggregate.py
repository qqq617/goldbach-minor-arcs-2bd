from fractions import Fraction as F
from itertools import product
from math import gcd

def cross_twist():
    u,r,p,q,pp=5,7,11,13,17
    c=u*r
    out=0
    for a,d,t in product(range(-11,12),[-2,-1,1,2],range(-2,3)):
        n=c*a*pow(pp,-1,q)%q + q*t
        nn=(n*pp-c*a)//q
        assert n*pp-nn*q==c*a
        orig=F(n*d*pow(p,-1,q),q)-F(nn*d*pow(pp,-1,p),p)
        rhs=-F(d*n,p*q)+F(c*a*d*pow(q*pp,-1,p),p)+F(2*c*a*d*pow(p*pp,-1,q),q)
        assert (orig-rhs).denominator==1
        # Multiplicative constants in the reduced p/q CRT.
        aphase=F(c*d*pow(q*pp,-1,p),p)+F(2*c*d*pow(p*pp,-1,q),q)
        b=aphase*p*q
        assert b.denominator==1
        assert (b.numerator*pp-c*d)%p==0
        assert (b.numerator*pp-2*c*d)%q==0
        out+=1
    return out

def double_lattice():
    p,q,qp,pp=5,7,11,13
    M=p*q*qp
    n=0
    for h,d in product([-2,-1,1,2],repeat=2):
        if h in (-d,d): continue
        tvalues={p:h,q:h+d,qp:d}
        R=sum(t*(M//v)*pow(M//v,-1,v) for v,t in tvalues.items())%M
        assert gcd(R,M)==1
        for eps in [1,p,q,qp,pp]:
            g=gcd(eps,M); ep=eps//g; Mp=M//g
            for k in range(0,Mp):
                j=-ep*R*k*pow(pp,-1,Mp)%Mp
                J=pp*j+ep*d*k
                assert J%pp==(ep*d*k)%pp
                for v,t in tvalues.items():
                    if Mp%v: continue
                    assert (pp*j+ep*t*k)%v==0
                    assert (J+ep*(t-d)*k)%v==0
                if 0<k<p*q:
                    # Moving j by a period does not alter the locks; small-k
                    # forbids exact zero whenever one of these sizes applies.
                    for t in tvalues.values():
                        if eps!=pp and k//pp<min(p,q,qp) and pp*j+ep*t*k==0:
                            raise AssertionError
                n+=1
    return n

def endpoints():
    vals=[]
    for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                         (F('.5624'),F('.5625'))):
        h=z+s+q-1
        vals.append(3*h-2*z)
        assert s-z>F('.0027')
    assert max(vals)==F('-.121895')
    return float(max(vals)), float(max(vals)/2+F('.06'))

if __name__=='__main__':
    print('cross-overlap exact phase checks:',cross_twist())
    print('double lattice CRT/shear checks:',double_lattice())
    print('fixed-d and small-d exponents:',endpoints())

