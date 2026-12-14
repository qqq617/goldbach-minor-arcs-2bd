"""Short centers, sifted cofactors and exact reconstruction, note 497."""
from math import gcd, prod
from fractions import Fraction as Q
from itertools import product
from check_493 import phi,ds


def centers():
    n=0
    shared=0
    for q in range(1,5001):
        k=q
        for p in (2,3,5,7,11):
            while k%p==0:k//=p
        j=q//k
        assert gcd(k,j)==1 and j*k==q
        assert phi(q)==phi(k)*phi(j)
        assert Q(1,phi(q))-Q(1,k*phi(j))==Q(1,k*phi(j))*(Q(k,phi(k))-1)
        n+=1
        shared+=int(j>1 and k>1)
    print('center decompositions and mixed moduli',n,shared)


def density():
    n=tested=0
    for A,r,q in product((2,8,10,12,18,28),(11,13,17),range(1,60)):
        if gcd(q,r*A)>1:continue
        small=[p for p in (2,3,5,7) if (A*q)%p]
        for P in ([],small[::2],small):
            W=prod(small)
            z0=A*pow(q,-1,r)%r
            count=0
            for z in range(z0,r*W,r):
                tested+=1
                v=(A-q*z)//r
                count+=int(gcd(v,W)==1 and gcd(prod(P),q*z)==1)
            left=prod(1-Q(1+int(p in P),p) for p in small)
            right=prod(1-Q(1,p) for p in small)*prod(1-Q(1,p-1) for p in P)
            assert count==W*left==W*right
            n+=1
    print('CRT densities and candidate residues',n,tested)


def assemble():
    n=rows=nonzero=0
    for A,r,q in product((600,608,720,722,840),(11,13,17),range(1,64)):
        if gcd(r*q,A)>1:continue
        k=q
        for p in (2,3,5,7):
            while k%p==0:k//=p
        j=q//k
        assert gcd(r,j)==1
        for left in (1, A//(3*r)):
            t=[0,0]
            jrow=[0,0]
            c=u=0
            for v in range(left,(A-1)//r+1):
                if len(ds(v))!=2 or gcd(v,A)>1:continue
                y=A-r*v
                good=int(any(y%p==0 and j%p for p in (3,5,7)))
                t[good]+=v*int(y%q==0)
                jrow[good]+=v*int(y%j==0)
                c+=v*int(gcd(q,r*v)==1)
                u+=v*(int(y%q==0)-Q(int(gcd(q,r*v)==1),phi(q)))
                rows+=1
            term=[t[i]-Q(jrow[i],k) for i in range(2)]
            center=Q(sum(jrow),k)-Q(c,phi(q))
            assert u==term[0]+term[1]+center
            assert abs(u)<=abs(term[1])+abs(center)+t[0]+Q(jrow[0],k)
            nonzero+=int(all([term[0],term[1],center]))
            n+=1
    print('reconstructed interval sums, rows, all terms nonzero',n,rows,nonzero)
    assert nonzero


def scales():
    n=0
    for r,q in product(range(1270,2501,5),range(0,6667,3)):
        assert 12*(10000-r-q)>=10000 and 10000*63>64*(q+r)
        assert 10000*63>64*(r+7000)
        n+=1
    print('scale pairs',n)


def finite():
    centers()
    density()
    assemble()
    scales()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(497,'AbsoluteMovingResidues')
