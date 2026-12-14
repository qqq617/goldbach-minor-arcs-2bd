"""A common factor can come from r even when it does not divide A."""
from math import gcd
from itertools import product
from collections import defaultdict


def finite():
    total=bad=light=extra=0
    for A in (30030,65536,90090):
        directions=defaultdict(set)
        for l,r,d in product(range(2,8),range(11,30),range(-25,26)):
            p=l*r
            if gcd(d,p)>1 or gcd(A,r)>1:
                continue
            n0=-A*pow(p,-1,abs(d))%abs(d)
            for n in range(n0-abs(d),n0+1,abs(d)):
                b=(A+p*n)//d
                for g in (-6,-4,-3,-2,1,5):
                    u=d+g*l
                    c=r*u
                    X=r*n+g*b
                    k=gcd(c,X)
                    e=gcd(r,g)
                    assert gcd(r,X)==e and k%e==0 and A%(k//e)==0
                    assert gcd(A,e)==1 and u%(k//e)==0
                    q=gcd(d,n)
                    assert A%q==0
                    if 1250*(k//e)<A:
                        directions[c,X].add((abs(d)//q,n//q*(1 if d>0 else -1)))
                        assert len(directions[c,X])==1
                        light+=1
                    total+=1
                    bad+= A%k!=0
                    extra+=q>1
    assert min(bad,light,extra)>0
    print('points, gcd outside A, small directions, nonprimitive Y',
          total,bad,light,extra)
    for s,f,z,h in product((299890,300185),(27340,27835),
                           (289950,290050),(152240,152735)):
        assert z-h-f-50000>=59380
        assert 10**6-3*s>=99445
        assert f-s+50000<=-222055
    print('corners',16)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(547,'TwoPartsOfThePlaneCommonFactor')
