"""Full continuous alpha test using 468 and 469 on each candidate of 463."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as Q
from check_463 import after, samples, goal, lam, solve, would_pass, lines


def new_lines(s,n,q,f,l=lam):
    h=2*q+f-1
    # Keep the arithmetic costs and first three parts of 441 (2).
    for b,m,k in lines(s,n,q,f,l):
        if k=='M':break
        yield b,m,k
    yield -s,8,'p8'
    yield -h,4,'p4'
    yield Q(7,25)*s-h,1,'theta'
    yield Q(9,16)*(h-s),Q(23,16),'short'
    yield s/4-(2*q-1),Q(3,2),'div'
    base=q+f+3*s/2-1
    yield base,0,'off'
    yield base+(1+f)/4-s,-Q(1,4),'index'


def windows(pt,l=lam):
    *xs,p,e=pt
    q=p+e
    for size in (2,3):
        for idx in combinations(range(len(xs)),size):
            n=sum(xs[i] for i in idx)
            for i in idx:
                s=xs[i]
                if s>Q('.43'):continue
                for k,f in (('b',n-p),('q',n-q)):
                    if f<=0:continue
                    tag=''.join('xyzw'[j] for j in idx)+'/'+'xyzw'[i]+'/'+k
                    rows=list(new_lines(s,n,q,f,l))
                    yield tag,rows


def result(pt,l=lam):
    return min((solve(rr),tag) for tag,rr in windows(pt,l))


def coverage():
    for label,pt,gg in samples():
        if after(pt)!='-':continue
        (t,lo,hi,keys),tag=result(pt)
        yield label,pt,gg,t,lo,hi,keys,tag


def band(s,n,q,f,l=lam,m=-goal):
    h=2*q+f-1
    if max(f-l,q+f-n-l,q+f+3*s/2-1)>-m:
        return None
    lo=max(m,2*f+h-s+m,5*f+8*h-4*q+1-2*s+4*m,
           4*q+5*f+2*s-3+4*m)
    hi=min((f-m)/2,(l-m)/3,Q(2,3)-q-f-m,q-2*h-m,(s-m)/8,
           (h-m)/4,h-7*s/25-m,(9*(s-h)-16*m)/23,
           Q(2,3)*(2*q-1-s/4-m))
    if lo<=hi:
        return lo,hi


def table():
    for label,pt,gg,t,lo,hi,keys,tag in coverage():
        if t>goal:continue
        x,y,z,w,p,e=pt
        assert tag=='yz/y/b'
        v,w2=band(y,y+z,p+e,y+z-p)
        print('| {} | {:.7f} | {:.7f} | {:.7f} |'.format(label,float(v),float(w2),float(-t)))


def finite():
    from random import Random
    rng=Random(470)
    yes=0
    for _ in range(10000):
        s=Q(rng.randint(16000,40000),100000)
        n=Q(rng.randint(42000,63000),100000)
        q=Q(rng.randint(52900,56250),100000)
        f=n+Q(rng.randint(0,6250),100000)-q
        rr=list(new_lines(s,n,q,f))
        b=band(s,n,q,f)
        assert bool(b)==would_pass(rr,set())
        if b:
            low,high=b
            assert max(u+m*low for u,m,_ in rr)==goal
            assert max(u+m*high for u,m,_ in rr)==goal
            yes+=1
    seen=Counter()
    for label,pt,gg,t,lo,hi,keys,tag in coverage():
        x,y,z,w,p,e=pt
        seen[label[:2],t<=goal]+=1
        assert (t<=goal)==bool(band(y,y+z,p+e,y+z-p))
    print('interval checks',10000,'nonempty',yes,'coverage',dict(seen))
    assert seen=={('31',True):10,('31',False):10,('47',True):12,('47',False):13}
    for v,t0 in (((150,260,290,300),Q(1,400)),((156,267,287,290),Q(3,400)),
                 ((150,150,290,410),Q(1,40)),((230,230,230,310),-Q(1,300))):
        pt=tuple(Q(k,1000) for k in v)+(Q(1,2),Q(1,16))
        a,b=result(pt)
        assert a[0]==t0
        print(v,a[0],b)


if __name__=='__main__':
    import sys
    if '--table' in sys.argv:
        table()
    else:
        from check_296 import run_lean
        finite()
        run_lean(470,'RefinedDilation')
