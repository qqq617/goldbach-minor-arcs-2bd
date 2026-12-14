from itertools import product
from math import gcd
from check_555 import wave


def centered(r,A=30):
    S=(7,11,13,17,19)
    coeff={a:(3*a+1j)/(a*a+3) for a in (-2,-1,1,2)}
    nu=[0j]*r
    for s in S:
        if r%s:
            for a,t in coeff.items():
                nu[A*a*pow(s,-1,r)%r]+=t
    pos=[(v,t) for v,t in enumerate(nu) if abs(t)>.001]
    raw=[abs(sum(t*wave(x*v,r) for v,t in pos))**2 for x in range(r)]
    mean=sum(raw[1:])/(r-1)
    W=[0]+[z-mean for z in raw[1:]]
    return W,mean,raw,pos


def finite():
    pts=partial=0
    err=0.
    for u,q in product((23,29,31),(37,41)):
        r=u*q
        W,mean,raw,nu=centered(r)
        B=[W[pow(z,-1,r)] if gcd(z,r)==1 else 0 for z in range(r)]
        err=max(err,abs(sum(W)),abs(sum(raw)-r*sum(abs(t)**2 for _,t in nu)))
        J={-3:.15,0:.1,1:.25,4:.5}
        lhs=sum(sum(w*B[(z+j)%r] for j,w in J.items())**2 for z in range(r))
        rhs=sum(w*w for w in J.values())*sum(a*a for a in B)
        for (j,a),(k,b) in product(J.items(),repeat=2):
            if k==j:
                continue
            h=k-j
            total=bad=0.
            for x in range(r):
                if gcd(1+h*x,r)>1:
                    continue
                y=x*pow(1+h*x,-1,r)%r
                assert gcd(x,r)==gcd(y,r)
                total+=W[x]*W[y]
                if gcd(x,r)>1:
                    bad+=W[x]*W[y]
                    partial+=bool(x)
                else:
                    assert (pow(x,-1,r)+h)*y%r==1
                    pts+=1
            rhs+=a*b*(total-bad)
        err=max(err,abs(lhs-rhs)/max(1,lhs))
        centers=[u*pow(g,-1,q)%r for g in range(1,9)]
        assert all(abs(x-y)>=u for x,y in product(centers,repeat=2) if x!=y)
    print('unit translations, extra points, maximum error',pts,partial,err)
    assert err<1.e-7
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        h=z+s+q-1000000
        assert 2*h-s-5400<=-115
        assert h+2*s-2*(s+z)<0
        assert h-z<-137000
    print('endpoints',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(560,'ShortTranslationsOfTheCenteredSquare')
