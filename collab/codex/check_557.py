from collections import defaultdict
from itertools import product
from math import gcd
from check_555 import wave


def finite():
    rs=[u*r for u in (3,5,7) for r in (11,13,17)]
    ps=(19,23)
    cols={(r,x):((x*x+3*r+5*x)%17)/r for r in rs
          for x in range(r) if gcd(r,x)==1}
    err=0.
    split=nonunit=short=0
    combined=defaultdict(complex)
    for (r,x),w in cols.items():
        for d in range(2,r+1):
            if r%d==0:
                combined[d,r//d,x%(r//d)]+=w
    for v in range(-310,311):
        errors=sum((int(v%p==0)-1/p) for p in ps)
        check=sum(wave(-v*y,p)/p for p in ps for y in range(1,p))
        err=max(err,abs(errors-check))
        if not v:
            continue
        direct=sum(w*wave(v*x,r) for (r,x),w in cols.items() if gcd(v,r)>1)
        grouped=sum((-1 if d in rs else 1)*a*wave((v//d)*y,t)
                    for (d,t,y),a in combined.items() if v%d==0)
        err=max(err,abs(direct-grouped))
        nonunit+=int(abs(direct)>.001)
        split+=1
    assert err<1.e-9
    print('products, nonunit sums, maximum error',split,nonunit,err)
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f=z+s-q
        h=z+s+q-1000000
        for g in (0,f-2000,f):
            Z=2*z+s-g
            assert 2*(g-f)+2*h+g-s-34000<=-980
            assert f+h-s<=-119420 and s+h-2*z<=-126980
            assert Z-2*(z+s)<=-299890 and (not g or Z+1000<3*z)
            assert 2*(2*g-f-2*z-3*s)+Z+2*(z+s)+2*(s+h)==2*(g-f)+2*h+g-s
            short+=1
    assert 852500-34000==818500 and 818500-290000==528500
    print('endpoint tests',short)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(557,'ASecondMomentOnProductsOfFrequencies')
