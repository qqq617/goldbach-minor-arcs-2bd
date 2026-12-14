"""The gcd of each sample and the exponent gain on all three words in II."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def samples():
    rows=both=0
    multi={}
    for u in range(17,41):
        for d in range(4,u):
            if gcd(u,d)>1:
                continue
            for g in range(1,13):
                if (u-d)%g:
                    continue
                for r in range(19,46):
                    c=u*r
                    A=17
                    if gcd(A*d,c)>1:
                        continue
                    for i in range(1,9):
                        if gcd(i,c)>1 or 12*d*i>=c:
                            continue
                        x=A*g*pow(d*i,-1,c)%c
                        b,t=gcd(g,r),gcd(g,i)
                        assert x and gcd(x,c)==gcd(g,c)==b
                        assert gcd(b,t)==1
                        k=(u,r,x,t)
                        le=multi.setdefault(k,(g//t,d*i//t))
                        assert le==(g//t,d*i//t)
                        rows+=1
                        both+=int(b>1 and t>1)
    assert both
    print('positions, distinct keys, both gcds nontrivial',rows,len(multi),both)


def costs():
    cases=0
    for n,r,v,h,b,t in product((7,15,41),(2,4,6),(17,31),(3,9),(1,2,3),(1,3,4)):
        s=r*v
        main=(n*n*s*s)**4
        moment=(Q((n*s)**2,b)+b*v**3*h)*(v*h)**2
        cost=Q(n**2*s*r,b*t)**3*t*moment/main
        value=Q(h*h,v*b**4)+Q(h**3,(n*r*b)**2)
        assert cost==value/t**2
        assert r**4*Q(n*n*s,b)**3*moment/main==r*value
        cases+=1
    print('rational costs',cases)


def full():
    values=[]
    for n,w,p,e in product((28695,28705),(28965,29580),(49995,50000),(6245,6250)):
        q=p+e
        f=n+w-q
        h=n+w+q-100000
        assert 1410<=f<=2045 and 3*(n+w)<200000 and n<2*w
        assert 2*h-w<=-510 and 3*h-2*n<=-13805
        values.append((f,h,2*h-w,3*h-2*n,2*h-n))
    print('II vertices and maxima, units 1e-5',len(values),list(map(max,zip(*values))))
    assert 2*28700+29500+112500-200000==-600
    assert 28700+2*29500+112500-200000==200
    assert 2*28995+29965+112480>200000


def finite():
    samples()
    costs()
    full()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(523,'RightColumnOnPrimitiveClasses')
