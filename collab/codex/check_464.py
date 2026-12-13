"""Exact forward and inverse frequency collisions in 464."""
from collections import defaultdict, Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd


def finite():
    cnt=Counter()
    for s,L,d,U in product((43,101,197),((3,5),(5,7),(7,11,13)),(1,2,5,7,11),(1,4,10)):
        if gcd(s,d)>1:continue
        for A,B in ((L,L),(L,(1,)),((1,),(1,))):
            data=defaultdict(lambda:(defaultdict(list),defaultdict(list)))
            for a,b,u,r in product(A,B,range(U,2*U),range(-9,10)):
                v=2
                if gcd(v*r,b*s)>1 or gcd(a,b)>1:continue
                hit=b>1 and d*u%b==0
                c=s if hit else b*s
                w=d*u//b if hit else d*u
                num=a*w
                x=Q((num*pow(v*r,-1,c))%c,c)
                y=Q((v*r*pow(num,-1,c))%c,c)
                assert x.denominator==y.denominator==c
                assert x==Q((a*d*u*pow(v*r,-1,b*s))%(b*s),b*s)
                assert (x.numerator*y.numerator-1)%c==0
                if hit and d%b:assert u%b==0
                key='du' if hit and d%b else (b if hit else 'regular')
                rec=(a,u//b if key=='du' else u,r,b)
                for j,z in enumerate((x,y)):data[key][j][z].append(rec)
                cnt['labels']+=1
                cnt['removed_by_u']+=int(key=='du')
                cnt['removed_by_d']+=int(hit and d%b==0)
            for key,pair in data.items():
                assert sorted(map(len,pair[0].values()))==sorted(map(len,pair[1].values()))
                for group in pair:
                    keys=sorted(group)
                    for x,y in zip(keys,keys[1:]+[1+keys[0]]):
                        assert y-x>=Q(s,x.denominator*y.denominator)
                        cnt['gaps']+=1
                    for tags in group.values():
                        for (a,u,r,b),(aa,uu,rr,bb) in product(tags,repeat=2):
                            if key=='regular':assert b==bb
                            assert (a*u*rr-aa*uu*r)%s==0
                            cnt['pairs']+=1
                            cnt['repeated']+=int((a,u,r,b)!=(aa,uu,rr,bb))
    print(dict(cnt))
    assert cnt['repeated'] and cnt['removed_by_d'] and cnt['removed_by_u']


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(464,'DilationPhaseSpacing')
