from fractions import Fraction as F
from itertools import product
from math import gcd

def prime(p):
    return p>=2 and all(p%d for d in range(2,int(p**0.5)+1))

def check():
    aa=(-2,-1,1,2)
    cov=off=diag=zerof=band=0
    for r in (29,31,37,41,43,47,53):
        pp=[p for p in range(r+1,2*r+10) if prime(p)]
        for p in pp:
            rows=[]
            for q in pp:
                if q==p: continue
                j=(p*pow(q,-1,r))%r
                if j>r//2:j-=r
                if not 0<abs(j)<=3: continue
                assert (p-j*q)%r==0
                k=(p-j*q)//r
                assert 0<abs(k)<=10
                rows.append((q,j,k))
            for u in (11,13,17,19):
                c=u*r
                # Spectral band multiplicity over the p roots.
                for freq in range(1,r):
                    count=sum( -8<=((freq*p+r//2)%r-r//2)<=8 for p in pp)
                    assert count<=16
                    band+=1
                for (q,j,k),(qp,jp,kp) in product(rows,repeat=2):
                    for a,b,ap,bp in product(aa,repeat=4):
                        f=(a*pow(p,-1,c)-b*pow(q,-1,c))%c
                        fp=(ap*pow(p,-1,c)-bp*pow(qp,-1,c))%c
                        m=a-j*b
                        assert f%r==(m*pow(p,-1,r))%r
                        if f%r==0:
                            assert m==0
                            zerof+=1
                        assert ((f-fp)%r==0)==(a-ap==j*b-jp*bp)
                        if (f-fp)%r: continue
                        assert ((f-fp)%u==0)==((b*k*qp-bp*kp*q)%u==0)
                        if q==qp:
                            assert ((f-fp)%u==0)==(b==bp and a==ap)
                            diag+=1
                        else:
                            assert b*k*qp-bp*kp*q!=0
                            off+=1
                        cov+=1
    return cov,off,diag,zerof,band

def corners():
    a=[]
    b=[]
    for z,s,q in product((F(".28995"),F(".29005")),(F(".29989"),F(".300185")),(F(".5624"),F(".5625"))):
        h=z+s+q-1
        a.append(3*h+2*F(".071")-2*s)
        b.append(F(".071")+h-z)
    assert max(a)==F("-.000165") and max(b)==F("-.066315")
    return str(max(a)),str(max(b))

if __name__=="__main__":
    print("right matches, nonzero offdiagonal divisors, diagonals, zero modes, band counts:",check())
    print("exact corners:",corners())
