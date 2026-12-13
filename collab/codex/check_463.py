"""Exact minimax over real dilation exponents on the two diagnostic samples."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from check_441 import dilation
from check_445 import reduced, gap

goal=-Q('.0001')
lam=Q('.1336')


def lines(s,n,q,f,l=lam):
    """Yield (cost at zero, slope, name) for each affine test in 440,441."""
    h=2*q+f-1
    base=q+f+3*s/2-1
    z=(1+f)/4-s
    b0=max(0,(10*s-27*h)/134,(20*s-67*h)/134)
    yield Q(0),-1,'a'
    yield -f,2,'P'
    yield f-l,0,'f'
    yield -l,3,'L'
    yield q+f-n-l,0,'t'
    yield q+f-Q(2,3),1,'C'
    yield -h,3,'h'
    yield h-s,1,'H'
    yield Q(7,32)*(s+h)-h,0,'K'
    yield 2*f+h-s,-1,'D'
    yield 2*h-q,1,'J'
    yield Q(5,4)*f+2*h-q+Q(1,4)-s/2,-Q(1,4),'U'
    yield base+max(0,z)+b0,0,'M'
    for u,k,name in ((0,0,'X'),(-h,Q(71,32),'A'),(Q(9,16)*(h-s),Q(23,16),'R'),
                     ((5*f-9*h+5*s)/6,1,'E')):
        yield base+Q(u)/2,Q(k)/2,name
        yield base+Q(u)/2+z,Q(k)/2-Q(1,4),name+'+'
    yield base+(2*f-3*h+2*s)/6,Q(1,2),'V'


def solve(rows):
    # alpha>=0 and each cost<=t. Eliminate alpha to find the least t.
    rises=[(b,m) for b,m,k in rows if m>0]
    falls=[(b,-m) for b,m,k in rows if m<0]
    t=max(b for b,m,k in rows if m>=0)
    t=max(t,max((u*d+b*r)/(d+r) for b,d in falls for u,r in rises))
    lo=max(Q(0),max((b-t)/d for b,d in falls))
    hi=min((t-u)/r for u,r in rises)
    assert lo<=hi
    assert max(u+m*lo for u,m,k in rows)==t
    assert max(u+m*hi for u,m,k in rows)==t
    active=tuple(k for b,m,k in rows if b+m*lo==t or b+m*hi==t)
    return t,lo,hi,active


def columns(xs,p,e,l=lam):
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
                    rows=list(lines(s,n,q,f,l))
                    a,c=dilation(s,n,q,f,l)
                    assert max(c)==max(b+m*a for b,m,_ in rows)
                    yield solve(rows)+(tag,rows)


def best(pt,l=lam):
    *xs,p,e=pt
    return min(columns(xs,p,e,l),key=lambda z:(z[0],z[1],z[4]))


def after(pt):
    x,y,z,w,p,e=pt
    if x<=Q('.14284'):return '457'
    if x<=Q('.14582') and 21*x-goal<=1+4*p+e:return '461'
    return '-'


def samples():
    for seed in (31,47):
        i=0
        for pt in reduced(seed):
            *xs,p,e=pt
            gg=gap(xs,p,e)
            if not gg:continue
            i+=1
            yield '%d.%02d'%(seed,i),pt,gg


def fmt(x):
    return format(float(x),'.6f').lstrip('0')


def display(exact=False):
    pr=str if exact else fmt
    for label,pt,gg in samples():
        t,lo,hi,a,col,_=best(pt)
        assert lo==hi
        holes=' '.join('('+pr(j)+','+pr(k)+')' for j,k in gg)
        print('| '+' | '.join((label,' '.join(map(pr,pt)),holes,col,pr(lo),
                              ','.join(a),pr(t-goal),after(pt)))+' |')


def would_pass(rows,drop):
    # Only a diagnostic. Dropping a cost is not an estimate.
    lower=Q(0)
    upper=Q(1)
    for b,m,k in rows:
        if k in drop: continue
        if m<0: lower=max(lower,(b-goal)/(-m))
        if m>0: upper=min(upper,(goal-b)/m)
        if m==0 and b>goal: return False
    return lower<=upper


def finite():
    stat=Counter()
    status=Counter()
    tests=changed=left=0
    v=ev=other=0
    sharp=[]
    for label,pt,gg in samples():
        *xs,p,e=pt
        data=list(columns(xs,p,e))
        t,lo,hi,a,col,_=min(data,key=lambda z:(z[0],z[1],z[4]))
        stat[col,a]+=1
        status[after(pt)]+=1
        assert lo==hi and t>0
        left+=len(gg)
        sharp.append((t-goal,label))
        for u,_,_,_,_,rows in data:
            assert (u<=goal)==would_pass(rows,set())
            tests+=1
        changed+=best(pt,xs[0])[0]!=t
        v+=any(would_pass(c[-1],{'V'}) for c in data)
        ev+=any(would_pass(c[-1],{'E','V','E+'}) for c in data)
        other+=any(would_pass(c[-1],{'E','V','E+','X','X+','R','R+','A','A+'})
                   for c in data)
    print('groups',dict(stat))
    print('further tests',dict(status),'gaps',left,'choices',tests)
    print('nearest and farthest',min(sharp),max(sharp))
    print('changed with lambda=x',changed,'omitted terms',v,ev,other)
    assert sorted(stat.values())==[1,2,4,5,7,8,22]
    assert status=={'457':4,'-':45} and left==50 and not changed
    assert (v,ev,other)==(1,19,19)
    for pt,ref in (((150,260,290,300),Q(11,600)),((156,267,287,290),Q(69,2000)),
                   ((150,150,290,410),Q(3,100)),((230,230,230,310),-Q(1,300))):
        xx=[Q(i,1000) for i in pt]
        b=best(xx+[Q(1,2),Q(1,16)])
        assert b[0]==ref
        print('model',pt,b[:-1])


if __name__=='__main__':
    import sys
    if '--table' in sys.argv:
        display('--exact' in sys.argv)
    else:
        from check_296 import run_lean
        finite()
        run_lean(463,'DilationMinimax')
