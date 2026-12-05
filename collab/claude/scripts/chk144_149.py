# Claude 054: checks for codex 144-149
import random, math, cmath
from math import gcd
from fractions import Fraction as Fr
random.seed(9)
def mu(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def primroot(b): return next(g for g in range(2,b) if all(pow(g,(b-1)//q,b)!=1 for q in range(2,b) if (b-1)%q==0 and mu(q)!=0 and all(q%s for s in range(2,q))))
U,X=Fr(1,16),Fr(1,4)
# 144 exponents
print('144 per-omega',Fr(1,8)+Fr(7,8)*X,'; family',3*U+2*(Fr(1,2)+Fr(1,8)+Fr(7,8)*X),'; common part',3*U+2*(Fr(1,2)+X/2),'; poly 1+2U+X+M<=2-d with M=',Fr(5,8))
# 144 same-parity projection bound
bad=0
for b in [101,103,107,109,113,127]:
    g=primroot(b); ind={pow(g,k,b):k for k in range(b-1)}
    for _ in range(60):
        A=random.randint(10**4,10**6)
        if A%b==0: continue
        a=random.randint(1,b-1)
        for eps in (1,-1):
            # characters nu_j(x)=e(j ind(x)/(b-1)); parity nu(-1)=(-1)^j
            s=sum(cmath.exp(2j*math.pi*j*(ind[a%b]-ind[A%b])/(b-1)) for j in range(1,b-1) if (-1)**j==eps)
            bound=0.5*((A-a)%b==0)+0.5*((A+a)%b==0)+1/(b-1)
            if abs(s)/(b-1)>bound+1e-9: bad+=1
print('144 same-parity bound failures:',bad)
# 145 Gram matrix good prime and exponents of (4)
for p in [3,5,7,11]:
    A=4*random.randint(1,10**4)+2
    while A%p==0: A+=2
    ip=sum(cmath.exp(2j*math.pi*h*A/p) for h in range(1,p))/(p-1)
    print('145 p=%d <v0,vA>=%.4f expected %.4f ; min eig %.4f'%(p,ip.real,-1/(p-1),1-1/(p-1)))
eta,lam=Fr(1,1024),Fr(1,64)
terms={'endpoint':1-Fr(1,32),'g>Y':1+eta-lam,'d>Y':1-lam,'harmonic err':1+U+lam-(Fr(1,2)-Fr(1,32)),'period mean':1+2*eta+2*lam-U}
print('145 (4) terms vs 1-1/128 =',1-Fr(1,128),{k:(str(v),v<1-Fr(1,128)) for k,v in terms.items()})
# 146
xi=Fr(1,8)
print('146 FI level gap: 2(1-xi)/3-(1/2-xi) =',2*(1-xi)/3-(Fr(1,2)-xi),'= 1/6+xi/3:',Fr(1,6)+xi/3,'; finite-interval loss at Z=sqrt A: ZU/sqrt(MV)=A^',U)
# 147
print('147 116 diagonal swapped (1+p\'+omega)/2 =',(1+Fr(91,200)+Fr(3,5))/2)
# 148: sum of chars of exact order d at g^l equals c_d(l); and order counting
bad=0
for b in [31,37,41,61]:
    n=b-1
    for l in range(n):
        for d in [x for x in range(2,n+1) if n%x==0]:
            s=sum(cmath.exp(2j*math.pi*(n//d)*j*l/n) for j in range(1,d) if gcd(j,d)==1)
            cd=sum(cmath.exp(2j*math.pi*j*l/d) for j in range(1,d+1) if gcd(j,d)==1)
            if abs(s-cd)>1e-9: bad+=1
print('148 exact-order character sum = c_d(l) failures:',bad)
print('148 exponents: small order 11/16+2*(5/32)=',Fr(11,16)+2*Fr(5,32),'; orbit mean 11/16+1/4=',Fr(11,16)+Fr(1,4))
# 149 constants and T formula
D=Fr(1,10)
cp=0.01*math.log(.20/.12)*math.log(.55/.53); cm=0.01*math.log(.035/.033)*math.log(.039/.037)*math.log(.55/.53)
print('149 c_+=%.3e c_-=%.3e'%(cp,cm))
Nexp=1.0
print('149 checks (exponents rel N, A in [1.1N,1.3N]): U_A~%.4f, V_A~%.4f, B_A~%.4f, C_A~%.4f; r,s<U<rs: %s'%(1/16,15/128,111/256,.5,(0.035<1/16 and 0.039<1/16 and 0.066>1/16)))
bad=0
for _ in range(3000):
    Ucut=random.randint(3,60); n=random.randint(2,10**6)
    Dn=1;m=n;p=2;ps=[]
    while p<=Ucut:
        if m%p==0: Dn*=p;ps.append(p)
        while m%p==0: m//=p
        p+=1
    T=-sum(mu(d) for d in range(1,Ucut+1) if Dn%d==0)
    if Dn>Ucut:
        r=min(ps)
        alt=-sum(mu(d) for d in range(1,Ucut+1) if (Dn//r)%d==0 and d>Ucut/r)
        if T!=alt: bad+=1
    elif Dn==1 and T!=-1: bad+=1
    elif 1<Dn<=Ucut and T!=0: bad+=1
print('149 T_A short-interval formula failures:',bad)
