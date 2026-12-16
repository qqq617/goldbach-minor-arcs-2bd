"""All small prime shifts/frequencies for the completed 2-variable correlation."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import sqrt
from cmath import exp, pi


def exact_by_h(c,cp,alpha,beta,a,b,p):
    out=Counter()
    for v,w in product(range(1,p),repeat=2):
        A=c*pow(v,-1,p)%p
        B=cp*pow(w,-1,p)%p
        for h in range(p):
            if ((A-B)*h+b-B*alpha)%p==0:
                out[(v-w-B*alpha*beta+(a-B*beta)*h)%p]+=1
    return out


def exact_by_z(c,cp,alpha,beta,a,b,p):
    out=Counter()
    for z in range(p):
        for v in range(1,p):
            w=(z+cp*v)*pow(c,-1,p)%p
            if w==0:
                continue
            if z:
                numerator=c*cp*alpha*beta+a*b*v*w-cp*v*(a*alpha+b*beta)
                out[(v-w-numerator*pow(z,-1,p))%p]+=1
            else:
                B=cp*pow(w,-1,p)%p
                if (a-B*beta)%p==0 and (b-B*alpha)%p==0:
                    out[(v-w-B*alpha*beta)%p]+=p
    return out


def check():
    counts=Counter()
    for p in (3,5,7):
        roots=[exp(2j*pi*x/p) for x in range(p)]
        kl=[sum(roots[(v+x*pow(v,-1,p))%p] for v in range(1,p)) for x in range(p)]
        fp=[0]+[(kl[x]-1/(p-1))/sqrt(p) for x in range(1,p)]
        cs=range(1,p) if p<=5 else (1,)
        for c,cp,alpha,beta,a,b in product(cs,range(1,p),range(p),range(p),range(p),range(p)):
            L=exact_by_h(c,cp,alpha,beta,a,b,p)
            R=exact_by_z(c,cp,alpha,beta,a,b,p)
            assert all(L[i]-R[i]==L[p-1]-R[p-1] for i in range(p))
            coeff=sum(v*roots[k] for k,v in L.items())
            real=sum(fp[c*h*n%p]*fp[cp*(h+alpha)*(n+beta)%p].conjugate()*roots[(a*h+b*n)%p]
                for h,n in product(range(p),repeat=2))
            assert abs(real-coeff)<=10*sqrt(p)+1e-8
            if c==cp and a==b==alpha==beta==0:
                counts["true_diagonal"]+=1
                upper=p*p+8*sqrt(p)
            elif c==cp and a==b==0 and alpha*beta:
                counts["twisted_diagonal"]+=1
                upper=2*p*sqrt(p)+12*p
            else:
                counts["generic"]+=1
                upper=12*p
            assert abs(real)<=upper
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f,h=z+s-q,z+s+q-1000000
        R=303000
        assert F(s,2)-h<=-2295
        assert f+h+F(3*s,2)<=F(1261495,2)
        assert h-F(z+3*s-R,2)<=-290920
        assert f+h+F(R+s,2)<=F(964125,2)
        assert h+F(R,2)<=304235
        assert 2*h+R-3*s<-290000
    print(dict(counts),"all local exact polynomial identities; 8 corners")


if __name__=="__main__":
    check()

