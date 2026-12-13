"""Exact half-space clipping for the three covers of note 457 (no external solver)."""
from itertools import combinations,product
from math import gcd
from collections import Counter

M=10**6


class Form(tuple):
    def __add__(a,b):
        if isinstance(b,int):return Form(a[:-1]+(a[-1]+b,))
        return Form(x+y for x,y in zip(a,b))
    __radd__=__add__
    def __mul__(a,b):return Form(x*b for x in a)
    __rmul__=__mul__
    def __neg__(a):return a*(-1)
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def canonical(a):
        m=gcd(*a) or 1
        return Form(x//m for x in a)


def domain(size,side=0):
    dim=size+2
    basis=[Form(int(i==h) for i in range(dim+1)) for h in range(dim)]
    x,y,z,p,e,j=basis[:6]
    w=M-x-y-z
    q=p+e
    restrictions=[x-139380,142840-x,y-x,z-y,w-z,277400-y,600000-y-w,
                  q+210-x-w,q+210-y-z,q-534750,562500-q,500000-p,62500-e,p-466500,
                  14*x+200-4*p-e,j-x+800,p-2*j]
    if size==4:
        restrictions+=[374600-w,(x+w if side==0 else y+z)-512000]
        xs=[x,y,z,w]
    else:
        a=basis[6]
        b=w-a
        restrictions+=[w-374600,q+500-y-w,a-139380,b-a,q+200-z-b,q+200-x-y-b,
                       277400-b,z-274750,346640-z]
        xs=[x,y,z,a,b]
    lists={}
    def add(k,*f):
        lists[k]=tuple(dict.fromkeys(z.canonical() for z in f))
    if size==4:
        t=y+e
        add('start',300000-t,x+1999500-4*t-e-2*p,x+1499500-2*t-e-2*p,
            t-e-j-800,999200-3*t-e-j,499200-t-e-j,p-3*(j+600))
    def mark(k,h,f):
        a=2*q+f-M
        z=134*(999800-q-f)-201*h
        add(k,f-150,999800+h-3*f-2*q,2999200-4*q-5*f-2*h,
            z,z-10*h+27*a,z-20*h+67*a)
    for length in (1,2,3):
        for inds in combinations(range(size),length):
            n=sum(xs[i] for i in inds)
            key=''.join('xyzw'[i] if size==4 else 'xyzab'[i] for i in inds)
            for i in inds:
                h=xs[i]
                name=key+('/' + ('xyzw' if size==4 else 'xyzab')[i])
                for l,u in (('B',p),('BE',q),('D',j),('DE',j+e),('V',p-j),('VE',q-j)):
                    mark(name+'/'+l,h,n-u)
            if length==3:continue
            for l,u in (('D',j),('V',p-j)):
                for tp,r,g in (('0',0,0),('1',0,e),('2',e,0)):
                    t=u+g
                    b=n+r
                    k=key+'/'+l+tp
                    f=(999800-n-q,b+t-q-150,999800-2*b-t,1999800-2*b-2*t-q)
                    add(k+'/398',*f,995000-b-q,250000-t)
                    add(k+'/307',*f,96*(1999800-b-q-4*t)-7*M,
                        96*(3*(1999800-b-q)-8*t-M)-21*M)
                    add(k+'/389',*f,t+2*b+2*q-2*M,3*(q-b)-2*t,
                        1999800-b-q-4*t,1499800-b-q-2*t,17*999800-62*t,17*499800-28*t)
    return dim,[r.canonical() for r in restrictions],lists

CHAINS=[["w/D1/398","w/D0/307"],["yz/y/B","z/D2/398","w/D1/389","yw/y/BE","xy/D0/398","xy/D2/398","xy/D1/398","start","xy/V0/389"],["ab/D1/398","ab/D0/398","zb/b/B","z/D2/398","xb/D1/398","xy/D2/307"]]


def dot(f,x):
    return sum(a*b for a,b in zip(f,x))


def cut(vertices,f,tag):
    """Intersect a bounded polytope with f>=0; active facets are integer bit masks."""
    inside={}
    pos=[]
    neg=[]
    for v,mask in vertices.items():
        value=dot(f,v)
        if value>0:
            pos.append((v,mask,value))
            inside[v]=mask
        elif value<0:
            neg.append((v,mask,value))
        else:
            inside[v]=mask|tag
    if not pos or not neg:return inside
    d=len(pos[0][0])-1
    for v,m,r in pos:
        for w,n,s in neg:
            if (m&n).bit_count()<d-1:continue
            a=tuple(r*y-s*x for x,y in zip(v,w))
            g=gcd(*a)
            pt=tuple(x//g for x in a)
            assert pt[-1]>0 and dot(f,pt)==0
            inside[pt]=inside.get(pt,0)|(m&n)|tag
    return inside


def polytope(dim,hyp):
    # Start with [0,1]^d in unscaled units and intersect the closed half-spaces.
    vertices={v+(1,):sum(1<<(2*i+int(x>0)) for i,x in enumerate(v))
              for v in product((0,M),repeat=dim)}
    bit=1<<(2*dim)
    for f in hyp:
        vertices=cut(vertices,f,bit)
        bit*=2
    return vertices,bit


def cover(vertices,bit,choices,stat):
    if not vertices:return
    stat['cells']+=1
    stat['max']=max(stat['max'],len(vertices))
    partial=[]
    for key,row in choices.items():
        tests=[]
        for f in row:
            values=[dot(f,v) for v in vertices]
            if min(values)>=0:continue
            if max(values)<=0:break
            tests.append((sum(k<0 for k in values),f))
        else:
            if not tests:
                stat['whole']+=1
                return
            partial.append((len(tests),sum(nt for nt,f in tests),key,tests))
    if not partial:
        # Either a missing piece or a lower-dimensional boundary. Always fail closed.
        v=next(iter(vertices))
        raise AssertionError((len(vertices),tuple(x/v[-1] for x in v[:-1])))
    _,_,k,tests=min(partial)
    other={a:b for a,b in choices.items() if a!=k}
    vs=vertices
    for _,f in sorted(tests):
        if not vs:return
        if all(dot(f,v)>=0 for v in vs):continue
        outside=cut(vs,-f,bit)
        inside=cut(vs,f,bit)
        bit*=2
        cover(outside,bit,other,stat)
        vs=inside
    stat['whole']+=bool(vs)


def finite():
    for (size,side),chain in zip(((4,0),(4,1),(5,0)),CHAINS):
        dim,hyp,rows=domain(size,side)
        vertices,bit=polytope(dim,hyp)
        assert vertices and all(dot(f,v)>=0 for f in hyp for v in vertices)
        stat=Counter()
        print('branch',size,side,'vertices',len(vertices))
        cover(vertices,bit,{k:rows[k] for k in chain},stat)
        print('cover',dict(stat))


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(457,'LowerModulusCover')
