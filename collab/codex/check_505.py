"""Right-open reflected strips, Euler products, and cancellation at both cutoffs."""
from cmath import exp
from math import prod, log, sin, cos, pi
from random import Random
from check_504 import mobius_table


def rows():
    rng=Random(505)
    mu,pr=mobius_table(15000)
    tests=paired=kept=two=extra=0
    for c in range(2,15001):
        ps=[p for p in pr if c%p==0]
        all_d=[1]
        for p in ps:
            all_d += [d*p for d in all_d]
        for _ in range(2):
            U=rng.randrange(2,130)
            V=rng.randrange(1,U+1)
            act=[d for d in all_d if V<d<=U]
            delta=sum(mu[d] for d in act)
            assert delta==sum(mu[d] for d in all_d if d<=U)-sum(
                mu[d] for d in all_d if d<=V)
            z=rng.randrange(1,U+1)
            ps0=[p for p in ps if p<=z or any(d%p==0 for d in act)]
            m=prod(ps0)
            ds=[d for d in all_d if m%d==0]
            assert delta==sum(mu[d] for d in ds if V<d<=U)
            assert delta==mu[m]*sum(mu[d] for d in ds if V*d<m<=U*d)
            for p in ps0:
                dp=[d for d in ds if d%p]
                hi=[d for d in dp if d<=U<d*p]
                lo=[d for d in dp if d<=V<d*p]
                assert delta==sum(mu[d] for d in hi)-sum(mu[d] for d in lo)
                assert not delta or hi or lo
                paired+=1
            for n in [1,3,9]:
                t=n*pi/log(2*c*U)
                f=prod(1-exp(-1j*t*log(p)) for p in ps0)
                g=sum(mu[d]*exp(-1j*t*log(d)) for d in ds)
                assert abs(f-g)<1e-10
                h=(exp(1j*t*log(U))-exp(1j*t*log(V)))*f
                k=2*sin(t/2*log(U/V))*cos(t/2*log(U*V/m)+len(ps0)*pi/2)
                assert abs(h.imag-k*prod(2*sin(t/2*log(p)) for p in ps0))<1e-10
            tests+=1
            kept+=bool(delta)
            two+=bool(delta and len(act)>=2)
            extra+=bool(delta and m<prod(p for p in ps if p<=U))
    print('row, retained, multiple divisors, pruned product, paired, frequencies',
          tests,kept,two,extra,paired,3*tests)


def exact_symmetry():
    mu,pr=mobius_table(8000)
    n=0
    for m in range(2,len(mu)):
        if mu[m]!=-1:
            continue
        ds=[d for d in range(1,m+1) if m%d==0]
        for V in ds:
            U=m//V
            if V>U:
                continue
            s=sum(mu[d] for d in ds if V<d<=U)
            assert s==mu[U]
            assert 2*s==mu[U]-mu[V]
            n+=1
    print('exact odd reflections at the integer endpoints',n)


def finite():
    rows()
    exact_symmetry()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(505,'PairedEndpoints')
