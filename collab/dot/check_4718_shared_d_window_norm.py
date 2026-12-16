"""Finite CRT phase and exact independent-corner checks for the d-Fourier endpoint norm."""
from fractions import Fraction as F
from math import gcd
from random import Random
from itertools import product

rng=Random(47_18)
matches=0
for d,s,t,u,up,A in [(19,3*17,11*13,23,29,2),
                       (23,5*31,7*17,29,37,11)]:
    Q=s*t
    dq=d*Q
    inv=lambda a,m:pow(a,-1,m)
    def crt(q,v):
        return (q+Q*((v-q)*inv(Q,d)%d))%dq
    for _ in range(2000):
        x,k,l=(rng.randrange(0,Q),rng.randrange(d),rng.randrange(d))
        if gcd(x,Q)!=1: continue
        n,m=rng.randrange(-100,100),rng.randrange(-100,100)
        Y=crt(A*inv(u*x,Q)%Q,A*(k+l)*inv(u,d)%d)
        Yp=crt(A*inv(up*x,Q)%Q,A*l*inv(up,d)%d)
        eq=A*(n*inv(u,Q)-m*inv(up,Q))*inv(d*x,Q)
        ed=A*(n*(k+l)*inv(u,d)-m*l*inv(up,d))*inv(Q,d)
        assert (n*Y-m*Yp-d*eq-Q*ed)%dq==0
        assert (u*Y-up*Yp)%Q==0
        assert (A*inv(u,Q)*inv(Y,Q)-x)%Q==0
        for S in (s,t):
            cent=lambda a,q:(a+q//2)%q-q//2
            y,yp=cent(Y,d*S),cent(Yp,d*S)
            assert (u*y-up*yp)%S==0
            a,ap=cent(Y,d),cent(Yp,d)
            i=(y-a)//d
            ip=(yp-ap)//d
            assert (u*i-up*ip+(u*a-up*ap)*inv(d,S))%S==0
        matches+=1
print("exact endpoint CRT phases",matches)

corners=[]
for y,pi,eta,d,j in product(*[[F(a),F(b)] for a,b in
    [(".266975",".267177"),(".498325",".498527"),(".061649",".061851"),
     (".211499",".215501"),("0",".001965")]]):
    s=pi+eta-d-j
    h=y+s+pi+eta-1
    h0=h-F(".005")
    f=y-d-j
    B=s-h0
    mu=max(F(0),2*B-s)
    corners.append({
        "extra bound factor":2*y-2*s+4*mu,
        "Gram budget remains open":2*y+4*h+4*mu,
        "hats lattice inflation":mu,
        "B below both left primes":B-y,
        "d below K":-f-s,
    })
for k in corners[0]:
    a,b=min(c[k] for c in corners),max(c[k] for c in corners)
    print(k,a,b,f"[{float(a):.9f},{float(b):.9f}]")
assert max(c["extra bound factor"] for c in corners)==F("-.096690")
assert max(c["Gram budget remains open"] for c in corners)==F("1.266154")
assert max(c["B below both left primes"] for c in corners)<0

