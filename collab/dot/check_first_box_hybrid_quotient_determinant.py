from fractions import Fraction as F
from itertools import product
from math import gcd

def finite():
    affine=crt=left=0
    for n1,n2,delta,B in product(range(-8,9),range(-8,9),range(-18,19),(2,5,9)):
        if not n1 or not n2 or gcd(n1,n2)!=1:
            continue
        sol=[(i,j) for i,j in product(range(-B,B+1),repeat=2) if n1*j-n2*i==delta]
        assert len(sol)<=1+2*B//max(abs(n1),abs(n2))
        affine+=1
    for p0 in (11,13,17):
        for d,v1,v2,p1,m1,m2 in product(range(1,p0),range(-2,3),range(-2,3),
                                        (1,2,3),(-3,-1,1,2),(-2,-1,1,3)):
            v0=(v1+p1*m1*pow(d,-1,p0))%p0
            if (v0-v2)%p0==0:
                continue
            p2=d*(v0-v2)*pow(m2,-1,p0)%p0
            assert p2
            assert (v0-v1)%p0
            ck=-p1*m1*(v2-v0)*pow((m2*(v0-v1))%p0,-1,p0)%p0
            assert ck==p2
            crt+=1
    for d,a in product(range(2,22),range(1,45)):
        if gcd(d,a)!=1:
            continue
        ok=[(v,p,(a-d*v)//p) for v,p in product(range(-5,6),(2,3,5,7,11))
            if gcd(d,p)==1 and a!=d*v and (a-d*v)%p==0]
        for v,p,m in ok:
            assert gcd(m,d)==1
            for vp,pp,mp in ok:
                if p==pp:
                    continue
                assert (v-vp)%gcd(m,mp)==0
                left+=1
    da1,da2=(17,61),(31,214)
    ps=((11,13,37),(19,23,41))
    vs=((1,-1,-16),(2,-2,-5))
    ns=[[a-d*v for v in vv] for (d,a),vv in zip((da1,da2),vs)]
    assert all(gcd(d,a)==1 for d,a in (da1,da2)) and gcd(da1[0],da2[0])==1
    assert all(n%p==0 for nrow,prow in zip(ns,ps) for n,p in zip(nrow,prow))
    assert min(abs(x-y) for x,y in product(*ns))==36
    m=[[n//p for n,p in zip(nrow,prow)] for nrow,prow in zip(ns,ps)]
    assert m[0][0]*m[1][1]-m[0][1]*m[1][0]==0 and m[0][:2]!=m[1][:2]
    return affine,crt,left

def corners():
    allrows=[]
    for z,s,q,g in product(map(F,('.28995','.29005')),
                           map(F,('.29989','.300185')),
                           map(F,('.5624','.5625')),
                           map(F,('.2895','.29010'))):
        h=z+s+q-1; v=s-h; d=h+2*s-g; a=3*s-g
        U=d+a; w=v+F('.0032'); dy=F('.0162')
        def nt(E): return (E-7*s-4*v)/2
        allrows.append(tuple(nt(E) for E in (U+2*w+6*v+s+dy,U+w+5*v+2*s+dy,a+U+w+4*v)))
        assert v+dy<s and v+dy<z
    det0=tuple(max(col) for col in zip(*allrows))
    assert det0==tuple(map(F,('-.056725','-.0558825','-.132465'))),det0
    small=tuple(x+F('.099')/2 for x in det0)
    assert small==tuple(map(F,('-.007225','-.0063825','-.082965'))),small
    return tuple(map(float,det0)),tuple(map(float,small))

if __name__=='__main__':
    print('affine quotient directions, prime CRT, true gcd checks:',finite())
    print('exact zero and actual small determinant exponents:',corners())
