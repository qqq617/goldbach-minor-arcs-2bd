"""Certificates for *candidate selector failures*, not a theorem on the physical support.
Run after putting the pinned collab/codex directory on PYTHONPATH.
Rows are affine; vertex checks require one common blocking row for each option.
"""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from check_445 import K, L
from check_472 import data, complement

A=Q('.9998'); m=Q('.0001'); lam=Q('.1336')
labels={'47.01','47.02','47.12','47.18','47.23','47.27'}
def I(xs,size):
    return combinations(range(len(xs)),size)

def alpha_rows(s,q,f):
    h=2*q+f-1
    down=(m,2*f+h-s+m,5*f+8*h-4*q+1-2*s+4*m,4*q+5*f+2*s-3+4*m)
    up=((f-m)/2,(lam-m)/3,Q(2,3)-q-f-m,q-2*h-m,(s-m)/8,(h-m)/4,
              h-7*s/25-m,(9*(s-h)-16*m)/23,Q(2,3)*(2*q-1-s/4-m))
    return (-f,f-lam+m,q+f+3*s/2-1+m,s-Q('.43'),
            *(a-b for a in down for b in up))

def direct470(pt):
    *xs,p,e=pt; q=p+e
    for size in (2,3):
        for ii in I(xs,size):
            n=sum(xs[i] for i in ii)
            for i in ii:
                for rho in (e,Q(0)):
                    yield (rho-lam+m,*alpha_rows(xs[i],q,n+rho-q))

def direct474(pt):
    *xs,p,e=pt; q=p+e
    for i,j in permutations(range(4),2):
        s=xs[i]; n=s+xs[j]; f=n-q; h=n+q-1
        down=(m,2*n+3*s-2+m)
        up=(f-m,(2*s/5-m)/7,(2*q-1-s/4-m)/(Q(13,4)+Q(7,64)))
        yield (Q('.27')-s,s-Q('.31'),Q('.54')-q,q-Q('.5625'),
            -f,f-Q('.045'),2*s/5-h,h-3*s/5,*(a-b for a in down for b in up))

def axis(pt,d):
    *xs,p,e=pt; q=p+e
    for u in (d,p-d):
        for size in (1,2,3):
            for ii in I(xs,size):
                n=sum(xs[i] for i in ii)
                for i in ii:
                    s=xs[i]; h=2*q-1; b=A-q-3*s/2
                    upper=((A+s-2*q)/3,(4*(K-q)-2*s)/5,b,
                          (134*b-10*s+27*h)/107,(134*b-20*s+67*h)/67)
                    for g in (Q(0),e):
                        f=n-g-u
                        yield (L-f,*(f-v for v in upper))
                        if size in (2,3):
                            yield alpha_rows(s,q,f)
                if size>=3: continue
                for r,g in ((Q(0),Q(0)),(Q(0),e),(e,Q(0))):
                    b=n+r; s=u+g; z=1+A-b-q-Q(7,96)
                    core=(n+q-A,q+L-b-s,s+2*b-A,2*s+2*b+q-1-A)
                    yield (*core,b+q-Q('.995'),s-Q('.25'))
                    yield (*core,s-z/4,s-(3*z-1)/8)
                    yield (*core,2-2*b-2*q-s,s-3*(q-b)/2,s-(1+A-b-q)/4,
                          s-(Q('1.4998')-b-q)/2,s-17*A/62,s-17*(A-Q('.5'))/28)

def missing(vertices, opts):
    """Logically sound one-row witness; false only means this test is inconclusive."""
    rows=[list(opts(pt)) for pt in vertices]
    return all(any(min(col)>0 for col in zip(*cand)) for cand in zip(*rows))

def screen_stops_before(vertices,j):
    # t* is at most max(.07, all absolute right endpoints), even for impossible options.
    # min(t-e-.0002, A-3t-e-max(0,.5-2t)) gives three affine upper bounds.
    if j+Q('.0005')<=Q('.07'): return False
    for i,r in product(range(4),range(2)):
        cols=[]
        for *xs,p,e in vertices:
            t=xs[i]+r*e
            cols.append((t-Q('.30'),j+Q('.0005')-(t-e-Q('.0002')),
                         j+Q('.0005')-(A-3*t-e),
                         j+Q('.0005')-(A-Q('.5')-t-e)))
        if not any(min(c)>0 for c in zip(*cols)): return False
    return all(j<p/2 for *xs,p,e in vertices)

def vertices(pt,rad):
    return [tuple(a+rad*s for a,s in zip(pt,eps))
            for eps in product((-1,1),repeat=6)]

def certificate(pt, gaps, rad):
    vs=vertices(pt,rad)
    if not all(Q('.14582')<x and w<Q('.3746') for x,y,z,w,p,e in vs): return None
    if not missing(vs,direct470) or not missing(vs,direct474): return None
    for a,b in gaps:
        for i in range(1,10):
            j=a+(b-a)*i/10
            if screen_stops_before(vs,j) and missing(vs,lambda pt:axis(pt,j)):
                return j

def main():
    for name,pt,_,gaps in data():
        if name not in labels: continue
        for d in ('0.0001','0.00005','0.00002','0.00001','0.000001'):
            j=certificate(pt,gaps,Q(d))
            if j is not None:
                assert any(a<j<b for a,b in complement(pt[:4],pt[4],pt[5]))
                print(name,d,'%.10f'%j,j)
                break
        else:
            print(name,'inconclusive')
if __name__=='__main__': main()
