"""Finite checks of reciprocity, CRT Kloosterman kernel, d-projection, exponents."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from cmath import exp, pi


def units(m):
    return [x for x in range(m) if gcd(x,m)==1]


def kl(m,n,z):
    return Counter((n*x-z*pow(x,-1,m))%m for x in units(m))


def conv(A,B,m):
    C=Counter()
    for (a,x),(b,y) in product(A.items(), B.items()):
        C[(a+b)%m]+=x*y
    return C


def lift(K,m,Q):
    return Counter({j*(Q//m):v for j,v in K.items()})


def zero_mode_reduce(poly,d):
    """For prime d: evaluate formal polynomial modulo 1+X+...+X^(d-1)."""
    top=poly[d-1]
    return tuple(poly[j]-top for j in range(d-1))


def check():
    A,u,d,s,t,g=19,5,7,11,13,1
    Q=d*s*t
    W=Counter()
    for a,b in product((-2,-1,1,2), repeat=2):
        k=a*t-b*s
        z=(A*g*k*pow(u,-1,Q))%Q
        assert gcd(k,s*t)==1
        for r in range(14,39):
            if gcd(r,Q)!=1:
                continue
            c=u*r
            f1=F(A*g*k*pow(Q,-1,c),c)
            f2=F(-z*pow(r,-1,Q),Q)+F(A*g*k,c*Q)
            assert (f1-f2).denominator==1
            W["reciprocities"]+=1
        for n in (0,1,2,d,s,t,d*s,d*t,s*t,Q-1):
            K=kl(Q,n,z)
            locals_=[]
            for m in (d,s,t):
                inv=pow(Q//m,-1,m)
                locals_.append(lift(kl(m,n*inv,z*inv),m,Q))
            assert K == conv(conv(locals_[0],locals_[1],Q),locals_[2],Q)
            W["CRT_kernels"]+=1
            for m in (s,t):
                inv=pow(Q//m,-1,m)
                if n%m==0:
                    assert zero_mode_reduce(kl(m,n*inv,z*inv),m)==(-1,)+(0,)*(m-2)
                    W["zero_linear_s_t"]+=1
            if n%d:
                continue
            assert zero_mode_reduce(kl(d,0,z*pow(s*t,-1,d)),d)==(
                d*(k%d==0)-1,)+(0,)*(d-2)
            W["background_or_resonance"]+=1
            zst=(A*g*k*pow(u,-1,s*t)*pow(d,-1,s*t))%(s*t) if gcd(d,s*t)==1 else None
            j=n//d
            assert lift(kl(s*t,j,zst),s*t,Q)==conv(locals_[1],locals_[2],Q)
            if not k%d:
                assert zst==(A*g*(k//d)*pow(u,-1,s*t))%(s*t)
                W["resonance"]+=1
                # Test inverse relative completion as integer orthogonality.
                # c0 phase has coefficient depending on x and Kloosterman numerator;
                # delta kills all x except r, even if r is multiple of d.
                for r in (d,2*d,16,17,19,22):
                    direct=Counter()
                    for x in units(s*t):
                        residue_count=Counter(j0*(x-r)%(s*t) for j0 in range(s*t))
                        if x==r%(s*t):
                            assert residue_count==Counter({0:s*t})
                            direct[-zst*pow(x,-1,s*t)%(s*t)]+=s*t
                        else:
                            gg=gcd(s*t,x-r)
                            assert residue_count==Counter({i:gg for i in range(0,s*t,gg)})
                    expected=Counter()
                    if gcd(r,s*t)==1:
                        expected[-zst*pow(r,-1,s*t)%(s*t)]+=s*t
                    assert direct==expected
                    W["projection_orthogonality"]+=1
    # Compare toy fourth moment to exact energy identity.
    inv_r=[pow(r,-1,s*t) for r in range(12,24) if gcd(r,s*t)==1]
    sums=Counter((x+y)%(s*t) for x,y in product(inv_r,repeat=2))
    E=sum(m*m for m in sums.values())
    total=sum(abs(sum(exp(2j*pi*(j*x%(s*t))/(s*t)) for x in inv_r))**4
              for j in range(s*t))
    assert abs(total-(s*t)*E) < 1e-6
    for z0,sg,q in product((289950,290050),(299890,300185),(562400,562500)):
        h = z0+sg+q-1000000
        assert z0+h-F(3*sg,2)<=-7345
        assert h-z0<=-137315
        assert 2*h-z0-F(q-sg,4)<=F(-200635,4)
        assert 147000+h-sg<=-450
    print(dict(W), "E_st",E, "8 exact exponent corners")


if __name__=="__main__":
    check()

