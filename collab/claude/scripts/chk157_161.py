# Claude 056: numerical checks for Codex 157-161
import math, random
from fractions import Fraction as F
from sympy import factorint, primerange, isprime, divisors, mobius
random.seed(1)
def mu(n): return int(mobius(n))
def T(c,U): return -sum(mu(d) for d in divisors(c) if d<=U)

print('== 157 (2) constants ==')
def mk(k): return sum(F(mu(j),j) for j in range(1,k+1))
print('m_1 =',mk(1),' m_5 =',mk(5),' 3log(6/5)m_5 =',3*math.log(6/5)*float(mk(5)),' -log(6/5)/10 =',-math.log(6/5)/10)
print('== 157 identity T(tm)=T(m)+1[t!|m] sum_{j|m,j<=k} mu(j) ==')
bad=0;cnt=0
for U in [200,350,500]:
    for t in primerange(int(U**0.5)+1,U):
        k=U//t
        for m in random.sample(range(1,3000),60):
            lhs=T(t*m,U); rhs=T(m,U)+((m%t!=0) and sum(mu(j) for j in divisors(m) if j<=k))
            cnt+=1; bad+= lhs!=rhs
print('cases',cnt,'bad',bad)
print('== 157 (3): 1/2+1/32+beta<1 iff beta<15/32:',F(1,2)+F(1,32)+F(15,32))
print('== 158 Ramanujan block inner product rho = c_{p^a}(A)/phi(p^a) ==')
def c(q,n): return sum(d*mu(q//d) for d in divisors(math.gcd(q,n)))
def phi(n):
    r=n
    for p in factorint(n): r=r//p*(p-1)
    return r
mx=0
for A in range(2,400,2):
    for q in [2,3,4,5,7,8,9,25,27,49]:
        rho=F(c(q,A),phi(q))
        if abs(rho)!=1: mx=max(mx,abs(rho))
        g=math.gcd(A,q); assert F(c(q,A),phi(q))==F(mu(q//g),phi(q//g))
print('max |rho| when |rho|!=1:',mx)
print('== 159 pointwise identities (small thresholds) ==')
# P(n)=f(n) for n=pv, p>Y, v<D ; Q(m)=G(m) ; s_Y G formula
A=10**6; U=6; X=40; D=300; Y=A//D; C=1000
def Pw(n):
    s=0.0
    for d in divisors(n):
        if d>D: continue
        for a in divisors(d):
            if U<a<=X: s+=T(a,U)*mu(d//a)*math.log(n/a)
    return s
def Qw(m):
    s=0.0
    for d in divisors(m):
        if d>D: continue
        for cc in divisors(d): s+=T(cc,U)*mu(d//cc)*math.log(m/cc)
    return s
def f(n,V=1):
    s=0.0
    for p in factorint(n):
        a=n//p
        if p>V and U<a<=X: s+=T(a,U)*math.log(p)
    return s
def G(m):
    return T(m,U)*sum(math.log(p) for p in factorint(m) if p>C)
e1=e2=0;k=0
for _ in range(300):
    p=random.choice(list(primerange(Y+1,Y+3000))); v=random.randint(1,D-1)
    n=p*v
    if n>=A: continue
    k+=1; e1=max(e1,abs(Pw(n)-f(n,V=X))); e2=max(e2,abs(Qw(n)-G(n)))
print('pairs',k,'max|P-f|',e1,'max|Q-G|',e2)
def sm(m,z): return max(factorint(m)) <= z if m>1 else True
e3=0
for m in random.sample(range(2,A),3000):
    lhs=(G(m) if sm(m,Y) else 0)
    # integral_C^Y s_z(m) dz/z = log(Y/max(C,P+)) if P+<=Y
    Pp=max(factorint(m)); integ= math.log(Y/max(C,Pp)) if Pp<=Y else 0
    rhs=T(m,U)*(math.log(Y)*sm(m,Y)-math.log(C)*sm(m,C)-integ)
    e3=max(e3,abs(lhs-rhs))
print('s_Y G formula max err',e3)
print('== 160 greedy grouping: b<=3 and characterization ==')
def greedy(u,i,y):
    ps=sorted([p for p,e in factorint(i).items() for _ in range(e)],reverse=True) if i>1 else []
    gs=[u]; rs=[1]
    for p in ps:
        if gs[-1]*p<=y: gs[-1]*=p; rs[-1]*=p
        else: gs.append(p); rs.append(p)
    return gs,rs
def Pp(n): return max(factorint(n)) if n>1 else 1
def Pm(n): return min(factorint(n)) if n>1 else 10**18
mb=0;badc=0;N=0
A=10**6; y=1200
for _ in range(4000):
    n=random.randint(A//50,A-1); 
    ds=[d for d in divisors(n) if d<=y]; u=random.choice(ds); i=n//u
    if Pp(i)>y: continue
    gs,rs=greedy(u,i,y); N+=1; mb=max(mb,len(gs))
    ok=all(g<=y for g in gs) and all(g>=2 for g in gs[1:])
    for j in range(len(gs)-1):
        ok&= Pm(rs[j])>=Pp(gs[j+1]) and gs[j]*Pp(gs[j+1])>y
    badc+= not ok
print('samples',N,'max groups',mb,'characterization failures',badc)
print('== 161 frontier ==')
def E(t,z,h): return -0.5+1.5*z+max(h/2,7*z/64)+max(0.25-z,0)+max(t-0.5,0)
def bound(W): return min(1-7*W/9,193/96-5*W/2,9/16)
def feas161(W,t):
    h=max(0.0,W+t-1); gmax=97/96-1.5*W
    gmax=min(gmax,2-3*W,11/12-4*W/3,31/32-11*W/8)
    for chi in [i/4000 for i in range(1,1000)]:
        if not (chi>max(1/16,h) and chi<gmax): continue
        Z1=max(0.25,2*chi)+1e-5
        if all(E(t,chi+(Z1-chi)*k/60,h)<0 for k in range(61)): return True
    return False
for W in [.57,.58,.59,.60,.61,.62]:
    lo,hi=0.43,0.5625
    for _ in range(30):
        mid=(lo+hi)/2
        if feas161(W,mid): lo=mid
        else: hi=mid
    print(W,'formula %.6f'%bound(W),'scan %.5f'%lo)
print('balanced example: E_t(.2494) at t=.561,h=.131 =',round(E(.561,.2494,.131),5))
print('Poisson tail (156 correction): lam=l, m0=C l -> (e/C)^{Cl}: exp(-C\' l), e.g. l=10,C=10:',(math.e*10/100)**100)
