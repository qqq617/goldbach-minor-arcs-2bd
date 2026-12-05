# Claude 052: checks for codex 130-135
import random, cmath, math
from math import gcd
from fractions import Fraction as Fr
random.seed(5)
def mu(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            n//=p
            if n%p==0: return 0
            r=-r
        p+=1
    return -r if n>1 else r
def T(c,U): return -sum(mu(d) for d in range(1,U+1) if c%d==0)
# 130 exponents
h=Fr(1,38); zs=Fr(1,2)+h
e1=Fr(1,2)+Fr(7,20)*(1+2*h)+zs/4; e2=Fr(1,2)+Fr(3,8)*(1+2*h)+(h+zs)/8
print('130 at h=1/38, z*=1/2+h:',e1,e2,'| general 39/40+19h/20 =',Fr(39,40)+Fr(19,20)*h,' 15/16+h=',Fr(15,16)+h)
for (al,ta) in [(Fr(9,16),Fr(1,2)),(Fr(5,8),Fr(1,2))]:
    h=al+ta-1; zs=max(al,ta)
    print('   corner aP=A^%s, cQ=A^%s: BC exponents %.4f %.4f'%(al,ta,float(Fr(1,2)+Fr(7,20)*(1+2*h)+zs/4),float(Fr(1,2)+Fr(3,8)*(1+2*h)+(h+zs)/8)))
# 130 sign: theta - V_x on rough s>C : -(sum over P^i | s, P^i > D_x of log P); check on random s with small numbers
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1;n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
bad=0
for _ in range(20000):
    s=random.randint(50,10**5); Dx=random.randint(2,49); f=fac(s)
    theta=math.log(s) if len(f)==1 and list(f.values())[0]==1 else 0
    V=math.log(s)-sum(math.log(p) for p,e in f.items() for i in range(1,e+1) if p**i<=Dx)
    rhs=-sum(math.log(p) for p,e in f.items() for i in range(1,e+1) if p**i>Dx)
    if theta==0 and abs((theta-V)-rhs)>1e-9: bad+=1
    if theta and all(p>Dx for p in f) and abs(theta-V)>1e-9: bad+=1
print('130 theta-V_x identity failures:',bad)
# 131 (2): sum_{d|t,d>z,t/d<=C0} Lambda(d)T(t/d) = -sum_{ek=t,e<=U} mu(e)log k + sum_{edk=t,e<=U,d<=z} mu(e)Lambda(d) + sum_{edk=t,e<=U,d>z,ek>C0} mu(e)Lambda(d)
def Lam(n):
    f=fac(n); return math.log(list(f)[0]) if len(f)==1 else 0.0
bad=0
for _ in range(3000):
    t=random.randint(2,3000); U=random.randint(1,12); z=random.randint(2,30); C0=random.randint(2,200)
    divs=[d for d in range(1,t+1) if t%d==0]
    lhs=sum(Lam(d)*T(t//d,U) for d in divs if d>z and t//d<=C0)
    r1=-sum(mu(e)*math.log(t//e) for e in divs if e<=U)
    r2=sum(mu(e)*Lam(d) for e in divs if e<=U for d in divs if (t//e)%d==0 and d<=z)
    r3=sum(mu(e)*Lam(d) for e in divs if e<=U for d in divs if (t//e)%d==0 and d>z and t//d<=C0*0+10**9 and (t//d)>C0)
    if abs(lhs-(r1+r2+r3))>1e-8: bad+=1
print('131 (2) convolution identity failures (t>C0 assumed in r3 via ek=t/d>C0):',bad)
# 131/132 exponents
print('131: (aP)^{3/2}U<=A  => aP<=A^',Fr(2,3)*(1-Fr(1,16)),'; at aP=A^{9/16}: ed<=A^',1-Fr(3,2)*Fr(9,16),', d<=A^',1-Fr(3,2)*Fr(9,16)-Fr(1,16))
print('132: H at aP=A^{9/16},e=U: H=A^',(1-Fr(3,2)*Fr(9,16)-Fr(1,16))/2,'-delta/4 ; k<=A^',1-Fr(111,256),'; excess over 1/2:',1-Fr(111,256)-Fr(1,2))
# 132 two-factor claim: for squarefree rough composite s, theta-V_H = -sum_{d|s,d>H} log d * M_H(s/d), and M_H(s/d)=0 if 1<s/d<=H
def MH(w,H): return sum(mu(j) for j in range(1,int(H)+1) if w%j==0)
bad=nz=0
for s in range(2,6000):
    f=fac(s)
    if any(e>1 for e in f.values()) or len(f)<2: continue
    for H in (3,5,7.5,11,20,40):
        V=MH(s,H)*(math.log(s)-sum(math.log(p) for p in f if p<=H))
        rhs=-sum(math.log(d)*MH(s//d,H) for d in f if d>H)
        if abs(-V-rhs)>1e-9: bad+=1
        for d in f:
            if d>H and 1<s//d<=H and MH(s//d,H)!=0: bad+=1
        nz+= abs(rhs)>1e-9
print('132 two-long-factor identity failures:',bad,' nonzero cases:',nz)
# 134 (3): exact fourth moment and multiplicity
def inv(x,m): return pow(x%m,-1,m)
worst=0
for b in [101,103,107,109,113]:
    A=random.randint(10**5,10**6)
    if A%b==0: continue
    xs=list(range(10,26))  # 4D<b
    c={x:complex(random.gauss(0,1),random.gauss(0,1)) for x in xs}
    psi={x:A*inv(x,b)%b for x in xs}
    # count weighted solutions x1+x2=x3+x4, psi sums equal mod b
    tot=0
    for x1 in xs:
        for x2 in xs:
            for x3 in xs:
                x4=x1+x2-x3
                if x4 in c and (psi[x1]+psi[x2]-psi[x3]-psi[x4])%b==0:
                    tot+=c[x1]*c[x2]*(c[x3]*c[x4]).conjugate()
    s2=sum(abs(v)**2 for v in c.values()); s4=sum(abs(v)**4 for v in c.values())
    worst=max(worst,abs(tot-(2*s2*s2-s4)))
print('134 (3) exact fourth moment max error:',worst)
bad=0
for q1 in [1009,2003,4001]:
    for B2,H in [(40,30),(60,50)]:
        P2=[p for p in range(B2,2*B2) if all(p%r for r in range(2,int(p**.5)+1)) and p!=q1]
        cnt={}
        for b2 in P2:
            for h in range(-H,H+1):
                if h: K=h*inv(b2,q1)%q1; cnt[K]=cnt.get(K,0)+1
        if max(cnt.values())>1+8*B2*H/q1: bad+=1
print('134 multiplicity bound failures:',bad)
print('134 budget: (1) D^{3/2} vs D^2 saving A^',Fr(1,16),'; 181/128-9/8=',Fr(181,128)-Fr(9,8),' minus 1/16 =',Fr(181,128)-Fr(9,8)-Fr(1,16),'; per (e1,e2) B1B2D=A^',1+Fr(1,8),' times U^2 =A^',1+Fr(1,8)+Fr(1,8))
# 135: g(v/s) for s=pr from the merged sieve G(k)=T(A-a1 k)T(A-a2 k)
bad=0;checked=0
for _ in range(12):
    U=random.choice([10,12,14]); ps=[p for p in range(U//2+1,U+1) if all(p%r for r in range(2,p))]
    if len(ps)<2: continue
    p,r=random.sample(ps,2); s=p*r
    while True:
        A=random.randint(10**3,10**4)*2; a1,a2=random.sample(range(2,40),2)
        if all(A*a1*a2*(a1-a2)%x for x in (p,r)): break
    N=1
    for d in range(1,U+1):
        if mu(d): N=N*d//gcd(N,d)
    N=N  # full period
    G=[T(A-a1*k,U)*T(A-a2*k,U) for k in range(N)]
    z1=next(k for k in range(s) if (A-a1*k)%p==0 and (A-a2*k)%r==0)
    z2=next(k for k in range(s) if (A-a1*k)%r==0 and (A-a2*k)%p==0)
    for v in range(1,s):
        if gcd(v,s)>1: continue
        g=sum(G[k]*cmath.exp(-2j*math.pi*k*v/s) for k in range(N))/N
        pred=(cmath.exp(-2j*math.pi*v*z1/s)+cmath.exp(-2j*math.pi*v*z2/s))/s
        checked+=1
        if abs(g-pred)>1e-9: bad+=1
print('135 g(v/s) two-row formula: checked',checked,' failures',bad)
# 133 local mean bound: |E e_p(h n(k))| <= 6/p when p not | [a,c]
bad=0
for p in [3,5,7,11,13]:
    for _ in range(200):
        a,c=random.randint(1,50),random.randint(1,50)
        if (a*c)%p==0: continue
        A=random.randint(100,10**4)*2; g=gcd(a,c)
        if A%g: continue
        a_,c_=a//g,c//g
        # p0,b0 integer solution of a p + c b = A
        sol=None
        for p0 in range(0,c_*5+1):
            if (A-a*p0)%c==0: sol=(p0,(A-a*p0)//c);break
        if sol is None: continue
        p0,b0=sol
        ks=[k for k in range(p) if ((p0+c_*k)*(b0-a_*k))%p]
        if not ks: continue
        for h in range(1,p):
            E=sum(cmath.exp(2j*math.pi*h*a*(p0+c_*k)/p) for k in ks)/len(ks)
            if abs(E)>6/p+1e-12: bad+=1
print('133 local mean <= 6/p failures:',bad)
