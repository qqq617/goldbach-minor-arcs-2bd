from itertools import product
from math import gcd

def inv(a,n):
    return pow(a,-1,n) if n>1 else 0

def units(n):
    return [a for a in range(n) if gcd(a,n)==1]

def tau(al,W,R,w):
    a=next(al+w*t for t in range(W) if gcd(al+w*t,W)==1)
    d=inv(a*R,W)
    b=(a*R*d-1)//W
    return a,b,W,R*d

prime=3
P=5
rot=div=old=cancel=0
for w,R,Wlow in ((4,25,44),(8,35,104),(16,55,208),(49,25,539),(8,125,112)):
    W=prime*Wlow
    assert gcd(w,prime*P)==1 and gcd(R,W)==1 and W%w==0
    for a in units(w):
        Ta=tau(a,W,R,w)
        A,B,C0,D=Ta
        da=D//R
        # The integral base lift scaling has the same width quotient,
        # not the P-dilated Fourier coefficient of the first vector.
        AA,BB,CC,DD=P*A,B,C0,D//P
        assert AA*DD-BB*CC==1
        assert DD%(R//P)==0 and (DD//(R//P))%w==inv(P*A*(R//P),w)
        assert AA%w==(P*a)%w
        old+=1
        for j in (1,2,3,4,9,13):
            if gcd(j,R*w)>1:
                continue
            C=W*j; Cm=C//prime
            for k in (-2,-1,0,1,3,5,7,11):
                y=da*j+w*k
                if gcd(y,C)>1:
                    continue
                yl=y%Cm
                dab=tau(a,Wlow,R,w)[3]//R
                assert yl%w==dab*j%w
                if Cm%prime==0:
                    assert (Cm//W)*prime==j
                    asub=a*inv(prime,w)%w
                    ds=tau(asub,W,R,w)[3]//R
                    assert yl%w==ds*(j//prime)%w
                for M,n in product((-33,-9,3,18),(-9,-4,-3,1,6,17)):
                    ex=(n*y+M*inv(R*y,C))%C
                    if n%prime==0:
                        assert ex%prime==0
                        assert ex//prime==((n//prime)*yl+(M//prime)*inv(R*yl,Cm))%Cm
                        # Unit-lift multiplicity over Cm, not independent of its p gate.
                        assert sum(gcd(yl+b*Cm,prime)==1 for b in range(prime))==(prime if Cm%prime==0 else prime-1)
                        div+=1
                    elif Cm%prime:
                        yr=y*inv(prime,Cm)%Cm
                        Rplus=R*prime
                        dplus=tau(a,Wlow,Rplus,w)[3]//Rplus
                        assert yr%w==dplus*j%w
                        assert ex*inv(prime,Cm)%Cm==(n*yr+(M//prime)*inv(Rplus*yr,Cm))%Cm
                        assert ex*inv(Cm,prime)%prime==n*y*inv(Cm,prime)%prime!=0
                        rot+=1
                    else:
                        cyc={((n*(y+b*Cm)+M*inv(R*(y+b*Cm),C))-ex)%C for b in range(prime)}
                        assert cyc==set(b*Cm for b in range(prime))
                        cancel+=1

cs=list(product(*[(x-5,x+5) for x in (146161,147033,147325,499179,60769,147650)]))
out=[]
# (mark count, P-old floor, p-index gain, norm/scalar gains, thick/thin, high p power)
rows=((1,0,1,1,0,0),(1,0,0,1,0,0),(2,0,1,1,0,0),
      (2,0,0,1,0,1),(2,0,0,2,0,0),(2,1,0,2,0,0),
      (1,1,0,1,1,0),(1,1,0,1,2,0))
for mark,la,ze,om,d,hi in rows:
    mx=-10**9
    for a,b,c,p,e,s in cs:
        f=a+b+c-p-e+s
        h=s
        for g in (f-1000,f):
            for zR,zE in ((0,0),(0,g),(g,0)):
                z=zR+zE
                for zu in (0,zR):
                    zw=zR-zu
                    vs=(0,g+2*s) if d!=2 else (0,g+2*s,g+5*s-12000-443100)
                    for v in vs:
                        T=443100 if d!=2 else min(443100,g+5*s-12000-v)
                        xmax=T-mark*s
                        lo=s if hi else 0
                        bp=h+s if hi else h
                        assert xmax>=lo
                        for x,ch in product((lo,min(xmax,bp),xmax),(0,2000)):
                            beta=v-g-2*s
                            ct=min(x-(s if hi else 0),h+max(0,x-(3 if hi else 2)*s))
                            E=12000 if d==1 else max(0,1000000-ch-beta-x-(5-mark+ze)*s-z)
                            K=(381952+64*zE+32*zu+64*zw
                               +64*(5*s-1000000+ch+beta+ct-om*s)
                               +64*max(0,v+x-(4-la)*s-2*zE-zR-zu)
                               +32*max(0,1000000-ch+T-x-(8-mark+ze)*s-z)
                               +14*E)
                            mx=max(mx,K)
    out.append(mx)
assert out==[-10572050,-3780260,-3780260,-6435020,-6437990,-5135934,-1209664,-427244]
assert rot>1000 and div>1000 and old>50 and cancel>1000
print(rot,div,old,cancel,out)
