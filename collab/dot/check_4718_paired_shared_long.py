"""Exact arithmetic checks for the shared-long paired and large-divisor Gram bounds."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from random import Random

rng = Random(47_18_77)
congruences = switched = 0
# Both long primes 17,19 and short 5 shared. Different short-exclusive
# p=3,7; allow the common short to switch its long partner.
for d,A,first,second in [
    (13,29,(17*5,19*3),(17*5,19*7)),
    (13,29,(17*5,19*3),(19*5,17*7)),
]:
    Q,P=first[0]*first[1],second[0]*second[1]
    q,p=d*Q,d*P
    L=lcm(q,p)
    a,b=L//q,L//p
    common_longs=17*19
    vstar=19
    assert gcd(q//common_longs,common_longs)==1
    assert gcd(p//common_longs,common_longs)==1
    for trial in range(3000):
        x,xp=rng.randrange(1,q),rng.randrange(1,p)
        if gcd(x,q)!=1 or gcd(xp,p)!=1: continue
        Y,Yp=A*pow(x,-1,q)%q,A*pow(xp,-1,p)%p
        j=(b*xp-a*x)%L
        c,cprime=x*pow(q//common_longs,-1,common_longs)%common_longs,xp*pow(p//common_longs,-1,common_longs)%common_longs
        assert (j%common_longs==0)==(c==cprime)
        b_full=d*common_longs
        assert gcd(q//b_full,b_full)==gcd(p//b_full,b_full)==1
        assert (j%b_full==0)==((x*pow(q//b_full,-1,b_full)-xp*pow(p//b_full,-1,b_full))%b_full==0)
        assert (j*Y*Yp+A*(a*Yp-b*Y))%(d*gcd(Q,P))==0
        lhs=(j*Y+A*a)*(j*Yp-A*b)%vstar
        assert lhs==(-A*A*a*b)%vstar and lhs != 0
        congruences+=1
        if vstar in (19,) and second[0]==19*5:
            # First column t's exclusive p=3 class is fixed by j;
            # second column slot on v* pairs it with the shared p=5,
            # whose class is already fixed by the first column's s.
            ynext=A*pow((pow(b,-1,d*first[0])*(a*x+j))%(d*first[0]),-1,d*first[0])%(d*first[0])
            assert (Yp-ynext)%(d*5)==0
            assert (j*Y+A*a)%(3)==0
            switched+=1
print("CRT edge cases",congruences,"switched long mates",switched)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    h=y+s+pi+eta-1
    h0=h-F(".005")
    f=y-d-j
    rho=eta-j
    v=s-rho
    B=s-h0
    T=y+s-f
    severe=y+f/2-3*h0/2-rho/2
    n_b=max(0,y+3*s-f-4*v)
    corners.append({
        "one long, no full slot":y-2*h0,
        "one long, full slot":y+f/2-2*h0,
        "two long, no shorts":y-3*h0/2-rho/2,
        "two long, one short nondegenerate":severe+max(-h0/3,h0-v),
        "two long, one short degenerate":severe+(h0-f-v)/2,
        "whole Gram two long high divisor": f+4*h-2*h0-s-v+n_b/2,
        "T below V^2": T-2*v,
        "zero-case extra cost": 2*h0-y-s+(h0-f),
        "zero diff relative in severe degenerate":rho-T+v,
        "B below V": B-v,
        "R below B":rho-B,
        "H_0 below V":h0-v,
        "R below H_0":rho-h0,
        "V below T/N":v-(T-y),
    })
for k in corners[0]:
    m=max(c[k] for c in corners)
    assert m<0,(k,m)
    print(k,m,f"{float(m):.9f}")
assert max(c["whole Gram two long high divisor"] for c in corners)==F(-162349,10**6)
assert max(c["T below V^2"] for c in corners)==F(-5472,10**6)

