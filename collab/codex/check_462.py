"""Budget checks for 434--437, with no floating-point tests."""
from fractions import Fraction as Q
from itertools import product, combinations_with_replacement


def margins():
    for (x,y,z),p,u,g in product(combinations_with_replacement((22999,23001),3),
                                (49999,50000),(6249,6250),(0,510)):
        x,y,z,p,u,g=[Q(i,100000) for i in (x,y,z,p,u,g)]
        q=p+u
        a=Q('.016')
        f=1-y-z-p-g
        h=2*q+f-1
        H=h+a
        d=Q(25,32)
        r=x-h
        D=f-a
        diag=x-2*D-H
        same=d*(x+r)-x
        cross=d*(x+r+a)-x
        cross2=a+d*(x+r-a)-x
        yield (diag,same,cross,cross2,f-2*a,Q('.017')-a,x/2-Q(7,64)*(1+f))


def finite():
    rows=list(margins())
    mins=[min(c) for c in zip(*rows)]
    print('vertices',len(rows),'minimum margins',*[float(x) for x in mins])
    assert all(a>=Q(b) for a,b in zip(mins,('.00092','.00035','.012','.003','.0028','.001','.001')))
    assert mins[1]==Q(".0004475")
    assert Q(25,32)*(Q('.22999')+Q('.0649'))-Q('.23001')>Q('.00035')
    loss=Q('.0003')
    assert min(mins)>loss
    assert mins[0]-loss>=Q('.0005')
    assert (mins[0]-loss)/2-Q('.0001')>=Q('.00015')
    trials=0
    for C,B,n in product((2,15,140,500),(1,15,270,620),range(1,101)):
        D=(C+B+2)*n
        assert C+1-Q(D,n)==-B-1
        trials+=1
    print('tail exponents',trials)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(462,'DilationLossBudget')
