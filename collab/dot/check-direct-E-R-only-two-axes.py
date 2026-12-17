from cmath import exp
from fractions import Fraction as F
from itertools import product
from math import exp as ex, pi, gcd

def inv(a, p): return pow(a, -1, p)
def is_integer(x): return x.denominator == 1

def check_crt():
    count = axis = conv = folded = 0
    A = 5
    for u,r,p,q,pp,qp in [(7,11,13,17,19,23),(11,13,17,19,23,29),(13,17,19,23,29,31)]:
        D, Dp, M = p*q,pp*qp,p*q*qp
        for ell,h,d,e,a in product(range(1,u),range(-2,3),range(-1,2),range(-1,2),range(-2,3)):
            x = -A*inv(r*ell,u) % u
            n0 = r*a*inv(Dp,D) % D
            m0 = (n0*Dp-r*a)//D
            assert n0*Dp-m0*D == r*a
            # right R=(h,h+d,e), with actual orientation for conjugated m
            kR = sum(t*(M//v)*inv(M//v,v) for v,t in ((p,h),(q,h+d),(qp,e))) % M
            orig = F(h*n0,D)+F(n0*d*inv(p,q),q)-F(m0*e*inv(pp,qp),qp)
            assert is_integer(orig-F(r*a*kR*inv(pp,M),M))
            # K over uM, frequency nu≡K, and B=p'nu
            K = (u*r*kR*inv(pp,M) * u*inv(u,M) +
                 (x*r*inv(pp,u))*M*inv(M,u)) % (u*M)
            assert is_integer(F(a*K,u*M)-orig-F(x*r*a*inv(D*Dp,u),u))
            assert pp*K % u == x*r % u
            assert (ell*pp*K+A) % u == 0 and pp*K % u != 0
            for v,t in ((p,h),(q,h+d),(qp,e)):
                assert (pp*K-u*r*t) % v == 0
            count += 1
            # The r-axis may take the signed representative of any such K.
            nu = K + u*M*((-K*inv(u*M,r))%r)-r*u*M
            z = pp*(nu//r)
            assert nu%r == 0 and z != 0 and z % pp == 0
            assert (ell*z+A*inv(r,u)) % u == 0
            axis += 1
        for Q in (p,p*q):
            for n in range(-5*r,5*r+1):
                b0 = n*inv(u*r,Q) % Q
                w = (u*r*b0-n)//Q
                assert (w % r == 0) == (n % r == 0)
                if n%r == 0:
                    nu1 = n//r
                    assert w//r % u == -nu1*inv(Q,u) % u
                    assert (w % (u*r) == 0) == (nu1 % u == 0)
                assert F(b0,Q)-F(n,u*r*Q) == F(w,u*r)
                folded += 1
    return count,axis,folded

def check_local():
    # Non-even Gaussian high-pass: the sign theta-b is observable.
    def Phi(x): return (x+x*x)*ex(-pi*x*x)
    def G(t): return (1j*t+1/(2*pi)-t*t)*ex(-pi*t*t)
    fourier=axis=0
    for v,H,s in product((13,17,23),(2.25,3.75),(1.2, -2.7, 4.6)):
        vals=[]
        for b in range(v):
            f=sum(G(H*(s-b-v*j)/v) for j in range(-16,17))
            fd=sum(Phi(a/H)*exp(2j*pi*a*(s-b)/v) for a in range(-60,61))/H
            assert abs(f-fd)<1e-12
            vals.append(f)
            fourier+=1
        assert abs(sum(vals))<1e-12
        ax=[vals[0]*(1 if b==0 else -1/(v-1)) for b in range(v)]
        ps=[f-a for f,a in zip(vals,ax)]
        assert abs(ps[0])<1e-12 and abs(sum(ps[1:]))<1e-12
        axis+=1
    return fourier,axis

def check_corners():
    vals=[]
    for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),(F(".5624"),F(".5625"))):
        h=z+s+q-1
        p=q-s
        vals.append((p-z,(p-z)+2*h-s,(h+s+p-3*z)/2))
    maxima=tuple(map(max,zip(*vals)))
    assert maxima==(F("-.027340"),F("-.022450"),F("-.0773575"))
    return [str(x) for x in maxima]

if __name__=="__main__":
    print("CRT, r-axis, weighted resonance:",check_crt())
    print("Poisson slots, unit-mean split:",check_local())
    print("exact worst exponents:",check_corners())
