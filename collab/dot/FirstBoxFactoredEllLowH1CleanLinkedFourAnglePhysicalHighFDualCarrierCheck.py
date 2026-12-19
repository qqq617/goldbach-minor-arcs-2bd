from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, cos, sin, tau

primes=(5,7,11)
roots=(2,3,2)
P=prod(primes)
q=13
parts=(((0,),(1,),(2,)),((0,1),(2,)),((0,2),(1,)),((1,2),(0,)),((0,1,2),))
cnt=Counter()
logs=[{pow(g,i,p):i for i in range(p-1)} for p,g in zip(primes,roots)]
assert all(len(tab)==p-1 for tab,p in zip(logs,primes))
chars=list(product(*(range(1,p-1) for p in primes)))
def ch(x,I,cc):
    if any(x%primes[i]==0 for i in I): return 0j
    theta=tau*sum(F(cc[i]*logs[i][x%primes[i]],primes[i]-1) for i in I)
    return complex(cos(theta),sin(theta))
def gauss(I,cc,bar=False):
    M=prod(primes[i] for i in I)
    ans=0j
    for x in range(M):
        z=ch(x,I,cc)
        th=tau*x/M
        ans+=(z.conjugate() if bar else z)*complex(cos(th),sin(th))
    return ans
full=(0,1,2)
for cc in chars:
    g=gauss(full,cc)
    for ix, pi in enumerate(parts):
        rhs=1+0j
        for I in pi:
            M=prod(primes[i] for i in I)
            a=gauss(I,cc); b=gauss(I,cc,True)
            assert abs(a*b-ch(-1,I,cc)*M)<1e-8
            rhs*=ch(P//M,I,cc)*a
            cnt['paired_gauss']+=1
        assert abs(g-rhs)<1e-8
        cnt['crt_gauss']+=1

for pi in parts:
    Ms=[prod(primes[i] for i in I) for I in pi]
    for js in product((-9,-3,-1,0,1,4,8),repeat=len(pi)):
        R=sum((P//M)*j for M,j in zip(Ms,js))
        for c,x,h in product((1,2,3,4),(-13,-6,-1,1,2,7),(-29,-2,-1,0,1,3,22)):
            D=c*x*h
            lhs=F(1)
            for I,M,j in zip(pi,Ms,js):
                for i in I:
                    p=primes[i]; a=q*(P//M)*j
                    if gcd(a*D,p)>1: lhs=F(0)
                    else: lhs*=int((a-D)%p==0)-F(1,p-1)
            expected=prod(int((q*R-D)%p==0)-F(1,p-1) for p in primes) if gcd(R*D,P)==1 else F(0)
            assert lhs==expected
            cnt['common_signed_centers']+=1
        if gcd(R,P)>1: continue
        for k,x in product(range(-4,5),(-2,-1,1,2)):
            C=q*R+k*P
            assert C and gcd(C,P)==1
            if C%x: continue
            h=C//x
            assert h and (k==0)==(h%q==0)
            cnt['nonzero_selected_carriers']+=1

# Divisor recovery in genuine complete nu after f fixed, and exact endpoint.
A,Z=2,3
for a,c,t,x in product(range(1,8),range(1,10),range(1,12),(-19,-2,-1,1,4,17)):
    f=a*c; d=f*t
    if gcd(d,A*Z*q*P)>1: continue
    residue=(A*x*pow(Z*q*P,-1,f))%f if f>1 else 0
    for y in range(-16,17):
        n=Z*q*P*y-A*x
        assert n!=0
        assert (n%f==0)==(y%f==residue)
        assert (n%d==0)==(y%f==residue and n%f==0 and n//f%t==0)
        cnt['left_divisors']+=1

corner=(F('.300185')+2*F('.562500')-1-F('.289900')-F('.147000'))/2
assert corner==F('-.0058575') and corner<F('-.0054')
assert F('.1601')>F('.1470')+F('.0130')
print(dict(cnt), 'exact linear margin',corner)
