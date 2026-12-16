"""Finite first-color hybrid identities and exact correlated scales."""
from fractions import Fraction as F
from itertools import product
import cmath,math

def finite():
    nav=nunits=nsupport=0
    for p in (5,7,11,13):
        ep=lambda x:cmath.exp(2j*math.pi*(x%p)/p)
        q=[0]+[1/(1+b) for b in range(1,p)]
        for d in range(1,p):
            v=[complex((7*a+d)%7-3,(a*d+d)%5-2) for a in range(p)]
            w=[max(0.0,1-min(a,p-a)/2) for a in range(p)]
            fw=[sum(w[a]*ep(-j*a) for a in range(p))/p for j in range(p)]
            e1=sum(q[b]*abs(sum(v[a]*w[(a*pow(d,-1,p))%p]*ep(b*a*pow(d,-1,p))
                                for a in range(p)))**2 for b in range(p))
            e2=sum(v[a]*v[c].conjugate()
                   * w[(a*pow(d,-1,p))%p]*w[(c*pow(d,-1,p))%p]
                   * sum(q[b]*ep(b*(a-c)*pow(d,-1,p)) for b in range(p))
                   for a,c in product(range(p),repeat=2))
            assert abs(e1-e2)<1e-6
            out=[sum(v[a]*ep(s*a*pow(d,-1,p)) for a in range(p)) for s in range(p)]
            for b in range(p):
                y=sum(v[a]*w[(a*pow(d,-1,p))%p]*ep(b*a*pow(d,-1,p)) for a in range(p))
                assert abs(y-sum(fw[j]*out[(b+j)%p] for j in range(p)))<1e-8
                nav+=1
        for b,j in product(range(-p//2+1,p//2+1),repeat=2):
            if abs(b)>p/4 and abs(j)<p/5:
                assert (b+j)%p!=0
                nsupport+=1
        nunits+=p-1
    return nav,nunits,nsupport

def corners():
    r=F(".0027")+F(".0005")
    wexp=[F("-.068765"),F("-.00825"),F("-.086715")]
    m=tuple(x+r/2 for x in wexp)
    assert m==tuple(map(F,("-.067165","-.00665","-.085115")))
    return tuple(map(float,m))

if __name__=="__main__":
    print("finite weighted Fourier and gap:",finite())
    print("hybrid shared-profile corners:",corners())
