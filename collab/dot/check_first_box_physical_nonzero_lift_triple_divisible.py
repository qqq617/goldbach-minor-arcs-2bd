from fractions import Fraction as F
from itertools import product
from math import gcd
import cmath

def arch():
    pp,p,q,qp=17,11,13,19
    M=p*q*qp; H=4
    checks=0
    for k,m,tt in product(range(-30,31),range(-5,6),[F(2,3),F(-7,5),F(0)]):
        X=m*k
        if k==0: continue
        u=tt+F(H*m,pp)
        for v in [p,q,qp]:
            if gcd(k,v)!=1:continue
            for a in range(-2,3):
                assert (F(a*(X*pow(k,-1,v)%v),v)+F(a*(pp*tt),H*v)
                        -F(a*(pp*u),H*v)).denominator==1
        assert F(X,pp)+F(k*tt,H)==F(k*u,H)
        checks+=1
    return checks

def pref_and_congruences():
    p,q,pp,qp=11,13,17,19;M=p*q*qp
    ans=0
    for h,d,e in product([-2,-1,0,1,2],repeat=3):
        R=sum(t*(M//v)*pow(M//v,-1,v) for v,t in [(p,h),(q,h+d),(qp,e)])%M
        for eps in [1,p,q,pp,qp]:
            g=gcd(eps,M); Mp=M//g; ep=eps//g
            for k in range(1,8):
                j=-ep*R*k*pow(pp,-1,Mp)%Mp
                for v,l in [(p,h),(q,h+d),(qp,e)]:
                    if Mp%v==0:
                        assert (pp*j+ep*l*k)%v==0
                if eps in [1,pp]:
                    assert (pp*j)%eps==0
                    X=pp*j//eps
                    assert (X+R*k)%M==0
                else:
                    # one of the ell phases has lost its congruence exactly
                    assert sum(1 for v in (p,q,qp) if Mp%v!=0)==1
                ans+=1
    return ans

def vanish():
    # Toy discrete analog: no zero mode and no supported nonzero mth harmonic.
    for v in [11,13,17]:
        for shift in [0.0,0.23,0.79]:
            s=sum(sum((a%4+1)*cmath.exp(2j*cmath.pi*a*(shift+j/v))
                      for a in range(-4,5) if a)
                  for j in range(v))
            assert abs(s)<1e-9

def powers():
    out=[-F(100),-F(100)]
    for z,s,q in product((F('.28995'),F('.29005')),(F('.29989'),F('.300185')),
                         (F('.5624'),F('.5625'))):
        h=z+s+q-1
        out=[max(out[0],s-z-h+F('.0027')),max(out[1],s/2-z)]
    assert out==[F('-.1396'),F('-.1398575')]
    return list(map(float,out))

if __name__=='__main__':
    print(arch(),'integer-slope arch phase locks')
    print(pref_and_congruences(),'active/removed centered leg CRTs')
    vanish()
    print('exact two branch ratio exponents',powers())

