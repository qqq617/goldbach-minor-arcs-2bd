# Claude 050: checks for codex 121-124 + updated atlas
import math, itertools, random
from math import gcd
# 121 spectral reduction at t=9/16
f=lambda x,p,t: -.5+1.5*x+max((x+p+t-1)/2,7*x/64)+max(.25-x,0)+max(t-.5,0)
print('121 item1 (x=3/16,p=7/16,t=9/16):',round(f(3/16,7/16,9/16),6),' item2 (2x+p=13/16):',round(max(f(x,13/16-2*x,9/16) for x in [1/16+i/400 for i in range(76)] if 13/16-2*x>.5-x),6))
print('121 sqrt error 3(10/16)/2+1/16 =',3*(10/16)/2+1/16)
# 121 local density: forbids l|b (1/l) and l|v ((l-1)/l^2) disjoint -> product (1-1/l)^2
print('121 density identity ok:',all(abs((1-1/l-(l-1)/l**2)-(1-1/l)**2)<1e-15 for l in (3,5,7,11,101)))
# 123 nu_r by brute force on lines a'p+c'b=S
def nu(ap,cp,S,r):
    # find integer solution then step (c',-a')
    for p0 in range(0,abs(cp)*r+r+50):
        if (S-ap*p0)%cp==0: b0=(S-ap*p0)//cp; break
    return sum(1 for lam in range(r) if ((p0+cp*lam)*(b0-ap*lam))%r==0)
bad=0
for ap,cp,S in [(3,5,30),(7,4,44),(9,10,90),(5,6,77),(11,2,46),(15,7,98)]:
    if gcd(ap,cp)!=1: continue
    for r in (2,3,5,7,11):
        pred = r if (S%r==0 and (ap*cp)%r==0) else (1 if (ap*cp*S)%r==0 else 2)
        bad += nu(ap,cp,S,r)!=pred
print('123 nu_r brute force mismatches:',bad)
C2=1
for r in range(3,200000):
    if all(r%q for q in range(2,int(r**.5)+1)): C2*=1-1/(r-1)**2
print('123 C2 ~',round(C2,6),'(twin prime const 0.660162)')
# 124 variance identity
random.seed(3); b=101; A=2*3*5*7*11*13*2
ts={a:complex(random.gauss(0,1),random.gauss(0,1)) for a in range(2,40)}
def Z(a,k): return (1 if (A-a*k)%b==0 else 0)-1/b
lhs=sum(abs(sum(t*Z(a,k) for a,t in ts.items()))**2 for k in range(b))/b
rhs=sum(abs(t)**2 for t in ts.values())/b-abs(sum(ts.values()))**2/b**2
print('124 E|sum t Z_b|^2 identity diff:',abs(lhs-rhs)<1e-9)
# 124 (4) CRT phase check on random rows
def inv(x,m): return pow(x,-1,m)
ok=tot=0
for _ in range(400):
    b1,b2=random.choice([(101,103),(107,109),(113,127),(131,137)])
    a1,a2=random.sample(range(2,60),2); m=random.choice([1,3,5,7,15])
    A=2*random.randrange(10**5,10**6)
    if A%b1==0 or A%b2==0 or gcd(a2*m,b1*b2)>1 or gcd(a1,b1)>1: continue
    k0=random.randrange(m); 
    us=[l for l in range(b1*b2) if (A-a1*(k0+m*l))%b1==0 and (A-a2*(k0+m*l))%b2==0]
    if len(us)!=1: continue
    u=us[0]; s=a2*m; h=random.randrange(1,50)
    if gcd(h,b1*b2)>1: continue
    D=A*(a2-a1)
    lhs=(h*(k0+m*u))/(m*b1*b2)
    rhs=h*A/(s*b1*b2)+ (h*D*inv(a1*s*b2%b1,b1)%b1)/b1 + ((h*(a2*k0-A)*inv(b1*b2%s,s))%s)/s if s>1 else h*A/(s*b1*b2)+(h*D*inv(a1*s*b2%b1,b1)%b1)/b1
    tot+=1; ok+= abs((lhs-rhs)-round(lhs-rhs))<1e-9
print('124 (4) phase check:',ok,'/',tot)
