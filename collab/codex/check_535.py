"""Check the index and primitivity in the radial sign on skew lattices."""
from check_514 import kernel
from check_520 import ray
from itertools import product
from math import ceil, fsum, gcd, hypot, prod


def moment(A,d,n,primes,B,V):
    a=-A*pow(n,-1,d)%d
    b=(A+a*n)//d
    m,F=kernel(primes)
    norm=max(abs(F(1,i)) for i in range(m))
    res=[]
    for c in range(1,ceil(5*B)+1):
        if gcd(c,m)>1:
            continue
        for x in range(-ceil(5*B*V),ceil(5*B*V)+1):
            if (d*x-n*c)%A:
                continue
            i,j=(b*c-a*x)//A,(d*x-n*c)//A
            assert (d*i+a*j,n*i+b*j)==(c,x)
            r=hypot(c,x/V)/B
            if r>=5 or gcd(i,j)!=1:
                continue
            p,q=primes
            w=fsum((ray(r),-ray(p*r),-ray(q*r),ray(m*r)))
            v=w*F(c,x)/norm
            res.append((v,v if gcd(c,x)==1 else 0))
    return tuple(fsum(row[i] for row in res) for i in (0,1))+(len(res),)


def finite():
    correct=plane=noindex=0.
    tests=points=0
    for (A,d,n),primes,V,f in product(((10,3,2),(18,5,-2),(32,7,4),(35,2,1)),
                                  ((11,13),(5,7),(3,5)),(1.,1.65),(.57,1.24)):
        m=prod(primes)
        if gcd(A,m)>1:
            continue
        C=f*(A*m/V)**.5
        D=A*m/(C*V)
        r,a,k=moment(A,d,n,primes,C,V)
        s,b,l=moment(A,d,n,primes,D,V)
        t,_,_=moment(A,d,n,primes,D/A,V)
        correct=max(correct,abs(r+C/D*s))
        plane=max(plane,abs(a+C/D*b))
        noindex=max(noindex,abs(r+A*C/D*t))
        tests+=1
        points+=k+l
    assert correct<1e-9 and plane>.01 and noindex>.01
    print('skew pairs, primitive rows',tests,points)
    print('residual, using plane primitivity, dropping index',correct,plane,noindex)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(535,'TheIndexInTheFourierSign')
