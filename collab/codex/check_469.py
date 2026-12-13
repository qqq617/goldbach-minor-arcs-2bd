"""Formal Hecke algebra in the equal dilation prime calculation of 469."""
from functools import lru_cache
from itertools import product
from math import gcd
from check_449 import divisors


@lru_cache(None)
def data(n):
    if n==1:return 1,1
    p=2
    while n%p:p+=1
    z=p%5-2
    prev,val=0,1
    k=0
    while n%p==0:
        n//=p
        prev,val=val,z*val-prev
        k+=1
    t,m=data(n)
    return (val*t,(-m if k==1 else 0))


def l(n):
    return data(abs(n))[0]


def inv(B,r,k):
    if k%r: return 0
    return sum(data(e)[1]*l(B//e)*l(k//(e*r))
               for e in divisors(gcd(B,k//r)))


def finite():
    gpart=kpart=zero=both=total=0
    for A,a,g,k in product((26,38,70,92),(3,5,7,11),range(1,36),range(-66,67)):
        if not k or A%a==0: continue
        B=A*g
        lead=l(a)*inv(B,1,k)
        if g%a==0:
            sub=inv(B//a,1,k)
            gpart+=1
            both+=int(k%a==0)
        else:
            sub=inv(B,a,k)
            kpart+=int(k%a==0)
            zero+=int(k%a!=0)
        assert sub==(l(B*k//a) if B*k%a==0 else 0)
        assert lead-sub==l(A*g*a*k)
        total+=1
    print('identities',total,'g',gpart,'both',both,'only k',kpart,'no correction',zero)
    assert gpart+kpart+zero==total
    assert 0<both<gpart


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(469,'EqualPrimeMoment')
