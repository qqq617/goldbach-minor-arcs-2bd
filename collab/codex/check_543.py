"""Direct finite Fourier test of the one-row transform."""
from itertools import product
from math import gcd, pi
from cmath import exp


def e(x):
    return exp(2j*pi*x)


def finite():
    units=tests=poles=0
    err=0.
    for A,d,r,l in ((21,5,11,2),(28,3,13,2),(16,5,13,3),(97,3,7,1)):
        n=-A*pow(l*r,-1,d)%d
        b=(A+l*r*n)//d
        def col(s):
            H={-1:1+2j,1:-3+1j,2:2-2j}
            def z(c,x):
                if not c%s:
                    return 0j
                y=x*pow(c,-1,s)%s
                return sum(a*e(-(j*y%s)/s) for j,a in H.items())
            y=[z(r*(d+g*l),r*n+g*b) for g in range(s)]
            f=[sum(a*e((j*g%s)/s) for g,a in enumerate(y)) for j in range(s)]
            assert abs(f[0]+z(l*r,b))<1e-10
            assert abs(sum(abs(u)**2 for u in f)-s*sum(abs(u)**2 for u in y))<1e-8
            return y,f
        tab={s:col(s) for s in (5,7,11,13,17) if gcd(s,A*r)==1}
        for s,t in product(tab,repeat=2):
            if s==t:
                continue
            u,f=tab[s]
            v,h=tab[t]
            a,b0=pow(t,-1,s),pow(s,-1,t)
            q=s*t
            for i in range(-(q//2),q-q//2):
                r0=sum(u[g%s]*v[g%t].conjugate()*e((i*g%q)/q) for g in range(q))
                z=f[i*a%s]*h[-i*b0%t].conjugate()
                err=max(err,abs(r0-z))
                if i%s==0:
                    assert (-i*b0)%t==(-i//s)%t
                    poles+=1
                if (i*a)%s and (-i*b0)%t:
                    assert gcd(i,q)==1
                    units+=1
                tests+=1
    assert err<1e-8
    print('CRT modes, units and first poles, max error',tests,units,poles,err)
    for s,f,h in product((299890,300185),(27340,27835),(152240,152735)):
        assert h-s-f<=-174495 and h-s<=-147155
        assert 140000+h-s<=-7155
    print('short frequency corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(543,'OnlySeparatedReducedFrequencies')
