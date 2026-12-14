"""Dual diagonal. The period for s=t is s in *both* directions."""
from check_540 import w
from itertools import product
from math import ceil, fsum, gcd, hypot


def finite():
    count=terms=0
    worst=0.
    for (A,d,r,l),s,F in product(((10,3,7,2),(20,3,7,1),(39,5,11,3)),
                               (5,7,11,13), (1.,1.25)):
        if gcd(s,A*r)>1 or s/F<4:
            continue
        n=-A*pow(l*r,-1,d)%d
        b=(A+l*r*n)//d
        val=[2*x-(s-1) for x in range(s)]
        assert sum(val)==0
        def z(i,j):
            c=r*(i*d+j*l)
            x=i*r*n+j*b
            return val[x*pow(c,-1,s)%s] if c%s else 0
        grid={(i,j):z(i,j)**2 for i,j in product(range(s),repeat=2)}
        target=(s-1)*sum(a*a for a in val)
        assert sum(grid.values())==target
        q=s*s
        M=ceil(5*q/F)
        G=5*q
        total=0.
        row=[]
        for i in range(-M,M+1):
            row.append(fsum(w(hypot(i*F/q,j/q))*grid[i%s,j%s]
                      for j in range(-G,G+1)))
        total=F/q*fsum(row)
        worst=max(worst,abs(total-target))
        count+=1
        terms+=(2*M+1)*(2*G+1)
    assert count>=8 and worst<1.e-8
    print('diagonal cases and weighted terms',count,terms)
    print('worst absolute error',worst)
    for s,f,h in product((299890,300185),(27340,27835),(152240,152735)):
        assert s-f>=272055 and h-s<=-147155
        assert 2*s+f<=628205 and 3*s+h<=1053290
    print('exponent tests',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(541,'DualDiagonalWithBothPeriodsComplete')
