"""Exact vertices and a finite Fourier version of the d-completion in 437."""
from cmath import exp,pi
from fractions import Fraction as Q
from itertools import combinations_with_replacement,product
from math import gcd


def box():
    p0=Q(16,1000)
    theta=Q(7,64)
    out=[]
    for (x,y,z),p,u,g in product(combinations_with_replacement((22999,23001),3),
                                (49999,50000),(6249,6250),(0,510)):
        x,y,z,p,u,g=[Q(i,100000) for i in (x,y,z,p,u,g)]
        f=1-y-z-p-g
        q=p+u
        h=2*q+f-1
        F=f-p0
        H=h+p0
        c=q+f
        r=p0+x-h
        assert 1+F+H==2*c and F+H-c==c-1
        assert Q(1886,100000)<=F<=Q(2403,100000)
        assert h>=Q(1598,10000) and H<=Q(18103,100000)
        assert H<x and F<2*p0 and 2*p0-f<=-Q(28,10000)
        assert Q(809,10000)<=r<=Q(862,10000)
        assert 2*theta*(H+x)<=h and theta*(1+f)<x/2
        assert 2*x-(1+F)/2<=-Q(494,10000)
        for a in (0,p0):
            r1=a+x-h
            assert (1-2*theta)*(x+r1)>x
            assert a+(1-2*theta)*(x+r1-2*a)>x
            assert F+2*r1+Q(35,1000)-x<a
            assert h+a-Q(175,1000)<a
            assert Q(1,4)+(f-a)/4-x>0
        off=q+f+3*x/2-1+Q(1,4)+f/4-x
        cross=F+H+3*x/2-c+3*p0/2+Q(1,4)+F/4-x
        assert cross==q+5*f/4+x/2-Q(3,4)+5*p0/4
        out.append((2*F+H-x,F+2*H-c,2*F+2*H-c+Q(1,4)+F/4-x/2,off,cross))
    bounds=tuple(max(col) for col in zip(*out))
    assert bounds==tuple(Q(a,10000000) for a in (-9200,-2164600,-514275,-224775,-24775))
    print('vertices',len(out),'max exponents',*(float(v) for v in bounds))


def finite():
    box()
    A=101
    zeros=multi=cases=0
    worst=0.
    for g in range(1,9):
        for removed in (False,True):
            counts={}
            for a,h in product((2,3,5),range(-4,5)):
                if h and (g%a==0)==removed:
                    counts[a*h]=counts.get(a*h,0)+1
            for s,t in product((23,29,31,37),repeat=2):
                if (s-t)%g:
                    continue
                for n,m in product(counts,repeat=2):
                    assert (n*t==m*s)==(n==m and s==t)
                    if n*t==m*s:
                        zeros+=1
                        multi+=int(counts[n]>1)
    for c in range(3,26):
        chars=[exp(2j*pi*k/c) for k in range(c)]
        def e(k):
            return chars[k%c]
        w=[((z+2)**2%7-2)/5 for z in range(c)]
        wh=[sum(w[d]*e(-j*d) for d in range(c)) for j in range(c)]
        units=[(d,pow(d,-1,c)) for d in range(c) if gcd(d,c)==1]
        for s,t,n,m in product((23,29),(23,31),(-12,3,8),(2,-6,8)):
            if gcd(c,s*t)>1 or n*t==m*s:
                continue
            k,q=(n-m,s) if s==t else (n*t-m*s,t*s)
            g=2
            lhs=sum(w[d]*e(A*g*(n*pow(s*d,-1,c)-m*pow(t*d,-1,c))) for d,_ in units)
            h=A*g*k*pow(q,-1,c)
            rhs=sum(wh[j]*sum(e(h*u+j*d) for d,u in units) for j in range(c))/c
            assert abs(lhs-rhs)<1e-12
            worst=max(worst,abs(lhs-rhs))
            cases+=1
    print('zeros',zeros,'multiple',multi,'completions',cases,'max',format(worst,'.3g'))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(437,'BalancedDilation')
