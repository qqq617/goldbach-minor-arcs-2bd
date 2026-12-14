"""Closed polytope cover for the five ordered slots in a split of a short parent.
All coordinates are multiplied by 10^6.  The seven independent
variables are a,b,k,p,e,j,c, and d=10^6-a-b-c-k.
"""
from collections import Counter
from check_478 import clip,vertices_of
from check_457 import M,Form,domain,dot

_,_,original=domain(5)
# check_457 names the five positions x,y,z,a,b, in this order.
allrows={k.translate(str.maketrans("xyzab","abkcd")):v for k,v in original.items()}

a,b,k,p,e,j,c=[Form(int(i==h) for i in range(8)) for h in range(7)]
d=M-a-b-c-k
q=p+e
data=[a-139380,b-a,c-b,d-c,k-d,k-274750,354600-k,
      374600-c-d,q-138880-c-d,q+200-k-d,q+200-b-c-d,277400-d,
      q-529000,562500-q,500000-p,62500-e,p-466500,p-2*j]


def branch(i):
    if i==4:return data+[142840-a,14*a+200-4*p-e]
    short=[21*a+300-M-4*p-e]
    start=[3*a-p,3*j+1500-p] if i%2==0 else [p-3*a,j+500-a]
    pair=[d+k-502000] if i<2 else [a+b+c-502000]
    return data+short+start+pair


def add(key,*ff):
    allrows[key]=tuple(dict.fromkeys(z.canonical() for z in ff))


for name,col,h in [('ck',c,k),('bk',b,k),('bcd',b,c+d),('abc',a,b+c),('acd',c,a+d)]:
    f=col+h-p
    t=col+e
    cost=2*(999800-q-f)-3*t
    rr=[f-150,1999600-3*(q+f),999800-3*f-2*q+t]
    add(name+'/'+dict(ck='c',bk='b',bcd='b',abc='a',acd='c')[name]+'/B/418a',
        *rr,64*cost-7*M,64*(cost+t-250000)-7*M)
    add(name+'/'+dict(ck='c',bk='b',bcd='b',abc='a',acd='c')[name]+'/B/418b',
        *rr,96*cost-7*M,96*cost-7*M-128*(250000-t))

f=d+k-q
cost=2*(999800-q-f)-3*d
add('dk/d/BE/418a',f-150,1999600-3*(q+f),999800-3*f-2*q+d,
    64*cost-7*M,64*(cost+d-250000)-7*M)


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


dilate('acd/c/B.',c,a+c+d)
add('small',a+k-488050,511950-c-k,511950-b-c-d)

keys=("k/D1/307 ab/D2/307 bd/D1/398 ad/D0/307 bcd/b/BE ck/c/B/418a kd/d/B bk/b/B/418a "
      "small acd/c/B.1 bcd/b/B/418a k/D2/307 cd/D1/307 ad/D1/398 ad/D0/398 dk/d/BE/418a "
      "ck/c/B/418b kc/c/B ab/D1/389 ab/D0/307 cd/D0/307 ab/D1/398 ac/a/VE "
      "a/a/D abc/a/B/418b abc/c/B acd/c/B/418b bcd/b/B").split()
allrows={k:allrows[k] for k in keys}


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
    for i in range(5):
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
    res=[]
    for i,n,st,_ in trees():
        res.append((n,st['leaves'],st['small']))
    assert res==[(72,7,0),(186,16,2),(106,12,0),(104,7,0),(132,2,0)]
    print('vertices, leaves, impossible parent',res)
    rng=Random(481)
    counts=Counter()
    eps=Q(15,100000)
    for _ in range(1000):
        pt=[rng.randint(139380,180000),rng.randint(139380,190000),
            rng.randint(274750,354600),rng.randint(466500,500000),
            rng.randint(50000,62500),rng.randint(139380,250000),
            rng.randint(140000,200000),1]
        coords={t:Q(dot(z,pt),M) for t,z in zip('abcdkpe', [a,b,c,d,k,p,e])}
        qq=coords['p']+coords['e']
        for name,rows in allrows.items():
            if '/418' not in name and not name.endswith('.1'):continue
            n,s,r,*tag=name.split('/')
            nn=sum(coords[t] for t in n)
            ss=coords[s]
            ff=nn-(qq if r=='BE' else coords['p'])
            if tag:
                tau=ss+(coords['e'] if r=='B' else 0)
                g=max(0,Q(1,4)-tau)
                cost=Q(7,128)+g/2 if tag[0]=='418a' else Q(7,192)+2*g/3
                ok=(ff>=eps and max(3*(qq+ff)/2,3*ff+2*qq-tau,
                    qq+ff+3*tau/2+cost)<=Q(4999,5000))
                lab=tag[0]
            else:
                ok=all(u+ff*v/3<=Q(-1,10000) for u,v,_ in new_lines(ss,nn,qq,ff))
                lab='470'
            assert ok==all(dot(row,pt)>=0 for row in rows)
            counts[lab,ok]+=1
    print('independent comparisons',dict(counts))
    assert all(counts[lab,h] for lab in ['418a','418b','470'] for h in [True,False])


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(481,'ShortFiveCover')
