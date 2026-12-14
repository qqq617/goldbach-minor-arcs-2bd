"""Exact levels on residues above A, including nonunit strata (note 490)."""
from cmath import exp,pi
from collections import Counter
from math import gcd,lcm
from itertools import product
from check_488 import divisors,mobius


def phase(t):
    return exp((2j*pi)*t)


def level(A,k,x,z):
    return sum(mobius(k//d)*A*d for d in divisors(k) if (x-z)%(A*d)==0)


def convolution():
    num=0
    for A in (4,6,8,9,10,12,18,25,36):
        for k,v in product(range(1,10),repeat=2):
            D=lcm(k,v)
            # Normalized counting measure is 1/(A D) over a single common period.
            # Positions congruent to x mod A are the only potentially nonzero entries.
            row=[level(A,k,1,1+t*A) for t in range(D)]
            col=[level(A,v,1,1+t*A) for t in range(D)]
            for j in range(D):
                val=sum(b*col[(t-j)%D] for t,b in enumerate(row))
                assert val==A*D*(k==v)*row[j]
                num+=1
            assert row[0]==A*sum(gcd(k,h)==1 for h in range(1,k+1))
    print('same-level and mixed convolutions',num)


def strata():
    n=r=0
    for A,d in product((4,6,9,12,25,32,48,63),range(1,16)):
        Q=A*d
        rows=Counter(gcd(x,Q) for x in range(Q) if gcd(x,A)==1)
        assert set(rows)=={g for g in divisors(d) if gcd(g,A)==1}
        for g,c in rows.items():
            units={x//g for x in range(Q) if gcd(x,Q)==g}
            assert units=={j for j in range(Q//g) if gcd(j,Q//g)==1}
            assert len(units)==c
            n+=1
            r+=c
    print('gcd strata and rows',n,r)


def rational():
    n=0
    for A,k in product((6,8,12,15,25,36,49,64), range(1,18)):
        for a,b in ((19,23),(23,29),(31,31)):
            ia,ib=pow(a,-1,A*k),pow(b,-1,A*k)
            for x in range(1,A):
                if gcd(A,x)>1:continue
                z=b*x*pow(a,-1,A)%A
                y,w=A-x,A-z
                t=(b*y-a*w)//A
                val=sum(phase(h*(t%k)/k) for h in range(k) if gcd(h,k)==1)
                assert abs(A*val-level(A,k,ia*y,ib*w))<2e-10
                n+=1
    print('rational projections',n)


def gram():
    n=0
    for A,T in ((8,5),(12,6),(18,6),(24,7),(36,8)):
        Y=11
        D=A/Y
        xs=[x for x in range(1,A) if gcd(x,A)==1]
        data=[(a,A-x,phase((a+2*x)/13)/a) for a in (11,13,17,19) for x in xs]
        for j in range(-2,3):
            freq=j/3
            direct=0j
            for a,y,v in data:
                for b,w,u in data:
                    delta=b*y-a*w
                    if delta%A:continue
                    angular=phase(-freq/D*(y/a-w/b))
                    ram=sum(phase(h*((delta//A)%k)/k)
                            for k in range(1,T+1) for h in range(k) if gcd(h,k)==1)
                    direct+=v*u.conjugate()*angular*ram*Y
            squared=0
            for k in range(1,T+1):
                layer=0
                for d in divisors(k):
                    mod=A*d
                    acc=Counter()
                    for a,y,v in data:
                        acc[pow(a,-1,mod)*y%mod]+=v*phase(-freq*y/(a*D))
                    layer+=mobius(k//d)*mod*sum(abs(v)**2 for v in acc.values())
                assert layer>=-2e-10
                squared+=layer
            assert abs(direct-squared/D)<5e-9
            n+=1
    print('sampled positive Gram identities',n)


def finite():
    convolution()
    strata()
    rational()
    gram()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(490,'ExactShiftLevels')
