"""All rational vertices for the short-prime transfer, including the weighted first column."""
from itertools import combinations
from fractions import Fraction as Q

def solve(rows):
    a=[[Q(x) for x in v] for v in rows]
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None:return
        a[j],a[k]=a[k],a[j]
        a[j]=[x/a[j][j] for x in a[j]]
        for k in range(len(a)):
            if k==j:continue
            a[k]=[x-a[k][j]*y for x,y in zip(a[k],a[j])]
    return tuple(r[-1] for r in a)


def vertices():
    # a*x+b*p+c*e+d*gamma <= rhs
    rows=[(1,0,0,0,'.14284'),(-1,0,0,0,'-.13938'),(0,1,0,0,'.5'),
          (0,0,1,0,'.0625'),(0,-1,-1,0,'-.53475'),(0,0,0,-1,0),
          (-1,0,1,1,0),(14,-4,-1,0,'-.0002')]
    out=set()
    for frame in combinations(rows,4):
        pt=solve(frame)
        if pt and all(sum(u*x for u,x in zip(row,pt))<=Q(row[-1]) for row in rows):
            out.add(pt)
    return out


def costs(pt):
    x,p,e,g=pt
    t=Q(7,64)
    q=p+e
    h=x+p+q-1
    r=2*x-h
    f=x-e
    a=3*x+q-1
    assert f<=r<=x-Q('.007') and f+h<=2*x
    assert 7*x+e-1>=Q('.01041')
    assert 2*a+2*r+f/2-3*x/2==7*x-2*p-e/2
    assert 2*a+f+r-x==7*x-1
    return (2*t*(h+2*x)-h,2*h-p,
            a+t-x+(h-x)/2+t*(f-g),a+t+g-2*x+h/2+t*(f-g),
            2*a+2*t*(f-g),2*a+r-x/2,2*a+2*r+g/2-3*x/2,2*a+g+r-x)


def finite():
    pts=vertices()
    tops=[max(row) for row in zip(*(costs(v) for v in pts))]
    assert all(a<=Q(b) for a,b in zip(tops,(
        '-.05','-.089','-.0024','-.00227','-.000385','-.00904','-.0001','-.00012')))
    print('vertices',len(pts),'maxima',*(float(z) for z in tops))
    x,p,e,g=map(Q,('.14284','.5','.0625','0'))
    bad=costs((x,p,e,g))[5]+Q(7,32)*(x-e)
    assert bad==Q('.008534375') and (x,p,e,g) in pts
    print('loss if all terms charged',float(bad))
    assert 6*x+2*Q('.53475')+Q(7,96)<=Q('1.9997')


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(456,'ShortPrime14284')
