from fractions import Fraction as F
from itertools import product, combinations
from math import gcd
import cmath

def zero_bucket():
    count=0
    for D,Dp in [(11*13,17*19),(17*23,19*29),(31*41,43*47)]:
        assert gcd(D,Dp)==1
        for n,np in product(range(-23,24),repeat=2):
            if n*Dp-np*D==0:
                assert (n,np)==(0,0)
            count+=1
    # Finite analogue of the dual h-sum: first Poisson/DFT then sum h.
    for D in [31,43,61]:
        w=[(i*i+3*i+7)%13 for i in range(D)]
        q=0j
        for h in range(D):
            q+=sum(w[i]*cmath.exp(-2j*cmath.pi*h*i/D) for i in range(D))/D
        assert abs(q-w[0])<1e-10
    return count

def chars(p):
    g=next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
    log={pow(g,j,p):j for j in range(p-1)}
    def entry(i,x):
        return 0j if not x%p else cmath.exp(2j*cmath.pi*i*log[x%p]/(p-1))
    return entry

def local_targets():
    p,q,Q=5,7,11
    M=p*q*Q
    C={x:chars(x) for x in [p,q,Q]}
    ct=0
    for h,d in product([-2,-1,1,2],[-2,-1,1,2]):
        if (h+d)%q==0: continue
        R=sum(a*(M//ell)*pow(M//ell,-1,ell) for a,ell in [(h,p),(h+d,q),(d,Q)])%M
        assert gcd(R,M)==1
        for U in [24,29]:
            if gcd(U,M)>1: continue
            for pp in [13,17]:
                assert gcd(pp,M)==1
                for delta in [0,1,13,p]:
                    nu=(U*R*pow(pp,-1,M)+delta)%M
                    if not gcd(nu,M)==1: continue
                    total=0j
                    direct=(pp*nu-U*R)%M==0
                    for i,j,k in product(range(p-1),range(q-1),range(Q-1)):
                        # Product character of ratio pp*nu/(U*R), axes explicit.
                        chi=lambda x: C[p](i,x)*C[q](j,x)*C[Q](k,x)
                        a=C[p](i,h)*C[q](j,h+d)*C[Q](k,d)
                        assert abs(a-chi(R))<1e-12
                        total+=chi(pp*nu)*chi(U).conjugate()*a.conjugate()
                    assert abs(total/((p-1)*(q-1)*(Q-1))-int(direct))<1e-11
                    ct+=1
    return ct

def exponent_checks():
    Z,S,L=F('.29'),F('.30'),F('.1525')
    C=Z+S; K=L+S; V=2*S-K; T=C+S-K
    assert (C+S+T)/2 == C+V/2
    # Array weight exponent = K^2/C × active-prime counts × C sqrt(V) × J.
    power=lambda j,J:2*K+j*S+V/2+J
    target=4*S+K
    assert power(1,V)-target == V/2-S
    assert power(2,V/2)==target
    assert power(2,V)-target==V/2
    assert power(2,V)-(target+V)==-V/2
    assert power(3,V/2)-target==S

if __name__=='__main__':
    print(zero_bucket(),'integer/finite Fourier zero-bucket checks')
    print(local_targets(),'full multiplicative projectors with the three local R components')
    exponent_checks()
    print('all exact conductor budget comparisons passed')

