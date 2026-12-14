"""Integer lattice, finite residues and root-density checks for note 488."""
from fractions import Fraction as Q
from math import gcd
from itertools import product
from collections import Counter


def mobius(n):
    s=1
    d=2
    while d*d<=n:
        if n%d==0:
            n//=d
            if n%d==0:return 0
            s=-s
        d+=1
    return s if n==1 else -s


def divisors(n):
    return [d for d in range(1,n+1) if not n%d]


def coordinates():
    c1=c2=0
    for A in (2,4,6,10,12,18,25,27,32,35,42,60,125):
        for u in range(2,39):
            if gcd(u,A)>1: continue
            for v in range(1,2*u+1):
                if gcd(u,v)>1:continue
                c=-A*pow(v,-1,u)%u
                d=(A+c*v)//u
                slope=v*pow(u,-1,A)%A
                assert (d-slope*c)%A==0 and gcd(c,u)==1
                for w in range(-4,5):
                    z=(slope*w)%A-A
                    assert all(((u*k-v*w)%A==0)==(k==z+A)
                               for k in (z+A,z+A+1))
                    x=(w*d-z*c)//A
                    y=(u*z-v*w)//A
                    assert (u*x+c*y,v*x+d*y)==(w,z)
                    assert gcd(x,y)==gcd(w,(z-slope*w)//A)
                    if gcd(w,A)==1:
                        assert gcd(x,y)==gcd(w,z)
                    c1+=1
                for p in (2,3,5,7,11):
                    if A%p==0:continue
                    if u%p:vec=(-c*pow(u,-1,p)%p,1)
                    else:vec=(1,0)
                    h,k=vec
                    assert (u*h+c*k)%p==0 and (v*h+d*k)%p!=0
                    c2+=1
    print('lattice coordinates, projective tests',c1,c2)


def root_ranges():
    cnt=0
    for A,u,S in product((4,9,12,25,60,77),range(2,64),(1,2,3,5,6,10,14,15,21)):
        if gcd(A,u)!=1:continue
        if gcd(A,S)!=1:continue
        ds=divisors(u)
        for start,end in ((0,u),(u//4,4*u//5),(1,u//2)):
            cs=[-A*pow(v,-1,u)%u for v in range(1,u+1) if gcd(v,u)==1]
            hist=Counter(c%S for c in cs if start<=c<end)
            for r in range(S):
                if gcd(u,r,S)>1:
                    assert hist[r]==0
                    continue
                total=0
                for d in ds:
                    if gcd(d,S)>1:continue
                    a=d*(pow(d,-1,S)*r%S)
                    total+=mobius(d)*((end-1-a)//(d*S)-(start-1-a)//(d*S))
                density=sum(Q(mobius(d),d) for d in ds if gcd(d,S)==1)
                assert total==hist[r]
                assert abs(total-Q(end-start,S)*density)<=len(ds)
                cnt+=1
    print('interval residue rows',cnt)


def local_law():
    n=0
    for S in (1,2,3,5,6,7,10,15,21,30,35,42,55,70,105):
        primes=[p for p in divisors(S) if p>1 and len(divisors(p))==2]
        rows=Counter()
        for u,c in product(range(S),repeat=2):
            if gcd(u,c,S)>1:continue
            key=tuple(-c*pow(u,-1,p)%p if u%p else p for p in primes)
            rows[key]+=1
            n+=1
        h=j=1
        for p in primes:
            h*=p+1
            j*=p-1
            assert 1-Q(1,p)-Q(1,p**2)+Q(1,p**2)==(1-Q(1,p**2))*Q(p,p+1)
        assert len(rows)==h and set(rows.values())=={j}
    print('finite primitive rows',n)


def finite():
    coordinates()
    root_ranges()
    local_law()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(488,'ShiftLatticeRoots')
