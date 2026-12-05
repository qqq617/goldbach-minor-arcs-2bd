# Claude 051: checks for codex 125-129
import random, cmath, math
from math import gcd
random.seed(7)
# 125: reduced denominator of u/s - v/t (s,t squarefree) is divisible by st/(s,t)^2 and divides [s,t]
def sqfree(n): 
    return all(n%(p*p) for p in range(2,int(n**.5)+1))
bad=0
for _ in range(3000):
    s=random.choice([x for x in range(2,200) if sqfree(x)]); t=random.choice([x for x in range(2,200) if sqfree(x)])
    u=random.choice([x for x in range(1,s) if gcd(x,s)==1]); v=random.choice([x for x in range(1,t) if gcd(x,t)==1])
    num=u*t-v*s; den=s*t; g=gcd(num,den); q=den//g if num else 1
    d=gcd(s,t); m=s*t//d
    if num and (q%(s*t//d//d)!=0 or m%q!=0): bad+=1
print('125 denominator band check failures:',bad)
# 128 (4): odd-character projection (1/phi(Q)) sum_{chi odd} chi(m) conj chi(n) = (1[m=n]-1[m=-n])/2 (Q>2).
# Check: sum_n f(n)h(A-n) == -2 * sum_{g|A, Q=A/g>2} sum_{m,n units mod Q} f(gm)h(gn)*(1[m=n]-1[m=-n])/2 for f*h==0.
worst=0;tested=0
for A in range(8,400,2):
    f=[0.0]*(A+1);h=[0.0]*(A+1)
    for n in range(1,A):
        r=random.random()
        if r<.4: f[n]=random.gauss(0,1)
        elif r<.8: h[n]=random.gauss(0,1)
    f[A//2]=0.0;h[A//2]=0.0   # n=A/2 has Q=2, no odd characters; excluded as in 128
    direct=sum(f[n]*h[A-n] for n in range(1,A))
    tot=0.0
    for g in [d for d in range(1,A+1) if A%d==0]:
        Q=A//g
        if Q<=2: continue
        U=[m for m in range(1,Q) if gcd(m,Q)==1]
        for m in U:
            for n in U:
                w=(1 if m==n else 0)-(1 if (m+n)%Q==0 else 0)
                if w: tot+=-2*f[g*m]*h[g*n]*w/2
    tested+=1;worst=max(worst,abs(direct-tot))
print('128 (4) identity, tested A:',tested,' max error',worst)
# also check the odd-projection formula itself with explicit characters for prime Q
bad=0
for Q in [5,7,11,13]:
    gpr=next(x for x in range(2,Q) if all(pow(x,(Q-1)//r,Q)!=1 for r in range(2,Q) if (Q-1)%r==0 and all(r%s for s in range(2,r))))
    ind={pow(gpr,k,Q):k for k in range(Q-1)}
    for m in range(1,Q):
        for n in range(1,Q):
            s=sum(cmath.exp(2j*math.pi*j*(ind[m]-ind[n])/(Q-1)) for j in range(1,Q-1,2))/(Q-1)
            w=((1 if m==n else 0)-(1 if (m+n)%Q==0 else 0))/2
            if abs(s-w)>1e-9: bad+=1
print('odd projection formula failures:',bad)
from fractions import Fraction as Fr
# 125 constants
print('125 (3) factor 1/(1-2^-3/4)=%.4f, 1/(1-2^-1/2)=%.4f (both <4)'%(1/(1-2**-.75),1/(1-2**-.5)))
# 126 thresholds: left x=1/8 theta=9/16; right x=1/16-2d theta=17/32; eps<=1/128, d<min(1/2000,eps/30)
B,C,U,X,V=Fr(111,256),Fr(1,2),Fr(1,16),Fr(1,4),Fr(15,128)
okall=True
for eps in [Fr(1,128),Fr(1,1000),Fr(1,10**5)]:
    d=min(Fr(1,2000),eps/30)*Fr(99,100)
    for side,x,th in [('L',Fr(1,8),Fr(9,16)),('R',Fr(1,16)-2*d,Fr(17,32))]:
        y=(1-x)/2; D=th-eps
        r=(x-d,x+d);P=(y-4*d,y-3*d);Q=(y+d,y+7*d)
        c=[Q[1]<D, r[0]+P[0]>D, r[0]+Q[0]>D,                    # r,P,Q<D ; pairwise products >D
           1-Q[1]>D, 1-r[1]-P[1]>=Q[0] and 1-r[0]-P[0]<=Q[1]]    # comparison v>D ; Q auto in window
        if side=='L': c+= [r[0]>U, r[1]<=X, r[0]>V, P[0]+r[0]>X]
        else: c+= [r[1]<U, P[0]>B, Q[1]<C, 1-Q[1]>C]
        okall&=all(c)
print('126 all threshold inequalities hold:',okall)
# 127 exponents
print('127 full budget 1/2+1/2+1/16 =',Fr(1,2)+Fr(1,2)+Fr(1,16),'; order<=A^(7/16-d) cost 1/2+1/16+7/16 =',Fr(1,2)+Fr(1,16)+Fr(7,16))
print('127 (5): A^{1/2+1/16}*C =',Fr(1,2)+Fr(1,16)+Fr(1,2),' A^{1/2+1/16}*sqrtC =',Fr(1,2)+Fr(1,16)+Fr(1,4))
# 127 order count sanity: #{b prime in (B0,C0]: ord_b(m)<=T} vs T^2
def primes(n):
    s=bytearray([1])*(n+1);s[0]=s[1]=0
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]
PR=[p for p in primes(200000) if p>20000]
m=3*5*7*11
def order(m,b):
    k=1;x=m%b
    while x!=1: x=x*m%b;k+=1
    return k
ords=[order(m,b) for b in PR if m%b]
for T in [10,30,100,300]:
    print('  T=%d  #{b: ord<=T}=%d  T^2=%d'%(T,sum(o<=T for o in ords),T*T))
print('  sum 1/ord =%.3f  sqrt(C0)*log =%.1f'%(sum(1/o for o in ords),200000**.5*math.log(200000)))
# 128 exponents
print('128 Holder: 1/8+1/4+5/8 =',Fr(1,8)+Fr(1,4)+Fr(5,8),' 1/16+1/4 =',Fr(1,16)+Fr(1,4),' 1-1/8-5/16 =',1-Fr(1,8)-Fr(5,16))
# 129 exponents (Bettin-Chandee test)
Z,M,N=Fr(3,8),Fr(11,16),Fr(11,16)
t1=(Z+M+N)*Fr(7,20)+M/4+Fr(5,8); t2=(Z+M+N)*Fr(3,8)+(Z+M)/8+Fr(5,8)
print('129 BC exponents:',t1,t2,' budget',Fr(9,8),' H=m b1 b2/Y exp',Fr(1,8)+1-Fr(7,8), 'A Z/(MN) exp',1+Z-M-N)
# 129 (1) brute force
def inv(x,mod): return pow(x%mod,-1,mod) if mod>1 else 0
def sqf(n): return all(n%(p*p) for p in range(2,int(n**.5)+1))
def rad(n):
    r=1;p=2
    while p*p<=n:
        if n%p==0:
            r*=p
            while n%p==0: n//=p
        p+=1
    return r*(n if n>1 else 1)
SP=primes(3000)
tested=bad=0;cnt_l=cnt_r=0
random.seed(11)
while tested<4000:
    a1,a2=random.randint(1,60),random.randint(1,60)
    if a1==a2: continue
    j1,j2=random.choice([x for x in range(1,40) if sqf(x)]),random.choice([x for x in range(1,40) if sqf(x)])
    if gcd(a1,j1)>1 or gcd(a2,j2)>1: continue
    b1,b2=random.sample([p for p in SP if p>60],2)
    A=random.randint(10**4,10**6)
    if A%b1==0 or A%b2==0: continue
    r=gcd(j1,j2); mm=j1*j2//r; Delta=A*(a2-a1)
    if Delta%r: continue
    # solve a_i k = A mod j_i b_i
    sol=None; MOD=mm*b1*b2
    # CRT brute: k mod MOD
    # CRT: k = A*inv(a_i) mod j_i*b_i, combine (moduli may share r)
    k=None
    try:
        c1=A*inv(a1,j1*b1)%(j1*b1); c2=A*inv(a2,j2*b2)%(j2*b2)
    except ValueError: continue
    m1,m2=j1*b1,j2*b2; gg=gcd(m1,m2)
    if (c2-c1)%gg: continue
    tt=((c2-c1)//gg)*inv(m1//gg,m2//gg)%(m2//gg); k=(c1+m1*tt)%(m1*m2//gg)
    assert m1*m2//gg==MOD
    t=a1*j2//r; s=a2*j1//r
    l=1
    for p in range(2,t+1):
        if s%p==0:
            while t%(l*p)==0: l*=p
    Nn=(t//l)*b2; Mm=l*s*b1
    if gcd(Mm,Nn)!=1: continue
    w=(a2*k-A)//(j2*b2)   # e(hk/(m b1 b2)) = e(hA/(a2 m b1 b2)) * e(h w/(s b1))
    theta=Delta//r
    for h in (-13,1,7,29):
        lhs=Fr(h*w,s*b1)%1
        rhs=(Fr(h*theta*inv(Nn,Mm),Mm)-(Fr(h*A*inv(j1*b1*Nn,l),l) if l>1 else 0))%1
        if lhs!=rhs: bad+=1
    # also check l | a1 and rad(l) | a2
    if a1%l or a2%rad(l): bad+=1
    tested+=1; cnt_l+=l>1; cnt_r+=r>1
print('129 (1) brute force: samples',tested,'(l>1:',cnt_l,', r>1:',cnt_r,') failures',bad)
# 125 band large-sieve accounting (exponents of A, ignoring logs): #freq ~U^4, weights ~U^-2, sum |S|^2 <= (A+U^4)*A
print('125 large-sieve: weights*sqrt(#freq)*sqrt(A*A) exponent =',-2*U+2*U+1,'(i.e. A * L^{O(J)}: misses only by logs)')
