from itertools import product
from check_555 import wave
from check_560 import centered


def transform(a):
    r=len(a)
    return [sum(wave(-i*j,r)*x for j,x in enumerate(a))/r for i in range(r)]


def inverse(a):
    r=len(a)
    return [sum(wave(i*j,r)*x for j,x in enumerate(a)) for i in range(r)]


def project(a,p,mask):
    r=len(a)
    q=r//p
    kernel=[sum(wave(i*b,p) for b in mask)/p for i in range(p)]
    return [sum(kernel[j]*a[(x-j*q)%r] for j in range(p)) for x in range(r)]


def norm(a):
    return sum(abs(x)**2 for x in a)


def sub(a,b):
    return [x-y for x,y in zip(a,b)]


def finite():
    err=0.
    total=0
    for p,q in product((7,11),(13,17)):
        r=p*q
        U=centered(r)[2]
        U[0]=0
        a=transform(U)
        for m,n in ((0,1),(2,0),(1,3)):
            I={j%p for j in range(-m,m+1)}
            J={j%q for j in range(-n,n+1)}
            A=project(U,p,I)
            B=project(U,q,J)
            D=project(A,q,J)
            out=[u-x-y+z for u,x,y,z in zip(U,A,B,D)]
            F=inverse([x if j%p not in I and j%q not in J else 0
                       for j,x in enumerate(a)])
            err=max(err,max(map(abs,sub(out,F))))
            assert norm(out)<=norm(U)*(1+1.e-10)
            assert norm(out[::p])<=2*norm(U[::p])+2*len(I)/p*norm(U)+1.e-8
            assert norm(out[::q])<=2*norm(U[::q])+2*len(J)/q*norm(U)+1.e-8
            for x in range(r):
                assert p*abs(A[x])<=len(I)*sum(U[x%q::q])+1.e-9
                assert r*abs(D[x])**2<=len(I)*len(J)*norm(U)+1.e-8
                total+=1
    print('points, max projection error',total,err)
    assert err<1.e-8
    for z,s,q in product((289950,290050),(299890,300185),(562400,562500)):
        f=z+s-q
        h=z+s+q-1000000
        assert 108000+f+h-z<=-1380
        assert 108000+h-s<=-39155
        assert 108000+2*h-z-s<=-176370
    print('endpoints',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(561,'DeletingAdditiveClassesAtBothPrimes')
