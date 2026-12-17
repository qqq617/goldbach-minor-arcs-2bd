from itertools import product
from math import gcd, isqrt


def divs(n):
    o = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            o.extend((i, n // i) if i * i != n else (i,))
    return o


r,s,t1,t2 = 5,7,11,13
D = r*t1
counts = [0]*8
for c,k0,J in product((1,2,3,4,8,9,16,18),(-4,-3,-1,1,3,4),
                     (-12,-9,-8,-4,-3,-2,2,3,4,8,9,12)):
    k = c*k0
    if gcd(J,k0)>1 or gcd(k,r*s*t1*t2)>1:
        continue
    Q=s*t2*abs(J)
    u=gcd(k,Q)
    assert u==gcd(c,J)
    Qp,kp=Q//u,k//u
    K=next(b for b in range(1,Q+1) if (b*kp-1)%Qp==0 and gcd(b,Q)==1)
    assert gcd(K,u*Q)==1
    if gcd(kp,Q)>1:
        counts[5]+=1
    alphas = [a for a in range(c) if gcd(a,c)==1]
    for alpha in alphas[::max(1,len(alphas)//3)]:
        a=J+k0*alpha
        assert gcd(a,u)==1
        if gcd(a,Q)>1:
            counts[6]+=1
        gamma=pow(alpha*t1*t2,-1,c) if c>1 else 0
        Lalpha=(1-gamma*alpha*t1*t2)//c
        assert c*Lalpha+gamma*alpha*t1*t2==1
        sg = 1 if J>0 else -1
        for ell in (-13,-4,1,12,13):
            delta,g0,d,b,h,Ae = 2,3*c,2,3,-4,3
            beta=pow(r*s,-1,delta*g0)
            Lbeta=(1-beta*r*s)//(delta*g0)
            K0 = k0*Ae
            th0=d*h*b*Lbeta*t1*t2+ell*Lalpha*r*s
            A0=(-sg*K0*th0*pow(D,-1,Q))%Q
            B0=sg*s*t2*ell*gamma*K0
            astar=(c*d*h*b*Lbeta*t1*t2+ell*r*s)
            assert astar%s!=0
            av = pow(a,-1,u) if u>1 else 0
            nv = (-B0*av)%u
            assert (nv==0)==(B0%u==0)
            # Test distinct passing lifts and a genuinely failing residue,
            # checking exact phases before any complex evaluation.
            for n in (-11,-2,0,1,3,8,14):
                x=(a+k*n)%Q
                if gcd(x,Q)>1: continue
                xbar=pow(x,-1,Q)
                Lgamma=Lalpha-gamma*n*t1*t2
                th=d*h*b*Lbeta*t1*t2+ell*Lgamma*r*s
                assert (-sg*K0*th*pow(D,-1,Q)-A0-B0*n)%Q==0
                if u>1:
                    assert ((nv+1+B0*xbar)%u)!=0
                    counts[4]+=1
                for nu in (nv-2*u,nv,nv+3*u):
                    assert (nu+B0*xbar)%u==0
                    G=(nu*n+(A0+B0*n)*xbar)%Q
                    for i in range(u):
                        X=x+i*Q
                        assert ((X-a)//u*K-n)%Qp==0
                        Xb=pow(X,-1,u*Q)
                        g=K*(B0-nu*a)+nu*K*X+(u*A0-B0*K*a)*Xb
                        assert (g-u*G)%(u*Q)==0
                        counts[0]+=1
                    counts[1]+=1
                if B0%u==0:
                    B1=B0//u
                    At=(A0-B1*K*a)%Q
                    assert (B1*K+At*xbar-(A0+B0*n)*xbar)%Q==0
                    assert (u*D*kp*At+sg*K0*k0*astar)%abs(J)==0
                    assert gcd(s,At)==1
                    assert (At%t2==0)==(ell%t2==0)
                    assert gcd(Qp,At)<=gcd(abs(J),K0*k0*astar)*(1+t2*(ell%t2==0))
                    counts[2]+=1
            if alpha==alphas[0] and ell==1:
                for D1 in divs(u*Q):
                    D0=gcd(D1,Q)
                    assert u%(D1//D0)==0
                    for nu in (-D0-1,-D0,0,1,D0):
                        loc=sum((nu*K+la*Q)%D1==0 for la in range(u))
                        assert loc==(u*D0//D1 if nu%D0==0 else 0)
                        counts[3]+=1
    # One representative validity/bijection check per actual modulus pair.
    alpha=alphas[0]
    a=J+k0*alpha
    X={(a+k*n)%Q for n in range(Qp)}
    assert X=={x for x in range(Q) if (x-a)%u==0}
    assert len({x+m*Q for x in X for m in range(u)})==u*Qp
    counts[7]+=1
assert all(counts)
print("lifted, passing, zero, lambda, failing, nonunit-kp, nonunit-a, bijection:", counts)
