"""Fourth powers restricted in one prime coordinate."""
from itertools import product,permutations
from cmath import exp
from math import pi


def finite():
    u,A,P,H=13,102,4,2
    abc=[j for j in range(-H,H+1) if j]
    S=(23,29,31,37,41,43)
    err=0.
    rowcount=hit=off=pos=0
    book={}
    for r in S:
        c=u*r
        add=[exp(2j*pi*k/c) for k in range(c)]
        ss=[s for s in S if s!=r]
        table={(s,a):(a+1j*(s%5))/5 for s in ss for a in abc}
        for s,t in product(ss,repeat=2):
            for i,j in product(range(-2*H,2*H+1),repeat=2):
                k=i*t+j*s
                if s!=t and k==0:
                    assert i==j==0
                if k and k%r==0:
                    book.setdefault((s,t,i,j),set()).add(r)
        for l in range(-P,P+1):
            if l==0: continue
            x0=-A*pow(l,-1,u)%u
            val=0
            for j in range(r):
                x=x0+u*j
                z=[sum(table[s,a]*add[a*x*pow(s,-1,c)%c] for a in abc).real for s in ss]
                p,q,b,d=[sum(x**i for x in z) for i in range(1,5)]
                f=sum(w*y*t*v for w,y,t,v in permutations(z,4))
                err=max(err,abs(p**4-6*p*p*q+3*q*q+8*p*b-6*d-f))
                assert p**4<=2*f+126*q*q+1e-7
                val+=sum(abs(sum(table[s,a]*add[a*x*pow(s,-1,c)%c] for a in abc))**2
                         for s in ss)**2
                pos+=1
            full=0j
            for s,t in product(ss,repeat=2):
                for a,b,h,k in product(abc,repeat=4):
                    w=(a-b)*pow(s,-1,c)+(h-k)*pow(t,-1,c)
                    if w%r:continue
                    full+=r*table[s,a]*table[s,b].conjugate()*table[t,h]*table[t,k].conjugate()*add[w*x0%c]
                    hit+=1
                    off+=int((a-b)*t+(h-k)*s!=0)
            err=max(err,abs(full-val))
            rowcount+=1
    assert err<1e-7
    print('rows, positions, frequency hits, nonzero witnesses, largest number of primes, error',
          rowcount,pos,hit,off,max(map(len,book.values())),err)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(584,'FourthMomentOnInverseRows')
