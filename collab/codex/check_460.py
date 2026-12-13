"""Verify the competing cost bounds in 460 using integers and rational vertices."""
from fractions import Fraction as Q
from itertools import combinations,product
from check_456 import solve


def vertices():
    rows=[(-1,0,0,0,'-.14284'),(1,0,0,0,'.14582'),(0,1,0,0,'.5'),
          (0,0,1,0,'.0625'),(0,-1,-1,0,'-.529'),(0,0,0,-1,0),
          (-1,0,1,1,0),(21,-4,-1,0,'.9999')]
    out=set()
    for frame in combinations(rows,4):
        pt=solve(frame)
        if pt and all(sum(u*x for u,x in zip(row,pt))<=Q(row[-1]) for row in rows):
            out.add(pt)
    return out


def costs(pt):
    x,p,e,g=pt
    q=p+e
    t=Q(7,64)
    f=x-e
    a=3*x+q-1
    h=x+p+q-1
    r=2*x-h
    assert 2*a+(5*r+2*f-4*x)/3==(21*x-1-4*p-e)/3
    assert Q('.07688')<=f<=r<=x-Q('.014')
    assert r>=Q('.0803')
    assert f+h<=2*x
    return (1+f-8*x,2*t*(h+2*x)-h,2*h-p,2*a,2*a+(5*r+2*g-4*x)/3)


def finite():
    pts=vertices()
    tops=[max(row) for row in zip(*(costs(v) for v in pts))]
    print('vertices',len(pts),'maxima',*[float(z) for z in tops])
    assert all(a<=Q(b) for a,b in zip(tops,('-.028','-.05','-.083','-.00008','-1/30000')))
    cnt=0
    for N in (6,10,18,28,40):
        S=N*N
        for R in range(1,N+1):
            for G in (1,(R+1)//2,R):
                vlist=sorted(set([1,2,G,R,N,S//R,max(1,S//R//2)]))
                for v in vlist:
                    X=v*R
                    B=Q(R**5*G**2,S**2)
                    A=Q(R*R*G,S)
                    D=Q(G*R,X)
                    E=Q(R**4*X*G,S*S)
                    F=Q(R*R*X*X*G,S*S)
                    assert A**3<=B
                    assert E*D==B
                    assert F*D**2<=B
                    assert min(D**2,E)**3<=B*B
                    assert min(D**2,F)**3<=max(1,B*B)
                    cnt+=1
    print('competing cost triples',cnt)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(460,'MixedDualRange')
