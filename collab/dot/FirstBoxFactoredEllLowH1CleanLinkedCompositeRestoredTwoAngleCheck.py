#!/usr/bin/env python3
"""Finite signs, divisor measures, and exact power corners for restored composite d."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod

def divisors(n):
    return [k for k in range(1,n+1) if not n%k]
def mu(n):
    m=n; out=1
    for p in range(2,n+1):
        if p*p>m: break
        if m%p==0:
            m//=p; out=-out
            if m%p==0:return 0
    return -out if m>1 else out
def inv(a,m):
    return pow(a,-1,m)
def crt_root(r, M, t, d):
    return (r*d*inv(d,M)+t*M*inv(M,d))%(M*d)
def mod_phase(a,b):
    return F(a,b)%1

check_k=check_ell=check_tau=check_ie=check_part=check_support=0
pp=(11,13,17,19)
for a0 in (1,2):
 for zeros in combinations(pp,a0):
    aa=tuple(p for p in pp if p not in zeros)
    Q,P=prod(zeros),prod(aa)
    for d in (4,8,9,16,21,25):
       assert gcd(P*Q,d)==1
       for ang in product((-1,0,1),repeat=len(aa)):
          if len(set(ang))!=2:continue
          A=sum(x*(P//p)*inv(P//p,p) for x,p in zip(ang,aa))%P
          for s in (1,*pp):
             sp=gcd(s,P);P0=P//sp;f=s//sp
             for y in (-d-1,-2,-1,1,2,d+1):
                if gcd(y,d)!=1:continue
                u=(-Q*y)%d
                assert gcd(u,d)==1
                for tau,nu,ell1,k in product((0,1,d-1),(-2,-1,1,2),(-1,0,2),(-1,2)):
                   ell=s*ell1;xi=nu % d
                   k0=F(ell*(d*A+tau),P)
                   T=xi*inv(u,d)%d
                   n=ell*(T+tau+d*A)-P*k
                   kphase=mod_phase(-n*inv(P*Q,d)*u,d)
                   raw=mod_phase(-ell*xi*inv(P*Q,d)-ell*tau*inv(P*Q,d)*u+k*inv(Q,d)*u,d)
                   assert raw==kphase
                   left=mod_phase(ell*tau*y*inv(P,d),d)-k0*F(y,d)
                   right=mod_phase(-ell*y*(A+tau*inv(d,P)),P)
                   assert left%1==right
                   check_k+=1
                   allold=mod_phase(-ell*xi*inv(P*Q,d),d)+right
                   red=mod_phase(-f*ell1*xi*inv(P0*Q,d),d)+mod_phase(-f*ell1*y*(A+tau*inv(d,P0)),P0)
                   assert allold%1==red%1
                   z=crt_root(-f*y*(d*A+tau),P0,-f*xi*inv(Q,d),d)
                   assert red%1==mod_phase(z*ell1,d*P0)
                   assert all((z+f*y*(d*a+tau))%p==0 for p,a in zip(aa,ang) if p!=sp)
                   assert z!=0
                   check_ell+=1
                   for av in set(ang):
                      z0=-f*y*(d*av+tau)
                      assert ((z0-z)%d==0)==((tau*Q*y-xi)%d==0)
                      if (z0-z)%d==0:
                         tcount=sum((F(1,b) for b in divisors(d)
                           if (d//b)*((tau*b)//d)==tau), F(0))
                         want=F(sum(v for v in divisors(gcd(d,nu))),d)
                         assert tcount==want
                      check_tau+=1
    for ell in (0,1,pp[0],pp[1]*pp[3],prod(pp)):
       m=prod(pp)
       assert sum(mu(s) for s in divisors(m) if ell%s==0)==(gcd(m,ell)==1)
       assert sum(mu(s) for s in divisors(m) if s not in (1,*pp))==3
       check_ie+=1
for vals in product(range(-2,3),repeat=3):
    x,y,z=vals
    assert sum(int(vals[i]==vals[j])-int(x==y==z) for i,j in combinations(range(3),2))==int(len(set(vals))==2)
    assert 1-sum(vals[i]==vals[j] for i,j in combinations(range(3),2))+2*(x==y==z)==int(len(set(vals))==3)
    check_part+=1
for l in (1,2,3):
 for ps in combinations(pp,l):
    for xs in product(*(range(-((p-1)//4),(p-1)//4+1) for p in ps)):
       if any(4*abs(x)>=p for x,p in zip(xs,ps)):continue
       assert abs(sum(F(x,p) for x,p in zip(xs,ps)))<1
       check_support+=1
for d in (4,8,9,16,21,25,60):
 assert sum(F(mu(a),a)*len(range(a)) for a in divisors(d))==0

sets=[(".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
      (".2899",".2903"),("0",".0054"),("0",".00275"),("0",".023"),
      ("0",".055"),("0","1")]
want={1:("-.0244725","-.0733325"),2:("-.099445","-.14837875")}
nc=0
for a0 in (1,2):
    good=b0=b1=ls=lss=-100
    for sigma,z,q,beta,b,g,h,lam,kcase in product(*(map(F,t) for t in sets)):
       nc+=1
       k=(sigma/2,z+q+sigma-1)[int(kcase)]
       W=z-g; J=sigma-k-lam
       M=b+W+(a0-1)*sigma-h-beta
       Lell=3*sigma+b-h-beta-J
       B=-b-2*g+(sigma+k)/2-beta+lam+F(a0,2)*(sigma-k)
       good=max(good,B+(W-M-Lell)/2)
       b0=max(b0,B-(M+sigma)/2)
       ls=max(ls,-Lell+sigma)
       lss=max(lss,Lell-2*sigma)
    assert (good,b0)==tuple(map(F,want[a0]))
    assert ls==F("-.136535") and lss==F("-.076765")
    print(a0,"removed", "strict:",str(good),str(b0),"ell gap:",str(ls),str(lss))
print("checks:",check_k,check_ell,check_tau,check_ie,check_part,check_support,nc)
