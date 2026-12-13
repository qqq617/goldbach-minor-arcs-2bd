"""Check the integer substitutions, exceptional sets and powers of note 425."""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import gcd
from check_424 import costs


def hits(stats):
    equal=Counter()
    both=Counter()
    for a,s,t,c,d in product((8,21,55), (3,5,7,11),(3,5,7,11),range(2,32),range(2,21)):
        if s==t or gcd(s*t,a*c)>1 or gcd(c,d)>1:
            continue
        both.clear()
        equal.clear()
        for y in range(1,71):
            z=s*y
            if (d*z+a)%c:
                continue
            l=(d*z+a)//c
            for w in range(1,71):
                if (d*t*w+a)%c:
                    continue
                assert (z-t*w)%c==0
                both[y,w,(z-t*w)//c]+=1
            for k in range(-1000//c,1000//c+1):
                if (z-k*c)%t:
                    continue
                w=(z-k*c)//t
                if 1<=w<=70:
                    assert c*l-d*z==a and c*(l-d*k)-d*t*w==a
                    equal[y,w,k]+=1
        assert both==equal and all(v==1 for v in both.values())
        stats['systems']+=1
        stats['pairs']+=sum(both.values())
        stats['zero']+=sum(k==0 for y,w,k in both)
        stats['negative']+=sum(k<0 for y,w,k in both)


def lattice(stats):
    primes=(101,103,107,109,113,127,131,137,139)
    T,V,M,G=31,24,18,4
    for s,t,k,b in product(primes,primes,range(-V,V+1),(1,2,6,35)):
        if not G<abs(k) or not 0<abs(s-t)<=T:
            continue
        for xi,delta in ((s,s-t),(1,1)):
            failed=[]
            for m in range(-M,M+1):
                if not m:
                    continue
                for n in range(1,M//abs(m)+1):
                    if (b*k*m-xi*n)%t:
                        continue
                    if b*k*m==delta*n and n>G:
                        stats['kept_exact']+=1
                        continue
                    failed.append((m,n))
                    if b*k*m!=delta*n:
                        assert (b*k*m-delta*n)%t==0
                        stats['divisor']+=1
                    else:
                        assert xi==s and n<=G
                        g=gcd(m,n)
                        assert (b*k)%(n//g)==0
                        assert abs(m//g)*b*abs(k)<=T*(n//g)
                        stats['exact']+=1
            stats['directions']+=1
            if not failed:
                stats['pass']+=1
                for n in range(1,G+1):
                    m=(xi*n*pow(b*k,-1,t))%t
                    assert min(m,t-m)*n>M
                    stats['spacing']+=1
                for m in range(-6,7):
                    for n in range(-3,4):
                        assert (b*k*m-xi*n)%t!=0 or (m,n)==(0,0)
            # Independently enumerate the classes from the second coordinate.
            reverse=[]
            for n in range(1,M+1):
                m=(xi*n*pow(b*k,-1,t))%t
                if 2*m>t:
                    m-=t
                if abs(m*n)<=M and (b*k*m!=delta*n or n<=G):
                    reverse.append((m,n))
            assert sorted(reverse)==sorted(failed)


def finite():
    stats=Counter()
    hits(stats)
    lattice(stats)
    print(stats)
    assert all(stats[k] for k in ('pairs','negative','zero','divisor','exact','kept_exact','pass'))
    rows=list(costs())
    assert len(rows)==32
    assert max(r[9] for r in rows)==Q('.176905')
    assert max(r[11]+Q('.001') for r in rows)==Q('-.012075')
    assert min(r[4]-Q('.001') for r in rows)==Q('.02395')
    assert all(r[12]==Q('.0012') for r in rows)
    a,b=Q('.22999'),Q('.23001')
    single=[]
    for (x,y,z),p,e,g in product(((a,a,a),(a,a,b),(a,b,b),(b,b,b)),
                                 (Q('.49999'),Q('.5')),(Q('.06249'),Q('.0625')),
                                 (Q(0),Q('.0051'))):
        w=1-x-y-z
        f=x+w-p-g
        rho=e-g
        h=2*(p+e)+f-1
        j=f+x+rho
        raw=(rho+x+j+h)/2+(Q('.5')-2*rho-x)/2+(f+h-rho)/2-(x+w)
        assert raw==f+h-w+Q(1,4)-x/2-rho/2
        single.append(raw)
    assert max(single)==Q('-.001235')<Q('-.001225')
    print("32 rational vertices. Single column:",max(single))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(425,'DeterminantTests')
