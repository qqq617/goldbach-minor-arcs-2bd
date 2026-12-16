from fractions import Fraction as F
from itertools import product

def theorem_checks(u,r,p,q,pp,qq):
    c=u*r; D=p*q; Dp=pp*qq; P=p*pp; Q=q*qq
    count=[0,0,0]
    for X,d in product(range(1,c),[1,2,-1,-2]):
        if X%u==0 or X%r==0: continue
        hr=(X*pow(p,-1,c))%c
        hq=(c*d*pow(p,-1,q))%q
        hp=(hr*q*pow(q,-1,c)+hq*c*pow(c,-1,q))%(c*q)
        for n in (-3,-1,1,4):
            orig=F(n*hp,c*q)
            fact=F(n*X*pow(D,-1,c),c)+F(n*d*pow(p,-1,q),q)
            assert (orig-fact).denominator==1
            count[0]+=1
    for a,d in product(range(-10,11),[1,2,-1,-2]):
        n0=(c*a*pow(Dp,-1,D))%D
        for j in range(-2,3):
            n=n0+j*D
            nn=(n*Dp-c*a)//D
            assert n*Dp-nn*D==c*a
            warm=F(n*d*pow(p,-1,q),q)-F(nn*d*pow(pp,-1,qq),qq)
            fact=F(c*a*d*pow(P,-1,Q),Q)
            assert (warm-fact).denominator==1
            count[1]+=1
        for h in [-d,0,d,1-d,2-d]:
            phase=fact+F(h*c*a*pow(Dp,-1,D),D)
            if h==0:
                M=Q
                if a:
                    t=F(M)*phase/a
                    assert t.denominator==1
                    assert (P*t.numerator-c*d)%M==0
            elif h==-d:
                M=p*qq
                if a:
                    t=F(M)*phase/a
                    assert t.denominator==1
                    assert (pp*q*t.numerator+c*d)%p==0
                    assert (pp*q*t.numerator-c*d)%qq==0
            else:
                M=p*q*qq
                if a:
                    t=F(M)*phase/a
                    assert t.denominator==1
                    assert (pp*t.numerator-c*h)%p==0
                    assert (pp*t.numerator-c*(d+h))%q==0
                    assert (pp*t.numerator-c*d)%qq==0
            count[2]+=1
    return count

if __name__=='__main__':
    print(theorem_checks(5,7,11,13,17,19),
          'first CRT, determinant twist, compressed/general frequency checks')

