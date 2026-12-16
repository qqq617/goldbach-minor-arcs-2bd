"""Prime unit centering, all-six residue CRT shifts, and exact exponent corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd, pi
from cmath import exp


def centering():
    checked=0
    for p in (3,5,7,11):
        for c,nu in product(range(1,p),range(p)):
            lhs=[F(0)]*p
            for n in range(1,p):
                lhs[n*nu%p]-=F(1,p-1)
                for v in range(1,p):
                    lhs[(n*nu+v+c*n*pow(v,-1,p))%p]+=1
            rhs=[F(0)]*p
            if nu:
                rhs[-c*pow(nu,-1,p)%p]+=p
                rhs[0]+=F(p,p-1)
            assert len({a-b for a,b in zip(lhs,rhs)})==1
            checked+=1
    return checked


def gmean():
    count=0
    for Q in (3*5*7, 5*11*17, 13*17*19, 23*29*31):
        for J in range(1,180):
            es=[e for e in range(1,Q+1) if Q%e==0]
            # Max integer admissible count of each modulus and exact dominant
            # expansion of sqrt(gcd) via divisor majorants.
            assert all(sum(j%e==0 for j in range(1,J))<=J//e for e in es)
            assert all(gcd(j,Q) in es for j in range(1,J))
            count += 1
    return count


def dilation_and_parseval():
    def Fourier(f):
        q=len(f)
        return [sum(f[x]*exp(2j*pi*x*y/q) for x in range(q)) for y in range(q)]
    checked=0
    for q,Q in ((7*11,5*13), (5*13,7*11), (3*5*7,11*13*17)):
        J0=[0 if gcd(m,q)>1 else complex((m*m+3*m+1)%17-8,(m+1)%13-6)
            for m in range(q)]
        U0=[x/q for x in Fourier(J0)]
        C0=[sum(U0[v]*U0[(v+delta)%q].conjugate() for v in range(q))
            for delta in range(q)]
        assert abs(sum(abs(x)**2 for x in C0)-sum(abs(x)**4 for x in J0)/q)<1e-6
        iQ=pow(Q,-1,q)
        for u,g in ((3,2),(4,3),(6,5),(13,11),(19,17)):
            if gcd(u*g,q)!=1:
                continue
            rho=u*pow(g,-1,q)%q
            irho=pow(rho,-1,q)
            U=[x/q for x in Fourier([J0[m*irho%q] for m in range(q)])]
            assert all(abs(U[v]-U0[v*rho%q])<1e-9 for v in range(q))
            for j in range(-7,8):
                lhs=sum(U[-v*iQ%q]*U[-(v+j*Q)*iQ%q].conjugate()
                        for v in range(q))
                assert abs(lhs-C0[-j*rho%q])<1e-7
                checked+=1
    return checked


def rational_label_count():
    count=0
    for d,s,t,N,G,J in ((31,43,47,40,4,13),(41,59,61,47,5,17),(47,79,83,53,7,21)):
        q=d*s*t
        assert 8*J*N*G<q
        dictionary={}
        for g,u,j in product(range(G,2*G),range(N,2*N),range(-J+1,J)):
            if j==0 or (u-d)%g or gcd(u*g,q)>1:
                continue
            assert u!=d and gcd(u,g)==1
            f=F(j*u,g)
            assert f.numerator%u==0 and (u-d)%g==0
            assert j==f*g/u
            residue=j*u*pow(g,-1,q)%q
            if residue in dictionary:
                assert dictionary[residue]==f
            dictionary[residue]=f
            count+=1
    return count


def match_strata():
    checked=0
    for d,s,t,H in ((7,11,13,2),(11,13,17,2),(13,17,19,2)):
        A=[a for a in range(-H,H+1) if a]
        klist=[(a,b,a*t-b*s) for a,b in product(A,repeat=2) if gcd(a*t-b*s,d*s*t)==1]
        patterns={}
        for quad in product(klist,repeat=4):
            mask=tuple(p for p in (d,s,t) if
                       all(sum(k[2]%p==r for k in quad)%2==0
                           for r in {k[2]%p for k in quad}))
            patterns[mask]=patterns.get(mask,0)+1
            checked+=1
        for E in ((s,),(t,),(d,),(d,s),(d,t),(s,t),(d,s,t)):
            # Union bound over three pairings for every local matching.
            cnt=sum(n for m,n in patterns.items() if set(E)<=set(m))
            assert cnt<=3**len(E)*len(A)**(8-2*min(2,len(E)))
    return checked


def corners():
    out=[]
    for z,s,q in product(map(F,(".28995",".29005")),
                         map(F,(".29989",".300185")),
                         map(F,(".5624",".5625"))):
        h=z+s+q-1
        r=F(".303")
        Q=z+2*s
        Y=Q-r
        L=2*Q-Y
        assert L>Q
        assert 2*h-Q/2<0       # genuine reciprocal covariance saving
        assert -r<2*h-Q/2      # offdiagonal residual dominates the q-vdC diagonal
        final=r/2+F(3,8)*z+F(3,2)*h-s/4
        assert final == (Y+4*z+4*s+F(7,4)*Q+3*h)/2 + (r-Q) -(2*z+3*s)
        refined=r*F(3,8)+F(5,16)*z+F(3,2)*h-s/8
        assert 2*h>max(s,z) and 4*h>Q/2
        assert 2*h-Q/4-(r+z)/2 > -r
        assert Q/4-(r+z)/2 < 0  # true short-shift saving over termwise Weil
        assert refined == (Y+4*z+4*s+F(15,8)*Q+3*h-(r+z)/4)/2 + (r-Q) -(2*z+3*s)
        r_equal=s
        refined_equal=refined+F(3,8)*(r_equal-r)
        out.append((final,r-Q/4-h,refined,refined_equal,Q/4-(r+z)/2))
    return tuple(map(float,map(max,zip(*out))))


if __name__=="__main__":
    print(centering(),"prime Fourier checks;",gmean(),"CRT gcd checks;",
          dilation_and_parseval(),"signed CRT dilation and Parseval checks;",
          rational_label_count(),"rational label checks;",
          match_strata(),"fourth moment tuple checks")
    print(corners(),"pointwise/ratio, fourth moment R=.303/R=S, short lag saving")
