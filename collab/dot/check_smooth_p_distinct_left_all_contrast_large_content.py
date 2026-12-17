"""Finite checks for the simultaneous distinct-left high-content count."""
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd

def e(x, n):
    return exp(2j * pi * (x % n) / n)

def inv(x, n):
    return pow(x, -1, n) if n > 1 else 0

def kl(p, a, b):
    return sum(e(a*x+b*inv(x,p),p) for x in range(1,p))

hits = 0
divisor_reductions = 0
for u,ell,d,dp in [(47,2,19,23), (19,2,11,23), (11,2,19,23), (59,6,17,23)]:
    assert (u-d)%ell == (u-dp)%ell == 0
    g,gp = (u-d)//ell,(u-dp)//ell
    h = gp-g
    assert g and gp and h
    D = d*dp
    for r,rp in product([61,67,71], repeat=2):
        if r == rp:
            continue
        c = u*r*rp
        B = g*dp*rp-gp*d*r
        assert gcd(B,D)==1
        for p in range(6,110):
            if gcd(p,c)>1:
                continue
            b = gcd(p,B)
            v = gcd(b,gcd(g,gp))
            m = b//v
            g1,g2 = g//v,gp//v
            assert gcd(g1*g2,m)==1
            assert (rp*g1*dp-r*g2*d)%m==0
            assert (rp-inv(g1*dp,m)*g2*d*r)%m==0
            divisor_reductions += 1
            for A,j in product([2,23,37,61*67],[-2,0,1]):
                w = (A*B*inv(D*p,c))%c+j*c
                n = (D*p*w-A*B)//c
                assert (D*p*w-A*B)%c==0 and n%b==0
                n1=n//b
                assert (b*n1*r-A*h)%d==0
                assert (b*n1*rp-A*h)%dp==0
                assert A*(B//b)+c*n1 == D*(p//b)*w
                if not w:
                    assert A%r==A%rp==0
                hits += 1

fourier_checks = 0
rank_zero_checks = 0
for d,dp in [(5,7),(7,11)]:
    for m in [1,2,3,4,8,9,13,18]:
        if gcd(m,d*dp)>1:
            continue
        for g1,g2 in [(1,1),(1,-1),(3,2),(-2,-3)]:
            if gcd(g1*g2,m)>1:
                continue
            lam = (g2*d*inv(g1*dp,m))%m
            for eta,etap in product(range(-3,4),repeat=2):
                # These two integers arise from the exact a-sum after CRT.
                lock1 = eta*inv(d,m)+etap*lam*inv(dp,m)
                lock2 = g1*dp*dp*eta+g2*d*d*etap
                assert (lock1%m==0)==(lock2%m==0)
            for nu in [-2,0,1,2]:
                b,h,A=2,1,2
                M1=nu*A*h*inv(b*dp,d)
                M2=nu*A*h*inv(b*d,dp)
                q1,q2=m*d,m*dp
                # Independent, not necessarily symmetric real coefficient arrays.
                f1=[((13*x+7)%31)/31 for x in range(q1)]
                f2=[((19*x+5)%37)/37 for x in range(q2)]
                fd1=[sum(y*e(-j*x,q1) for x,y in enumerate(f1)) for j in range(q1)]
                fd2=[sum(y*e(-j*x,q2) for x,y in enumerate(f2)) for j in range(q2)]
                direct=sum(x*y*e(M1*inv(i,d),d)*e(M2*inv(j,dp),dp)
                           for i,x in enumerate(f1) if i%d
                           for j,y in enumerate(f2) if j%dp
                           if (j-lam*i)%m==0)
                transformed=0
                for eta,etap in product(range(q1),range(q2)):
                    if (g1*dp*dp*eta+g2*d*d*etap)%m==0:
                        transformed+=fd1[eta]*fd2[etap]*kl(d,eta*inv(m,d),M1)*kl(dp,etap*inv(m,dp),M2)
                transformed*=m/(q1*q2)
                assert abs(direct-transformed)<1e-7, (direct,transformed)
                if nu:
                    assert abs(kl(d,0,M1)+1)<1e-10
                    assert abs(kl(dp,0,M2)+1)<1e-10
                    rank_zero_checks+=1
                fourier_checks+=1

# Check the integer rank-zero argument over signed effective primitive slots.
rank_tests=0
for d,dp,g1,g2 in [(5,7,1,1),(5,7,-2,3),(7,11,3,-2),(13,17,-3,-5)]:
    for eta in range(-(d*d-1),d*d):
        z=-g1*dp*dp*eta
        den=g2*d*d
        if z%den==0:
            etap=z//den
            if abs(etap)<dp*dp:
                assert eta==etap==0
                rank_tests+=1

corner=[]
for z,s,q in product(
    map(Q,['.28995','.29005']),
    map(Q,['.29989','.300185']),
    map(Q,['.5624','.5625'])):
    h=z+s+q-1
    p=q-s
    f=z-p
    corner.append((h-Q('.1531'),2*h+z-2*s,
                   2*h-s-p-f,h-p-f,2*h-2*s))
worst=tuple(max(row[j] for row in corner) for j in range(5))
assert worst[0]==Q('-.000365')
assert worst[1]==Q('-.004850')
assert all(x<0 for x in worst)
print(f"{hits} actual lift identities, {divisor_reductions} reduced-content gates, "
      f"{fourier_checks} two-AP Fourier identities, {rank_zero_checks} active zero pairs, "
      f"{rank_tests} exact rank-zero tests")
print("corner bounds:",*[str(x) for x in worst])
