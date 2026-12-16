"""Original Poisson signs, exact collision IE, and independent rational corners."""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random

count=0
for u,r,v,p in ((19,5*7,11,13),(23,5*7,13,3),(7,11*13,17,5)):
    c=u*r
    s=v*p
    assert gcd(s,c)==1
    for X in (1,u+2,r+1,c-2):
        assert X%u
        for rate,shift in ((1.37,.18),(2.62,-.31)):
            def psi(t):
                return exp(-pi*(t/rate)**2+2j*pi*shift*t)
            def hat(t):
                return rate*exp(-pi*(rate*(t-shift))**2)
            for t in (s,v,p,1):
                lhs=sum(psi(a/t)*exp(2j*pi*((a*X*pow(t,-1,c))%c)/c)
                        for a in range(-13*t,13*t+1))
                rhs=t*sum(hat(-n/c) for k in range(-13,14)
                          if (n:=X+c*k)%t==0)
                assert abs(lhs-rhs)<1e-10,(u,r,s,X,t,lhs,rhs)
                count+=1
            raw=sum(psi(a/s)*exp(2j*pi*((a*X*pow(s,-1,c))%c)/c)
                     for a in range(-13*s,13*s+1) if gcd(a,s)==1)
            opened=sum(hat(-n/c)*(v*(n%v==0)-1)*(p*(n%p==0)-1)
                       for k in range(-13,14) for n in (X+c*k,))
            assert abs(raw-opened)<1e-10
            count+=1
print("Poisson checks (four APs and both own exclusions)",count)

# Markov submeasure on the 4 coordinates, including full averaging and identity.
for v,p in ((3,5),(5,7)):
    r=v*p
    for v_average,p_average in product((False,True),repeat=2):
        def step(y,z):
            w=F(1)
            for q,on in ((v,v_average),(p,p_average)):
                w*=F(1,q) if on else int(y%q==z%q)
            return w
        for y in range(r):
            assert sum(step(y,z) for z in range(r))==1
            assert sum(step(z,y) for z in range(r))==1
            assert 0<=step(y,y)<=1
        # One realized integer fixes exactly two congruence coordinates.
        for n in range(-50,51):
            assert sum(step(y,z) for y,z in product(range(r),repeat=2)
                       if n%r==y and n%r==z)==step(n%r,n%r)
print("complete Markov margins, diagonal and fixed-n submeasure exact")

edges=list(combinations(range(4),2))
for ns in product(range(5),repeat=4):
    eq=[e for e in edges if ns[e[0]]==ns[e[1]]]
    coeff=sum((-1)**k for k in range(len(eq)+1) for _ in combinations(eq,k))
    assert coeff==(len(set(ns))==4)
    for es in combinations(eq,2):
        leaders=list(range(4))
        def find(i):
            while leaders[i]!=i: i=leaders[i]
            return i
        for a,b in es: leaders[find(a)]=find(b)
        assert len(set(map(find,range(4))))<=2
rng=Random(471818)
quads=list(combinations(range(11),4))
for _ in range(5000):
    lhs=list(rng.choice(quads)); rhs=list(rng.choice(quads))
    rng.shuffle(lhs);rng.shuffle(rhs)
    eq=[(i,j) for i,j in product(range(4),repeat=2) if lhs[i]==rhs[j]]
    assert len({i for i,j in eq})==len({j for i,j in eq})==len(eq)
    assert sum((-1)**k for k in range(len(eq)+1) for _ in combinations(eq,k))==(not eq)

# Worst corner of actual three normalized costs, and H<<S, K<<V.
rows=[]
for y,pi,eta,d,j in product(*[list(map(F,a.split())) for a in
   [".266975 .267177",".498325 .498527",".061649 .061851",
    ".211499 .215501","0 .001965"]]):
    q=pi+eta; ell=d+j; sig=q-ell; rho=eta-j
    v=sig-rho; h=y+sig+q-1; f=y-ell; m=2*h-sig
    rows.append((2*m-f,2*m-f/2,m-f,h-sig,sig-h-v))
    assert all(z<=9*sig+2*h for z in
       (9*sig+2*h,8*sig+3*h,F(15,2)*sig+F(7,2)*h,7*sig+4*h))
z=list(map(max,zip(*rows)))
assert z==list(map(F,["-.047700","-.019861","-.051689","-.172445","-.109773"]))
print("intra/inter integer IE exact, and independent exponent gates",list(map(float,z)))
