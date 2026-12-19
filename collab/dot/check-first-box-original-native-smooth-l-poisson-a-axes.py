"""Check native smooth-ell CRT projector and exact closed-frame powers."""
from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import gcd, pi

checks = 0
for u, pp, rr, g, B in product((11, 13), (3, 5), (7, 17), (-2, -1, 1, 2), (1, -1, 19)):
    c = u * pp * rr
    assert gcd(g * B, c) == 1
    roots = [exp(2j * pi * x/c) for x in range(c)]
    for v, mu in ((1,1),(u,-1),(pp,-1),(rr,-1),(u*pp,1),(u*rr,1),(pp*rr,1)):
        c0 = c // v
        for b in (-4, -1, 0, 2, 5):
            raw = sum(roots[(v*b*l+B*g*pow(u-g*l,-1,c))%c]
                      for l in range(c) if gcd(u-g*l,c)==1)
            projected = mu * sum(roots[v*((b*l+B*g*pow((u-g*l)*v,-1,c0))%c0)]
                                 for l in range(c0) if gcd(u-g*l,c0)==1)
            assert abs(raw-projected) < 1e-7
            checks += 1
assert checks == 3360

maxima={}
for n,d,j,pi_,po,ei,eo in product(*[(F(x),F(y)) for x,y in (
    (".259950",".260050"), (".199815",".200060"), ("0",".002620"),
    (".499950",".500000"), (".499950",".500000"),
    (".062450",".062500"), (".062450",".062500"),
)]):
    P=d+j; J=eo-j; R=po-d; S=J+R; I=ei-j+pi_-d
    H=P+I+S+n-1; K=H+I; FF=n-P; mult=max(0,FF+n-R)
    target=2*n+2*I+S
    def place(key,x):
        maxima[key]=max(maxima.get(key,-100),x)
    def calc(key, L, M, C, E, Knew, W):
        place(key+" diagonal",W+(L+M+E)/2+C+I-target)
        place(key+" volume",W+(L+M+E+Knew)/2+2*I-target)
    place("zero",2*H+P-n-S)
    place("uV Poisson cap",J-P)
    calc("p",2*n+R,0,n+R,2*H,K,0)
    calc("V",2*n+J,0,n+J,2*H,K,0)
    calc("u",n+S,0,S,2*H,K,0)
    calc("p/u",n+R,mult,R,H,K-n,n)
    calc("p/V",2*n,FF,n,H,K-R,R)
    place("V/u",H-R)
    calc("V/p",2*n,FF,n,2*H-J,K-J,J)
    place("u/V",H-n)
    calc("u/p",n+R,mult,R,2*H-J,K-J,J)
    calc("pV",2*n,FF,n,2*H,K,0)
    place("pV/u",H-S)
    calc("up",n+R,mult,R,2*H,K,0)
    place("up/V",H-n-J)
    place("H-u",H-n)
    place("H-V",H-R)
    place("FN-pV",FF+n-S)
    place("F-p",FF-J)
    place("F-V",FF-R)
    place("K-uV",K-n-R)
    place("p-H",J-H)
assert maxima["zero"]==F("-.052450")
assert maxima["uV Poisson cap"]==F("-.137315")
crit=("H-u","H-V","FN-pV","F-p","F-V","K-uV","p-H","uV Poisson cap")
assert all(maxima[x]<0 for x in crit)
assert max(y for x,y in maxima.items() if x not in crit)==F("-.0134475")
for x,y in maxima.items():
    print(x, float(y))
print(checks,"exact finite Fourier checks (numerically evaluated); 128 rational frame corners")
