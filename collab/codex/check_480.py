"""Exact affine tests for 480, including the five-slot correction."""
from fractions import Fraction as Q
from check_457 import M,Form,dot
from check_478 import vertices_of
from check_479 import factor

gate=Q(1,48)
margin=Q(1,5000)


def choice(y,w,p,e,rho):
    q=p+e
    f=y+w+rho-q
    assert 0<=rho<=Q(1,16)
    assert f>=Q('.00015')
    if y>=Q('.189'):
        h=2*q+f-1
        assert 2*f+h-y<=-margin
        assert q+Q(5,4)*f+y/2<=Q('.75')-margin
        assert q+f+3*y/2+max(0,(10*y-27*h)/134,(20*y-67*h)/134)<=1-margin
    else:
        t=y+rho
        assert max(3*(q+f)/2,3*f+2*q-t,q+f+3*t/2+Q(7,192)+
                   Q(2,3)*max(0,Q(1,4)-t))<=1-margin


def intervals(y,w,p,e):
    q=p+e
    a=q-y-w+margin
    assert Q('.00005')<=a<=Q('.0416')<2*gate
    assert a+gate<=e-Q('.000066')
    for rho in (a,a+gate):choice(y,w,p,e,rho)
    return a


def vertices():
    # Coordinates are y,w,p,e.  The larger domain omits ordering and
    # the further restrictions retained in the independent physical grids.
    y,w,p,e=[Form(int(i==k) for i in range(5)) for k in range(4)]
    q=p+e
    n=y+w
    data=[500000-p,62500-e,q-529000,562500-q,p-466500,n-512000]
    cases=([y-142840,189000-y,354600-w,w-y],
           [y-189000,277400-y,354600-w,w-y],
           [y-253800,271100-y,w-290000,310000-w])
    counts=[]
    for case in cases:
        for low in (True,False):
            reg=data+case+[q+150-n]+([p+21100-n] if low else [n-p-21100])
            vs,_=vertices_of(reg,4)
            for v in vs:
                assert all(dot(f,v)>=0 for f in reg)
                pt=[Q(x,M*v[-1]) for x in v[:-1]]
                if low:choice(*pt,pt[-1])
                else:intervals(*pt)
            counts.append(len(vs))
    print('short and long polytopes',counts)


def long_column():
    x,e,p,t=[Form(int(i==k) for i in range(5)) for k in range(4)]
    base=[x-142840,250000-x,p-466500,500000-p,62500-e,p+e-529000,
          t-70000,140300-t]
    counts=[]
    for sign in (1,-1):
        reg=base+[sign*(x-e-t-200)]
        vs,_=vertices_of(reg,4)
        for pt in vs:
            xx,ee,pp,tt=(Q(dot(f,pt),M) for f in (x,e,p,t))
            v=xx if sign==1 else xx+ee
            assert v-tt-ee>=margin
            assert 3*v+ee+tt+max(0,Q('.5')-2*v)+max(0,v+2*pp-2*tt-1)<=1-margin
        counts.append(len(vs))
    print('complementary-product vertices',counts)


def integers():
    # Exact small analogue of the ordered two-slot correction, before
    # omitting the diagonal with repeated prime.
    count=diag=0
    for g in (4,6,9,13,16):
        rough=[not any(t<=g for t in factor(m)) for m in range(g**3)]
        for n in range(g+1,g**3):
            f=factor(n)
            pairs=sum(1 for u in range(g+1,n//(g+1)+1)
                      if n%u==0 and rough[u] and rough[n//u])
            eq=int(len(f)==2 and f[0]==f[1] and f[0]>g)
            assert 2*int(len(f)==1)==2*int(rough[n])-pairs-eq
            count+=1
            diag+=eq
    print('left identities',count,'with repeated prime',diag)


def examples():
    from check_476 import step
    rows=[]
    for label,pt,*_ in step():
        x,y,z,w,p,e=pt
        if w>=Q('.3746'):continue
        a=intervals(y,w,p,e)
        rows.append((label,round(float(a),7)))
    assert len(rows)==12
    print('diagnostic cutoffs',rows)
    for k,s in [('.0027',('.26','.30')),('.0057',('.267','.29'))]:
        a=intervals(Q(s[0]),Q(s[1]),Q('.5'),Q('.0625'))
        assert a==Q(k)
    v=max(Q('.15')+Q('.15'),Q('.29'))
    assert intervals(Q('.26'),v,Q('.5'),Q('.0625'))==Q('.0027')


def finite():
    vertices()
    long_column()
    integers()
    examples()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(480,'FreeIntegerRemainder')
