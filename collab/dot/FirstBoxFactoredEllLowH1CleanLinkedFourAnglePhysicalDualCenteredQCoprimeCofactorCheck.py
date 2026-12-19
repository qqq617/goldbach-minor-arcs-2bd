from fractions import Fraction as F
from math import gcd
from cmath import exp,pi

def us(n):
    return [j for j in range(n) if gcd(j,n)==1]

def E(a,n):
    return exp(2j*pi*((a%n)/n))

crt=0
for m in range(2,15):
    for u in range(2,16):
        if gcd(m,u)>1:
            continue
        d=m*u
        for q in us(m):
            qfiber=[a for a in us(d) if a%m==q]
            assert len(qfiber)==len(us(u))
            for z in [-11,-6,-1,1,6,11]:
                real=sum(E(z*pow(a,-1,d),d) for a in qfiber)/len(qfiber)
                c=sum(E(z*t,u) for t in us(u))/len(qfiber)
                expct=E(z*pow(u*q,-1,m),m)*c
                assert abs(real-expct)<1e-10
                crt+=1
def mu(n):
    s=1
    for p in range(2,n+1):
        if n%p:
            continue
        n//=p;s=-s
        if n%p==0:
            return 0
    return s
def cd(u,z):
    return sum(a*mu(u//a) for a in range(1,u+1) if u%a==0 and z%a==0)
cm=0
for U in range(1,30):
    L=range(U,2*U)
    for z in range(1,70):
        lhs=sum((F(abs(cd(u,z)),len(us(u))) for u in L),F(0))
        ph=max(F(u,len(us(u))) for u in L)
        rhs=3*ph*sum(z%a==0 for a in range(1,2*U))
        assert lhs<=rhs
        cm+=1
S,N,B,Fmin,Fstar,H=map(F,("0.300185","0.289950","0.289900","0.027340","0.1340","0.0085"))
Lmin,Kqmin=F(".14745"),F(".075155")
D=F(".2080")
assert D<Lmin+Kqmin
un=[5*S/4-B-N/2+D/4,H/2+S/2-Fstar/2-N/2+D/4]
assert max(un)==F("-.0056325")
D,beta=F(".2355"),F(".072")
co=[5*S/4-B-N/2-Fmin/4+D/4,
    H/2+S/2-Fstar/2-N/2-Fmin/4+D/4,
    S-B-N/2-Fmin/4+beta/4+D/2,
    5*S/8-B/2-Fstar/4-N/2-Fmin/4+beta/4+D/2]
assert max(co)==F("-.0055925")
print(crt,cm,un,co)
