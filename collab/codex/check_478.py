"""Closed polytope cover for the five ordered slots in 477.
All coordinates are multiplied by 10^6.  The seven independent
variables are a,b,k,p,e,j,c, and d=10^6-a-b-c-k.
"""
from collections import Counter
from itertools import product
from math import gcd
from check_457 import M,Form,domain,dot

_,_,original=domain(5)
# check_457 names the five positions x,y,z,a,b, in this order.
keys="abc/c/B bcd/b/BE kd/d/B kd/d/BE kc/c/B abd/d/B b/b/D c/c/D d/d/DE ad/d/VE ac/a/V".split()
keys+=("ad/D0/307 ad/D1/307 ad/D1/398 ad/D1/389 ab/D0/307 ac/D0/307 ac/D1/389 "
       "bd/D0/398 cd/D0/307 bc/D0/307 bc/D2/307 cd/D1/398 cd/D0/398 k/V0/389 "
       "k/D2/398 ab/D2/307 k/D1/307 cd/D1/307 k/D1/389").split()
allrows={k.translate(str.maketrans("xyzab","abkcd")):v for k,v in original.items()}
allrows={k:allrows[k] for k in keys}
a,b,k,p,e,j,c=[Form(int(i==h) for i in range(8)) for h in range(7)]
d=M-a-b-c-k
q=p+e
data=[a-139380,b-a,c-b,d-c,k-d,k-274750,346640-k,
      c+d-374600,q-138880-c-d,q+200-k-d,q+200-b-c-d,277400-d,
      q-529000,562500-q,500000-p,62500-e,p-466500,p-2*j]


def branch(i):
    short=[21*a+300-M-4*p-e] if i<4 else [142840-a,14*a+200-4*p-e]
    start=[3*b-p,3*j+1500-p] if i%2==0 else [p-3*b,j+500-b]
    pair=[d+k-502000] if i%4<2 else [a+b+c-502000]
    return data+short+start+pair


def add(key,*ff):
    allrows[key]=tuple(dict.fromkeys(z.canonical() for z in ff))


def dilate(name,s,n):
    f=n-p
    h=2*q+f-M
    for u,v in ((1,3),(47,100)):
        # alpha = u*f/v, lambda = 133600, margin 100.
        t=u*f
        add(name+str(u),t-100*v,v*(f-100)-2*t,v*(133500-f),v*133500-3*t,
            v*(1999700-3*q-3*f)-3*t,v*(s-100)-8*t,v*(h-100)-4*t,v*(25*h-7*s-2500)-25*t,
            v*(9*(s-h)-1600)-23*t,v*(8*q-4*M-s-400)-6*t,
            v*(s-2*f-h-100)+t,v*(q-2*h-100)-t,
            v*(4*q+2*s-M-5*f-8*h-400)+t,2*(999900-q-f)-3*s,v*(2999600-4*q-5*f-2*s)+t)


dilate('dk',d,k+d)
dilate('ck',c,k+c)
dilate('abd',d,a+b+d)
dilate('abc',c,a+b+c)
add('reachd0',300000-d,b+1999500-4*d-e-2*p,b+1499500-2*d-e-2*p,
    d-e-j-800,999200-3*d-e-j,499200-d-e-j,p-3*(j+600))
add('region',a-145000,155000-c,k-286200,301500-k,d-253800,271100-d,
    a+d-403000,416900-c-d,p-493200,e-55400)


def clip(vertices,f,tag):
    inside={}
    pos=[]
    neg=[]
    facets={}
    for i,(v,mask) in enumerate(vertices.items()):
        val=dot(f,v)
        if val>0:
            pos.append((v,mask,val))
            inside[v]=mask
        elif val<0:
            neg.append((v,mask,val))
        else:
            inside[v]=mask|tag
        r=mask
        while r:
            t=r&(-r)
            facets[t]=facets.get(t,0)|(1<<i)
            r-=t
    if not pos or not neg:return inside
    d=len(pos[0][0])-1
    for v,m,r in pos:
        for w,n,s in neg:
            meet=m&n
            if meet.bit_count()<d-1:continue
            # The minimal face containing v,w has just these two vertices.
            fs=meet
            shared=-1
            while fs:
                t=fs&(-fs)
                shared&=facets[t]
                fs-=t
            if shared.bit_count()!=2:continue
            a=tuple(r*y-s*x for x,y in zip(v,w))
            g=gcd(*a)
            pt=tuple(x//g for x in a)
            assert pt[-1]>0 and dot(f,pt)==0
            inside[pt]=meet|tag
    return inside

def vertices_of(hyp,dim=7):
    vertices={v+(1,):sum(1<<(2*i+int(x>0)) for i,x in enumerate(v))
              for v in product((0,M),repeat=dim)}
    bit=1<<(2*dim)
    for f in hyp:
        vertices=clip(vertices,f,bit)
        bit*=2
    return vertices,bit


def prove(vs,bit,rows,stat):
    if not vs:return 'empty'
    stat['calls']+=1
    pos={}
    rrs={}
    n=len(vs)
    best=None
    nfull=(1<<n)-1
    for key,rr in rows.items():
        fails=0
        ls=[]
        for f in rr:
            if f not in pos:
                pos[f]=sum((1<<i) for i,v in enumerate(vs) if dot(f,v)<0)
            sel=pos[f]
            if sel==nfull or (sel and not any(dot(f,v)>0 for v in vs)):
                break
            if sel:
                ls.append(f)
                fails|=sel
        else:
            if not ls:
                stat['leaves']+=1
                stat[key]+=1
                return key
            rrs[key]=ls
            score=(10*fails.bit_count()+len(ls)*n,len(ls),key)
            if best is None or score<best:best=score
    if best is None:
        raise AssertionError(('uncovered',len(vs),next(iter(vs))))
    key=best[-1]
    tests=sorted(rrs[key],key=lambda f:pos[f].bit_count(),reverse=True)
    actions=[]
    for f in tests:
        if not vs:break
        if all(dot(f,v)>=0 for v in vs):continue
        outside=clip(vs,-f,bit)
        inside=clip(vs,f,bit)
        bit*=2
        sub=prove(outside,bit,{i:r for i,r in rrs.items() if key!=i},stat)
        actions.append((f,sub))
        vs=inside
    if vs:
        assert all(dot(f,v)>=0 for f in allrows[key] for v in vs)
        stat['leaves']+=1
        stat[key]+=1
        out=key
    else:
        out='empty'
    for f,sub in reversed(actions):
        out=(f,out,sub)
    return out


def trees():
    for i in range(8):
        hyp=branch(i)
        vs,bit=vertices_of(hyp)
        assert all(dot(f,v)>=0 for f in hyp for v in vs)
        stat=Counter()
        tree=prove(vs,bit,allrows,stat)
        yield i,len(vs),stat,tree


def finite():
    from fractions import Fraction as Q
    from random import Random
    from check_470 import new_lines
    from check_476 import step
    res=[]
    for i,n,stat,tree in trees():
        res.append((n,stat['leaves'],stat['region']))
        if i==7:assert tree=='empty'
    assert res==[(84,5,0),(150,37,7),(102,9,0),(56,5,0),
                 (66,2,0),(122,9,0),(14,1,0),(0,0,0)]
    print('vertices, leaves, residual',res)
    # Compare each scaled dilation row with the original inequalities.
    rng=Random(478)
    tested=passed=0
    for _ in range(1500):
        pt=[rng.randint(139380,175000),rng.randint(139380,180000),
            rng.randint(274750,330000),rng.randint(477000,500000),
            rng.randint(50000,62500),rng.randint(140000,250000),
            rng.randint(150000,225000),1]
        for name,s,n in [('dk',d,d+k),('ck',c,c+k),('abc',c,a+b+c),('abd',d,a+b+d)]:
            ss,nn,pp,qq=(Q(dot(f,pt),M) for f in (s,n,p,q))
            for u,v in [(1,3),(47,100)]:
                alpha=(nn-pp)*u/v
                rr=list(new_lines(ss,nn,qq,nn-pp))
                ok=all(t+alpha*sl<=Q(-1,10000) for t,sl,_ in rr)
                hit=all(dot(f,pt)>=0 for f in allrows[name+str(u)])
                assert ok==hit
                tested+=1
                passed+=int(ok)
    print('dilation tests',tested,'passed',passed)
    gone=[]
    left=[]
    for label,pt,*_ in step():
        xx,yy,zz,ww,pp,ee=pt
        if ww<Q('.3746'):left.append(label)
        else:
            assert not (Q('.145')<=xx<=yy<=Q('.155') and Q('.2862')<=zz<=Q('.3015')
                        and Q('.403')<=ww<=Q('.4169') and pp>=Q('.4932'))
            gone.append(label)
    print('long parents removed',gone,'left',left)
    assert len(gone)==9 and len(left)==12


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(478,'LongFiveCover')
