from cmath import exp
from itertools import product
from math import gcd,pi,sqrt
from check_560 import centered
from check_561 import transform,inverse
from check_562 import K


def basis(p,x,j):
    return 1/sqrt(p) if j==p else K(p,x,j)


def finite():
    err=0.
    live=discs=tables=0
    for d,e in ((7,11),(11,7),(11,13),(13,17)):
        r=d*e
        X=centered(r)[2]
        X[0]=0
        z=transform(X)
        z=[t if gcd(i,r)==1 else 0 for i,t in enumerate(z)]
        V=inverse(z)
        lam=[.1,.2,.4,.3]
        def F(t):
            return abs(sum(w*exp(2j*pi*t*i) for i,w in enumerate(lam)))**2
        mass=sum(abs(x)**2 for x in V)
        phys=0j
        for i,k in product(range(4),repeat=2):
            v=k-i
            phys+=lam[i]*lam[k]*sum(V[x]*V[x*pow(1+v*x,-1,r)%r].conjugate()
                           for x in range(r) if gcd(1+v*x,r)==1)
        m1=m2=total=0.
        for j in range(e+1):
            B=[sum(z[(a*e+b*d)%r]*basis(e,b,j) for b in range(e)) for a in range(d)]
            E=sum(abs(x)**2 for x in B)
            m1+=E
            L=1+j%3
            I=set(sorted(range(1,d),key=lambda a:-abs(B[a]))[:L])
            assert all(L*abs(x)**2<=E+1.e-9 for a,x in enumerate(B) if a not in I)
            kept=lost=full=0.
            for i in range(d+1):
                f=F(i/d+j/e)
                x=sum(v*basis(d,a,i) for a,v in enumerate(B) if a in I)
                y=sum(v*basis(d,a,i) for a,v in enumerate(B) if a not in I)
                full+=f*abs(x+y)**2
                lost+=f*abs(x)**2
                kept+=f*abs(y)**2
                m2+=abs(x+y)**2
                live+=1
            total+=r*full
            assert lost<=5*sum(w*w for w in lam)*L*E+1.e-8
            assert full<=2*(kept+lost)+1.e-8
            discs+=L
            tables+=1
        err=max(err,abs(mass-r*m1),abs(mass-r*m2),abs(phys-total))
    print('columns, deleted coordinates, spectral points, max error',tables,discs,live,err)
    assert err<1.e-7
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert 2*h-s+256700-(q-s)<=-230
        assert z+s-q+100<=27935 and 2*s-q+100<=38070
    print('center upper widths',290000+300000-562500+100,600000-562500+100)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(563,'SparseDeletionsAfterOneLocalTransform')
