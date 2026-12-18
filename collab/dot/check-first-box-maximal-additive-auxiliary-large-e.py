from fractions import Fraction as F
from itertools import product
from math import gcd

def res(x,m):
    return x%m if m>1 else 0

def inv(x,m):
    return pow(x,-1,m) if m>1 else 0

def divs(xs,n):
    return (x for x in xs if n%x==0)

def crt(u,p,w,q):
    return (u+p*((w-u)*inv(p,q)%q))%(p*q)

# Literal positive branch: first p-lock, opposite at lock, Möbius y1
# progression, and the cancellation of p in the ξ Fourier coefficient.
n_crt=n_units=n_h=n_nonzero=n_axis=0
a,b,s,t,p,pX,g,A=5,7,19,23,11,29,1,2
q=a*t
for v0,e,D1 in product((1,31,37),(13,17,169,221,247),
                        (3,4,8,9,10,11,12,17)):
    v=v0*e
    if gcd(v,a*b*s*t*p*pX*A*g)>1 or gcd(D1,v0)>1 or D1%p==0:
        continue
    P1=pX*s*D1
    u0=res(-A*g*a*inv(P1,v0),v0)
    kap=(A*g*a+P1*u0)//v0
    assert (A*g*a+P1*u0)%v0==0
    lam=e*inv(b*s,q)%q
    delta=u0*inv(v0,q)%q
    for d0 in divs(range(1,e+1),e):
        if gcd(d0,v0)>1:
            continue
        j0=res(-u0*inv(v0,d0),d0)
        zp=(-kap*inv(P1,p)-j0)*inv(d0,p)%p
        z_const=crt(zp,p,(-delta-j0)*inv(d0,q)%q,q)
        for xi in (-7,-3,-1,0,1,4,8):
            z_q=(lam*p*xi-delta-j0)*inv(d0,q)%q
            z=crt(zp,p,z_q,q)
            for zz in (z,z-p*q):
                y1=u0+v0*(j0+d0*zz)
                KK=A*g*a+pX*s*D1*y1
                assert y1%d0==0 and KK%v0==0 and KK%p==0 and KK
                y2,rem=divmod(b*s*y1-v*p*xi,q)
                assert rem==0 and (y1%p==0)==(y2%p==0)==False
                assert (gcd(y1,v)==1)==(gcd(y2,v)==1)
                n_units+=1
            assert (z-z_const-p*xi*inv(d0,q)*lam)%(p*q)==0
            for h in (-11,-1,0,1,17):
                jj=h*inv(d0,q)*lam%q
                for j1 in (jj,jj-q):
                    value=h*e-j1*b*s*d0
                    assert value%q==0
                    if h:
                        assert abs(h)<b*s and value!=0
                        n_nonzero+=1
                    else:
                        assert j1%q==0
                        n_axis+=1
                    n_h+=1
            n_crt+=1

# Tie the exact gcd-a conditional means to a literal toy product
# convolution. Check residue variance by finite rational collisions.
n_profiles=n_aps=0
for a,t in product((3,5,7),(17,19,23)):
    q=a*t
    ps=[p for p in (11,13,17,19,23,29,31) if gcd(p,q)==1]
    coeff=[(p,xi,F(1,p)*F(abs(xi)%5+1,5))
           for p in ps for xi in range(-11,12) if xi]
    for d in (1,a):
        rr=[r for r in range(q) if gcd(r,q)==d]
        mass=[(p*x%q,w) for p,x,w in coeff if gcd(x,q)==d]
        M=sum((w for _,w in mass),F(0))/len(rr)
        co={r:sum((w for ri,w in mass if ri==r),F(0)) for r in rr}
        assert sum(co.values())==len(rr)*M
        equal=sum((w1*w2 for r1,w1 in mass for r2,w2 in mass if r1==r2),F(0))
        assert sum((T-M)**2 for T in co.values())==equal-len(rr)*M*M
        expected=sum((F(1,p) for p in ps),F(0))*sum(
            (F(abs(x)%5+1,5) for x in range(-11,12) if x and gcd(x,a)==d),F(0))
        phi_=a-1 if d==1 else 1
        assert M==expected/(phi_*(t-1))
        n_profiles+=1
    for v0,c,offset,L in product((2,29,37),(1,2,11),(0,6,88),(1,8,200)):
        if gcd(c*v0,q)>1:
            continue
        mult=[0]*q
        for j in range(L):
            mult[c*(offset+v0*j)%q]+=1
        assert max(mult)<=1+L//q
        for r,num in enumerate(mult):
            if r%t==0:
                assert not any(ri%t==0 for ri,_ in [(p*x%q,w) for p,x,w in coeff])
        n_aps+=1

exps=[]
alpha=F('.018')
for x,y,d,q in product(*[map(F,I) for I in [('.14995','.15005'),
        ('.25995','.26005'),('.199815','.20006'),('.5624','.5625')]]):
    f=x+y+d-q
    h=x+y+d+q-1
    exps.append(((h-d)/2,
                 (alpha+y+2*h-2*d-F('.226'))/2,
                 h-d,h-F('.174'),
                 f+2*h-F('.394'),
                 f-y/2,h+F('.174')-F('.394'),
                 x+y-F('.394')))
mx=tuple(max(z[i] for z in exps) for i in range(8))
assert mx[:7]==tuple(map(F,('-.013700','-.001375','-.027400','-.001340',
                       '-.001020','-.082265','-.047340')))
assert mx[7]>0
assert n_crt and n_units and n_h and n_nonzero and n_axis and n_profiles and n_aps
print('exact joint CRT, peak units, Fourier locks, nonzero, h=0 aliases',
      n_crt,n_units,n_h,n_nonzero,n_axis)
print('conditional residue profiles and AP multiplicity cells',n_profiles,n_aps)
print('16 exact corners', ' '.join('%.6f'%m for m in mx))
