# Claude 057: numerical checks for Codex 162-165
import math, random
from sympy import factorint, primerange, divisors, mobius, isprime
random.seed(7)
def mu(n): return int(mobius(n))
def T(c,U): return -sum(mu(d) for d in divisors(c) if d<=U)
def Lam(n):
    f=factorint(n)
    return math.log(list(f)[0]) if len(f)==1 else 0.0
print('== 162: (s-p)(s\'-p\') expansion and support ==')
def Psi(t,y): return sum(1 for i in range(1,t+1) if i==1 or max(factorint(i))<=y)
y=30
print('p_y(t)=1 for t<=y:',all(Psi(t,y)==t for t in range(1,y+1)), ' p_y(31)=',Psi(31,y)/31)
print('== 164 (1): H(pc)=sum_{ej|c,e<=U,ej>D0} mu(e)Lam(j) ==')
U=8; D0=60; C=400; A=C*C
def Qw(m):
    s=0.0
    for d in divisors(m):
        if d>D0: continue
        for c in divisors(d): s+=T(c,U)*mu(d//c)*math.log(m/c)
    return s
def G(m): return T(m,U)*sum(math.log(p) for p in factorint(m) if p>C)
err1=0;n1=0
ps=list(primerange(C+1,C+400))
for _ in range(400):
    p=random.choice(ps); c=random.randint(1,C-1); m=p*c
    lhs=G(m)-Qw(m)
    rhs=0.0
    for d in divisors(c):
        if d<=D0: continue
        for e in divisors(d):
            if e<=U: rhs+=mu(e)*Lam(d//e)
    err1=max(err1,abs(lhs-rhs)); n1+=1
print('cases',n1,'max err',err1)
print('== 164 (2): c=b r, b prime > J=D0/U ==')
J=D0/U; err2=0; n2=0; NZ=[0]
for _ in range(3000):
    c=random.randint(2,C-1); f=factorint(c)
    big=[b for b in f if b>J and f[b]==1]
    if not big: continue
    b=big[0]; r=c//b
    if any(q>J for q in factorint(r)) : continue
    # rhs (1) restricted to j=b (ignore higher powers j=q^h>J: check none)
    full=0.0
    for d in divisors(c):
        if d<=D0: continue
        for e in divisors(d):
            if e<=U: full+=mu(e)*Lam(d//e)
    two=math.log(b)*sum(mu(r//d) for d in divisors(r) if d<b*r/D0 and r//d<=U)
    hp=any(f[q]>=2 and q**2>J for q in f)
    if hp: continue
    err2=max(err2,abs(full-two)); n2+=1; NZ[0]+= abs(two)>1e-9
print('cases',n2,'max err',err2,'nonzero',NZ[0])
dl=1-(1+math.log(math.log(2)))/math.log(2)
print('delta=%.5f  exponent=%.5f'%(dl,-dl/2+max(.01,.005+.001*math.log(200))))
print('== 165: T(td)=-sum_{v|d,U/t<v<=U} mu(v) M_{U/v}(t) ==')
def M(H,t): return sum(mu(h) for h in divisors(t) if h<=H)
bad=0;n3=0
for U in [50,200,1000]:
    z=7
    for _ in range(1500):
        t=1
        for p in [2,3,5,7]:
            t*=p**random.choice([0,0,1,2])
        if t==1: continue
        d=random.randint(1,5000)
        if any(p<=z for p in factorint(d)) : continue
        lhs=T(t*d,U); rhs=-sum(mu(v)*M(U/v,t) for v in divisors(d) if U/t<v<=U)
        n3+=1; bad+= lhs!=rhs
print('cases',n3,'bad',bad)
print('== 163: interpolation P^rho(pt)=f(pt) for p>Y,t<D (small) ==')
U=6;X=40;D=300;A=10**6;Y=A//D;z=5
def rho(s): return s==1 or min(factorint(s))>z
def Prho(n):
    s=0.0
    for a in divisors(n):
        if U<a<=X and a<=D:
            q=n//a
            if rho(q): s+=T(a,U)*math.log(q)*sum(mu(j) for j in divisors(q) if j<=D/a)
    return s
def f(n):
    return sum(T(n//p,U)*math.log(p) for p in factorint(n) if U<n//p<=X and p>X)
e=0;k=0
for _ in range(300):
    p=random.choice(list(primerange(Y+1,Y+2000))); t=random.randint(1,D-1)
    if p*t>=A: continue
    k+=1; e=max(e,abs(Prho(p*t)-f(p*t)))
print('cases',k,'max err',e)
