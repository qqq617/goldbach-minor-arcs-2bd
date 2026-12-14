"""Endpoint windows before the first dispersion square."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def cover(a,b,n):
    assert 0<=a<=b<=n
    step=1
    while step<=n:
        if a==b: break
        if a%2:
            yield step,a
            a+=1
        if b%2:
            b-=1
            yield step,b
        a//=2
        b//=2
        step*=2


def finite():
    tree=pairs=crt=0
    n=32
    t=[i for i in range(23,220) if all(i%d for d in range(2,i))][:n]
    assert len(t)==n
    for a in range(n+1):
        for b in range(a,n+1):
            blocks=list(cover(a,b,n))
            pts=[k for s,i in blocks for k in range(s*i,s*(i+1))]
            assert sorted(pts)==list(range(a,b))
            assert len(blocks)<=2*n.bit_length()
            tree+=1
    for d in (1,2,4,8,16,32):
        selected={}
        for i in range(n//d):
            for a,b in product(t[d*i:d*(i+1)],repeat=2):
                assert (a,b) not in selected
                selected[a,b]=i
                pairs+=1
        assert len(selected)==n*d
    for A in (12,19,50,77):
        for d,u in product([5,7,11,13,17,19],repeat=2):
            if d>=u or A%d==0 or A%u==0: continue
            for l in range(1,u-d+1):
                if (u-d)%l or gcd(l,A*u*d)>1:continue
                g=(u-d)//l
                for s,r in product(t[:7],repeat=2):
                    if s==r or gcd(u*r,d*s)>1:continue
                    i=pow(d*s,-1,u*r)
                    j=(d*s*i-1)//(u*r)
                    m=A*(s*i-r*j)
                    assert m*u-A==A*l*g*s*i
                    assert m*d-A==A*l*g*r*j
                    assert (m*u-A)%(l*s)==(m*d-A)%(l*r)==0
                    crt+=1
    for a,b,q in product((289950,290050),(299890,300185),(562400,562500)):
        z,s,v=[Q(x,10**6) for x in (a,b,q)]
        h,f=z+s+v-1,z+s-v
        assert 2*h-s<=Q(5285,10**6)
        assert f>=Q(2734,10**5)
        assert 3*(z+s)/2-1<=-Q(1146475,10**7)
        assert h-s<=-Q(147155,10**6)
    print('intervals, ordered pairs at all levels, lifted congruences',tree,pairs,crt)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(581,'FirstBoxWithExceptionalTargets')
