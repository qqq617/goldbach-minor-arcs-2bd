"""Full one-right-zero signed inversion and exact moment powers."""
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, pi

def e(m,x):
    return exp(2j*pi*(x%m)/m)
@lru_cache(None)
def S(m,a,b):
    return sum(e(m,a*x+b*pow(x,-1,m)) for x in range(1,m) if gcd(x,m)==1)
@lru_cache(None)
def cs(u,s,t,a,b,B):
    return sum(e(s,a*l*pow(u,-1,s)
                   +(b*u-B*pow(u,-1,s))*pow(t*l,-1,s))
               *S(s,(-b*pow(t*l,-1,s))%s,(B*pow(t*l,-1,s))%s)
               for l in range(1,s))

checks=0
for u,p,R in ((11,3,5),(13,3,7)):
    r=p*R;c=u*r
    gs=((-2,.3),(-1,.7),(1,.4),(2,.2))
    ls=((1,.1),(2,.3),(3,.7),(4,.45))
    Wg={b:sum(w*e(r,-b*g) for g,w in gs)
         for b in range(r) if gcd(b,r)==1}
    for shift,t,B in product((-2,0,1,2,6),(p,R),(1,-1,3,5,7,11,13,15,33,55,0)):
        s=r//t;m=u*s
        left=0j
        for a in range(m):
            n=t*a
            wl=sum(w*e(c,-n*(l+shift)) for l,w in ls)
            su=S(u,a*pow(s,-1,u)%u,-B*pow(r,-1,u)%u)
            left+=wl*su*sum(
                w*(1+t*int(B%t!=0 and (b*u*u+B)%t!=0))*cs(u,s,t,a,b,B)
                for b,w in Wg.items())/(c*r)
        right=0j
        for (g,wg),(l0,wl) in product(gs,ls):
            l=l0+shift;d=u-l*g
            a0=(1+t*int(B%t!=0))/t**2
            if B%t:
                a0+=e(t,B*g*pow(u*u*s,-1,t))/t
            b0=0j
            if gcd(l,m)==1:
                if gcd(d,m)==1:
                    b0+=e(m,B*g*pow(t*d,-1,m))
                ram=(s-1) if B%s==0 else -1
                b0-=ram/s*e(m,-B*pow(t*l,-1,m))
            right-=wg*wl*a0*b0
        assert abs(left-right)<1e-8
        checks+=1
assert checks==220

C=tuple(product(*(tuple(map(F,p)) for p in (
 (".259950",".260050"),(".199815",".200060"),("0",".002620"),
 (".499950",".500000"),(".499950",".500000"),
 (".062450",".062500"),(".062450",".062500")
))))
maxima={}
for n,d,j,pi,po,ei,eo in C:
    P=d+j; J=eo-j; R=po-d; I=ei-j+pi-d; S=J+R
    FF=n-P; H=P+I+S+n-1; K=H+I; target=2*n+2*I+S
    for ori,U,branch in product((0,1),(0,1),(0,1,2)):
        t,s=(J,R) if ori==0 else (R,J)
        if branch==0:
            C0=n+s+U*t;L=2*n+s;M=0;E=2*H;lam=0
        else:
            lam=(branch-1)*s
            C0=n+s-lam+U*t;L=2*n;M=0 if U else FF
            E=2*H if branch==1 else (2*H-J if ori==1 else H)
        base=lam+(L+M+E)/2+I-target
        for k,z in enumerate((base+C0,base+I+(K-lam)/2)):
            ix=ori,U,branch,k
            maxima[ix]=max(maxima.get(ix,-100),z)
assert tuple(max(z for ix,z in maxima.items() if ix[3]==k) for k in (0,1))==tuple(
         map(F,("-.0273575","-.0134475")))
assert max(z for ix,z in maxima.items() if ix[-2] and ix[-1])==F("-.0759475")
print(checks,"full signed checks and",len(C),"exact corners")
