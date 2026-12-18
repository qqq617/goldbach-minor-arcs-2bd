from fractions import Fraction as F
from itertools import product
from math import gcd

frame=tuple(tuple(map(F,s.split())) for s in (
    ".14995 .15005",".25995 .26005",".199815 .20006",".49995 .50000",".06245 .06250"))
worst={}
for x,y,d,p,e in product(*frame):
    N=x+y; B=p+e-d; J=1-N-B; H=2*d-J; tau=J-d; G=N-B-F(".018")
    assert 0<H<d and tau>0 and 0<N-B<d and B>0
    a={
      "V_b=0 constant":3*d-F(1,2)-J,
      "V_b=0 length":3*d-F(1,2)-J+(G-tau)/2,
      "W_b=0":3*d-F(1,2)-J+tau/2,
      "P0=0 two mains":H-N/2,
      "P0=0 one main":3*d/2-J-N/2,
      "P0=0 zero mains":d-J,
      "R0=0, P0 nonzero":3*d-F(1,2)-J+(B-H)/2,
      "both zero any main":3*d-F(1,2)-J+tau/2,
      "both zero no main":2*d-F(1,2)-J+B/2,
      "generic b650":2*d-F(1,2)-J+F(".650")/2,
      "generic j622":2*d-F(1,2)-J+(tau+F(".622"))/2,
      "true W-congruence b850":3*d/2-F(1,2)-J+F(".850")/2,
      "true W-congruence j822":3*d/2-F(1,2)-J+(tau+F(".822"))/2}
    for name,value in a.items():worst[name]=max(worst.get(name,value),value)
assert tuple(worst.values())==tuple(map(F,("-.127280","-.126150","-.113580",
    "-.032390","-.132420","-.027400","-.032390","-.113580","-.146120",
    "-.002340","-.002640","-.002370","-.002670")))
for k,v in worst.items(): print(k,f"{float(v):.9f}",v)

# Finite Fourier checks with rational arrays. A constant discrepancy over F_p
# evaluates exactly to zero on the nontrivial additive character.
local=zero=middle=split_checks=0
for p in (3,5,7,11):
    for t,a,n in product(range(p),range(p),range(p)):
        # a is the prescribed slope, so this includes virtual t=0.
        target=t*a%p
        weights=[F(int(x==target))-F(int(x!=0),p-1) for x in range(p)]
        assert sum(weights)==0
        main=[F(int(x==target))-F(1,p) for x in range(p)]
        harm=[F(int(x==0))-F(1,p) for x in range(p)]
        assert sum(main)==sum(harm)==0
        assert all(weights[x]==main[x]+harm[x]/(p-1) for x in range(p))
        split_checks+=p
        zero+=1
        if n:
            actual=[F() for x in range(p)]
            for x in range(p):actual[n*x%p]+=weights[x]
            actual[n*target%p]-=1
            actual[0]-=F(1,p-1)
            assert len(set(actual))==1
            local+=1
    for U,V,t,n in product(range(p),range(p),range(p),range(1,p)):
        if U:
            d=-t*V*pow(U,-1,p)%p
            w=[F(int(x==d))-F(1,p+1) for x in range(p)]
        else:
            w=[-F(1,p+1) for x in range(p)]
        actual=[F() for x in range(p)]
        for x in range(p):actual[n*x%p]+=w[x]
        if U:actual[n*d%p]-=1
        assert len(set(actual))==1
        middle+=1

# Signs and CRT: X=-V/U at r', and X=-eps*c/w at p'.
crt=0
for r,p in ((3,5),(5,7),(7,11)):
    q=r*p
    for w,w1,c,c1,U,U1,V,V1 in (
        (2,4,1,-2,5,8,3,-1),(4,7,-5,3,2,4,-2,3),
        (5,3,0,4,11,11,2,-5),(7,5,3,-3,8,13,0,7),
        (11,9,2,0,16,19,0,0)):
        if not ((w*w1)%p and (U*U1)%r):continue
        for n,n1,ep,ep1 in product((-9,-4,1,7),(-8,-2,1,3),(0,1),(0,1)):
            x=-V*pow(U,-1,r)%r; x1=-V1*pow(U1,-1,r)%r
            y=-ep*c*pow(w,-1,p)%p; y1=-ep1*c1*pow(w1,-1,p)%p
            X=x+r*((y-x)*pow(r,-1,p)%p)
            X1=x1+r*((y1-x1)*pow(r,-1,p)%p)
            v=(n*X-n1*X1)%q
            for vv in (v-q,v,v+q):
                P=vv*w*w1+ep*n*c*w1-ep1*n1*c1*w
                R=vv*U*U1+n*V*U1-n1*V1*U
                assert P%p==R%r==0
                assert [z for z in range(r) if (z*U*U1+n*V*U1-n1*V1*U)%r==0]==[vv%r]
                crt+=1

# Exact fraction reduction for R0=0, including n,n' signed and L=0.
fractions=zero_num=0
for u,v0,n,n1,v in product(range(1,21),range(-5,6),
                           range(-5,6),range(-5,6),range(-5,6)):
    if not n or not n1 or gcd(u,v0)!=1:continue
    k=gcd(n,u); L=(n//k)*v0+v*(u//k); l=gcd(n1,L)
    r=F(n*v0+v*u,n1*u)
    assert gcd(L,u//k)==gcd(l,u//k)==1
    assert r.denominator==abs(n1)*u//(k*l)
    if l>1:assert v%l==(-(n//k)*v0*pow(u//k,-1,l))%l
    fractions+=1;zero_num+=not L

# Sample exact matrices with signed lower rows. Construct exact both-zero
# modes from the rational nonzero differences before testing recoverability.
exacts=main_main=one_main=two_harm=0
Ms={}
for w,n,c,z in product(range(1,6),range(1,6),range(-4,5),range(-4,5)):
    A=w*z-n*c
    if 0<A<=14 and gcd(w,n)==1:Ms.setdefault(A,[]).append((w,n,c,z))
for A,ms in Ms.items():
    for i,(w,n0,c,z) in enumerate(ms):
        for wp,np,cp,zp in ms[::max(1,len(ms)//9)]:
            for s,g,gp in product((1,2,3),(1,3),(1,2)):
                U=w*s+n0*g; U1=wp*s+np*gp
                V=c*s+z*g; V1=cp*s+zp*gp
                h=gcd(U//gcd(s,g),V//gcd(s,g))
                hp=gcd(U1//gcd(s,gp),V1//gcd(s,gp))
                assert A%h==A%hp==0
                for ep,ep1 in product((0,1),repeat=2):
                    L=F(V,U)-ep*F(c,w); L1=F(V1,U1)-ep1*F(cp,wp)
                    if not L or not L1:continue
                    slope=L/L1; n=slope.denominator; n1=slope.numerator
                    v=-ep*n*F(c,w)+ep1*n1*F(cp,wp)
                    k=v.denominator;n*=k;n1*=k;v=int(v*k)
                    assert v*w*wp+ep*n*c*wp-ep1*n1*cp*w==0
                    assert v*U*U1+n*V*U1-n1*V1*U==0
                    exacts+=1
                    if ep==ep1==1:
                        assert n1*gp*w*U%wp==0
                        main_main+=1
                    elif ep1==1:
                        assert n1*A*gp*U%wp==0 and V
                        one_main+=1
                    elif ep==1:
                        assert n*A*g*U1%w==0 and V1
                        one_main+=1
                    else:
                        assert v==0 and F(V1,U1)==F(n*V,n1*U)
                        two_harm+=1
assert min(local,zero,middle,crt,fractions,zero_num,main_main,one_main,two_harm)>0
print("p' exact pre-Cauchy split",split_checks,"p' zero means",zero,"p' nonzero Fourier",local,"r' Fourier",middle,
      "signed CRT rows",crt,"R0 rational rows",fractions,"zero reduced numerator",zero_num)
print("exact simultaneous zeros",exacts,"two main",main_main,
      "one main",one_main,"two harmonics",two_harm)
