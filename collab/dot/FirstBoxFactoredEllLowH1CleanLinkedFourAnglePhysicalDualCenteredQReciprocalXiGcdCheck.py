"""Exact outside-f AP length and enclosing exponents for ReciprocalXiGcd."""
from fractions import Fraction as F
from math import gcd

def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
def squarefree(n):
    return all(n%(p*p) for p in range(2,int(n**0.5)+1))
passed=0
for d in range(2,51):
    for xi in range(-2*d,2*d+1):
        if not xi:
            continue
        a=gcd(xi,d)
        for nu in (-7,-3,-1,1,2,5,8):
            c=gcd(nu,d//a)
            m=d//(a*c)
            for f in divisors(d):
                if not squarefree(f):
                    continue
                u=f//gcd(f,c*m)
                assert a%u==xi%u==0
                for K0 in (-2,-1,1,2):
                    cap=K0*f*abs(xi)
                    assert cap%(f*u)==0
                    for jmult in (11,13,17):
                        if gcd(jmult,f*u)>1:
                            continue
                        j=-3
                        C0=cap-jmult*j
                        rep=(-C0*pow(jmult,-1,f*u))%(f*u) if f*u>1 else 0
                        assert (j-rep)%(f*u)==0
                        passed+=1
S,K,L,B,N0,N1,F1,Fext,beta=map(F,
    ('.300185','.152735','.14745','.289900','.289950','.290050','.1340','.027340','.0010'))
bases=(S/2+K-B/2-F1/2-N0/4,
       S/2+K/2-B/2-N0/4,
       S-B-L/2+N1/4,
       S/2-B/2-F1/2-L/2+N1/4)
assert bases==tuple(map(F,('.018390','.0090225','.0090725','-.063070')))
for Ac,Uc,j,expected in [('.0980','.0605',F(0),('-.005610','-.0056025','-.0639275','-.135570')),
                          ('.0710','.0332',Fext/4,('-.005695','-.0056125','-.0505125','-.122155'))]:
    a,u=F(Ac),F(Uc)
    got=tuple(v-j+y for v,y in zip(bases,(beta/2-a/4,beta/2-u/4,beta/2-3*a/4,beta-3*a/4)))
    assert got==tuple(map(F,expected)) and max(got)<F('-.0054')
print('exact true fu divisor and AP tests:',passed)
