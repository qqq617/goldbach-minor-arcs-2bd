"""Parseval and arbitrary joint masks in all six coordinates."""
from cmath import exp
from itertools import product
from math import pi
from check_574 import samples,small_boxes


def unit_log(p):
    for v in range(1,p):
        t={pow(v,j,p):j for j in range(p-1)}
        if len(t)==p-1:
            return t
    raise ValueError(p)


def transform(p,mode):
    if mode=='m':
        D=unit_log(p)
        return [[exp(-2j*pi*((D.get(k,0)*j)%(p-1))/(p-1)) if k else 0j
                 for k in range(p)] for j in range(p-1)]
    return [[exp(-2j*pi*((k if mode=='a' or not k else pow(k,-1,p))*j%p)/p)
             for k in range(p)] for j in range(p)]


def both(B,C,E):
    a=[[sum(E[i][k]*row[i] for i in range(len(row))) for k in range(len(E[0]))]
       for row in B]
    return [sum(x*y for x,y in zip(t,v)) for t in a for v in C]


def finite():
    n=0
    masks=0
    err=0.
    for u,r,P,F in small_boxes():
        E=[[0j]*r for i in range(u)]
        for l,g,i,j in samples(u,r,P,F):
            E[i][j]=(1j)**(l-g)
        W=[[complex((i*j+i*j*j)%11,(i*i*j)%17)/17 for j in range(r)] for i in range(u)]
        val=sum(W[i][j]*E[i][j].conjugate() for i in range(u) for j in range(r))
        for d,e in product('am','ami'):
            X,Y=transform(u,d),transform(r,e)
            a,b=both(X,Y,W),both(X,Y,E)
            err=max(err,abs(sum(x*y.conjugate() for x,y in zip(a,b))/len(a)-val))
            I=sorted(range(len(a)),key=lambda i:abs(a[i]*b[i]),reverse=True)
            for h in (1,7,len(a)//4):
                lhs=sum(abs(a[k]*b[k]) for k in I[:h])**4
                rhs=(sum(abs(x)**2 for x in a)**2)*sum(abs(x)**4 for x in b)*h
                assert lhs<=rhs*(1+1e-10)
                masks+=1
            n+=len(a)
    assert err<1.e-9
    print('joint frequencies, masks, maximum Parseval error',n,masks,err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(577,'JointFrequencyMasksOnTheSample')
