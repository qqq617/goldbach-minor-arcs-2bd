"""Exact high-modulus checks and the collected prime weights in note 310."""
from collections import Counter
from itertools import combinations
from random import Random
from check_296 import run_lean

A=100000


def aux(n,s,q):
    assert 53125 <= q <= 56250 and q+20 <= n <= 60000
    assert 13360 <= s <= 20500 and n-s+q <= 99980
    r=max(0,2*n-s-A)+10
    assert n-q-r >= 10 and n-q+r <= n-s-19000 and s+r <= 20510
    assert 7*A+32*(n+q)+96*(s+r) <= 64*(A-170)
    assert 7*(n+q+s+r)+96*(s+r) <= 64*(50000-4200)


def seven(X,q,out):
    assert X==sorted(X) and 99999<=sum(X)<=A and min(X)>=13360
    assert 2*(sum(X[2:5])+X[6])-sum(X) >= 13360
    for i in range(3):
        D=sum(X[i:i+3])
        if D+X[-1] >= q+20:
            assert D<=42910 and D+q<=99160 and D+X[-1]<=59920
            aux(D+X[-1],X[-1],q)
            out[f"start{i}"]+=1
            return
    raise AssertionError((X,q))


def weight(X,outer,out):
    n=sum(X)
    val=0
    for i,a in enumerate(X):
        if a>25000:
            continue
        V=X[:i]+X[i+1:]
        l=sum(2*(b+c)>n-a for b,c in combinations(V,2))
        assert l==(4 if outer else 0)
        val+=(l-3)*(n-a)
    assert val==(1 if outer else -3)*(5*n if X[-1]<=25000 else 4*n+X[-1])
    out["weight"]+=1


def six(X,q,p,out):
    assert X==sorted(X) and 99999<=sum(X)<=A and min(X)>=13360
    x,y,z,t,u,w=X
    e=q-p
    if 96*(2*q+6*x+30)+7*A <= 192*A:
        out["short"]+=1
        return
    m3=max(156000,100800+q)
    assert q+x>=68740 and m3-A-q+2*6250-x<=-60
    for V in ((y,t,w),(x,t,w),(x,z,w),(x,y,w)):
        a=sum(V)
        n=max(a,sum(X)-a)
        if 3*n<=m3:
            assert 3*n-p+e-A-x<=-60
            out["easy"]+=1
            return
    if t+u+w<=q+20:
        assert 3*(x+y+w)>=m3 and 14576<=z<=16000 and u<=18848 and w<=27118
        if 2*(w+6260)<=q:
            assert 3*(x+y+w)-p+e-A-y<=-20
            out["direct"]+=1
            return
        assert w>21200
        weight(X,False,out)
        out["lower"]+=1
    elif u+w+q<=99980:
        aux(t+u+w,t,q)
        out["aux1"]+=1
    elif u>20500:
        n=x+y+w
        h,f=n+p+2*e-A,n-p
        assert 52000<=n<=52780 and 23865<=w<=26060
        assert 2*f+h-w<=-1700 and 7*A+64*f+32*h<=64*(w-1200)
        assert 10*w<=27*h and 4*(n+e-A)+6*w+max(0,A+f-4*w)<=-7200
        out["two"]+=1
    elif x+w+q<=99980:
        aux(x+u+w,u,q)
        out["aux2"]+=1
    else:
        assert y+z+t+u<=q+20 and u<=16190 and q>=55040 and 29660<=w<=33200
        weight(X,True,out)
        out["upper"]+=1


def samples():
    rng=Random(310)
    out=Counter()
    for q in (54951,55500,56250):
        for a in range(13361,16667,3):
            six([a]*5+[A-5*a],q,q-6250,out)
        for a in range(13361,14060,5):
            six(sorted([a]*4+[20550,A-4*a-20550]),q,q-6250,out)
        for h in range(1,7):
            for a in range(13361,14286,2):
                t,r=divmod(A-a*h,7-h)
                seven(sorted([a]*h+[t]*(6-h)+[t+r]),q,out)
    for i in range(65000):
        k=6+i%2
        total=A-i%2
        base=rng.randint(13360,14284 if k==7 else 16100)
        a=[0]+sorted(rng.randint(0,total-k*base) for _ in range(k-1))+[total-k*base]
        X=sorted(base+t-s for s,t in zip(a,a[1:]))
        if k==6:
            q=rng.randint(54951,56250)
            six(X,q,rng.randint(q-6250,50000),out)
        else:
            seven(X,rng.randint(53125,56250),out)
    for key in "start0 start1 start2 short easy direct lower upper aux1 aux2 two".split():
        assert out[key]>0, (key,out)
    return out


if __name__=="__main__":
    print(samples(),flush=True)
    run_lean(310,"TripleUpperRange","SixComplementary","SevenAndSix")
