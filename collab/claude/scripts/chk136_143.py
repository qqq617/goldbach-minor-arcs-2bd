# Claude 053: checks for codex 136-143
import random, math, cmath, itertools
from math import gcd
from fractions import Fraction as Fr
random.seed(3)
def fac(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1;n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def mu(n):
    f=fac(n); return 0 if any(e>1 for e in f.values()) else (-1)**len(f)
def lam(n): return (-1)**sum(fac(n).values())
def Lam(n):
    f=fac(n); return math.log(list(f)[0]) if len(f)==1 else 0.0
# 136: g=(am,A-ar) equals d*l with d=(a,A), l=(m,A/d-(a/d)r) when (r,m,A)=1
bad=tot=0
for _ in range(50000):
    A=2*random.randint(1,5000); a=random.randint(1,300); m=random.randint(1,300); r=random.randint(0,m-1)
    if gcd(gcd(r,m),A)!=1: continue
    g=gcd(a*m,A-a*r); d=gcd(a,A); l=gcd(m,A//d-(a//d)*r)
    tot+=1; bad+= g!=d*l
    if l>1 and gcd(r,l)!=1: bad+=1
print('136 g=d*l and (r,l)=1: tested',tot,'failures',bad)
M=Fr(1,2)-Fr(1,8)
print('136 representative: m <= A^',M,'-delta ; eta<min(delta,1/32)')
# 138: beta, lambda*beta=Lambda, three cases
def beta(v): return sum(mu(i)*math.log(v//(i*i)) for i in range(1,int(v**.5)+1) if v%(i*i)==0)
bad=0
for n in range(1,4000):
    s=sum(lam(d)*beta(n//d) for d in range(1,n+1) if n%d==0)
    if abs(s-Lam(n))>1e-8: bad+=1
    f=fac(n); sq=[p for p,e in f.items() if e>=2]
    pred=math.log(n) if not sq else (2*math.log(sq[0]) if len(sq)==1 else 0.0)
    if abs(beta(n)-pred)>1e-8: bad+=1
print('138 lambda*beta=Lambda and beta cases (n<4000) failures:',bad)
# 140: local factors m_{p,I}
def cp(n,p): return p-1 if n%p==0 else -1
worst_good=worst_bad=0;single=True
for p in [2,3,5,7,11,13,17,19,23]:
    for Amod in range(p):
        for I in itertools.product([0,1],repeat=4):  # positions L1,R1,L2,R2
            k=I[0]+I[2]; l=I[1]+I[3]
            if k+l==0: continue
            m=sum(cp(n,p)**k*cp((Amod-n)%p,p)**l for n in range(p))/p/p**(k+l)
            if k+l==1 and abs(m)>1e-12: single=False
            if (k==2 and l==0) or (k==0 and l==2):
                if abs(m-(p-1)/p**2)>1e-12: single=False
                continue
            if k>=1 and l>=1:
                if Amod%p: worst_good=max(worst_good,abs(m)*p*p)
                else: worst_bad=max(worst_bad,abs(m)/(1/p+1/p**2))
print('140 single=0 and pure-side=(p-1)/p^2:',single,'; max |m|*p^2 (p∤A) =%.3f (<=3); max |m|/(1/p+1/p^2) (p|A) =%.3f (<=1)'%(worst_good,worst_bad))
# 141 exponents
def E(r,z,h): return -Fr(1,2)+Fr(3,2)*z+max(h/2,Fr(7,64)*z)+max(Fr(1,4)-z,0)+max(r-Fr(1,2),0)
w=Fr(3,5);t=Fr(111,200);h=w+t-1
print('141: omega',w,'t',t,'h',h,'E_omega(h)=',E(w,h,h),' E_t(1/5)=',E(t,Fr(1,5),h),' window from E_t=0 at z=',Fr(47,200),'check E_t(47/200)=',E(t,Fr(47,200),h))
subs=sorted(set(sum(c) for k in range(1,4) for c in itertools.combinations([Fr(12,200),Fr(8,200),Fr(91,200)],k)))
print('   subproducts (x200):',[int(s*200) for s in subs],' any in (31,47)/200:',any(Fr(31,200)<s<Fr(47,200) for s in subs))
print('   130 corner via 132 split e,d,w=(1/32,1/8,11/32): E_t(1/8)=',E(Fr(1,2),Fr(1,8),Fr(1,16)),' h-z=',Fr(1,16)-Fr(1,8))
# 142 local identity
bad=0
for p in [2,3,5,7,11,13]:
    for Am in range(p):
        for n in range(p):
            lhs=cp(n,p)*cp((Am-n)%p,p)
            rhs=(-1-cp(n,p)-cp((Am-n)%p,p)) if Am%p else (p-1+(p-2)*cp(n,p))
            bad+= lhs!=rhs
print('142 local identity failures:',bad)
print('142 case 1: A^{-1/8}*sqrt(A^{1/4-d})*A -> exponent',-Fr(1,8)+Fr(1,8)+1,'- d/2')
# 143 Gauss transform: sum_{h mod q}* chi(h) e(nh/q) = tau(chi_f) chi_f(r) conj(chi_f)(n) c_r(n) for chi induced by primitive chi_f, q=f r squarefree
def ramanujan(r,n): return sum(cmath.exp(2j*math.pi*h*n/r) for h in range(1,r+1) if gcd(h,r)==1).real
worst=0;cnt=0
for f in [3,5,7,11]:
    gpr=next(x for x in range(2,f) if len({pow(x,k,f) for k in range(f-1)})==f-1)
    ind={pow(gpr,k,f):k for k in range(f-1)}
    for j in range(1,f-1):  # nontrivial chars mod prime f are primitive
        chi=lambda x: 0 if x%f==0 else cmath.exp(2j*math.pi*j*ind[x%f]/(f-1))
        tau=sum(chi(x)*cmath.exp(2j*math.pi*x/f) for x in range(1,f))
        for r in [1,2,3,7,10,13]:
            if gcd(r,f)>1 or mu(r)==0: continue
            q=f*r
            for n in range(1,40):
                lhs=sum(chi(h)*cmath.exp(2j*math.pi*n*h/q) for h in range(1,q) if gcd(h,q)==1)
                rhs=tau*chi(r)*chi(n).conjugate()*ramanujan(r,n) if n%f else 0
                worst=max(worst,abs(lhs-rhs));cnt+=1
print('143 Gauss transform: tested',cnt,'max error %.2e'%worst)
print('143 deletion: |F|=U A^-d conductors * U^-1 -> energy A^-d; contribution exponent 1-d/2')
# 053 addition: reversed-117 window (h, z_max) as function of (omega,t); covered iff some subproduct of e,d,w lies in it
def zwin(om,t):
    h=om+t-1
    zs=[Fr(i,4000) for i in range(1,2000)]
    ok=[z for z in zs if z>h and E(t,z,h)<0]
    return (h, max(ok)) if ok else None
print('053 reversed-117 windows (h, z_max):')
for om in [Fr(9,16),Fr(19,32),Fr(5,8)]:
    for t in [Fr(111,256),Fr(15,32),Fr(1,2),Fr(17,32),Fr(9,16)]:
        wv=zwin(om,t)
        print('   omega=%s t=%s:'%(om,t), 'empty' if wv is None else '(%.4f, %.4f)'%(float(wv[0]),float(wv[1])))
