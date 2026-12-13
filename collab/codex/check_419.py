"""Finite phase, completion, cost and moment checks for 419."""
from cmath import exp, pi
from math import gcd
from collections import Counter
from itertools import product, combinations_with_replacement
from fractions import Fraction as Q


def exps(top=510):
    for xx in combinations_with_replacement((22999,23001),3):
        for pe in product((49999,50000),(6249,6250),(0,top)):
            x,y,z,p,e,g=(Q(a,10**5) for a in xx+pe)
            w=1-x-y-z
            rho=e-g
            q=p+e
            s=x
            f=x+w-p-g
            h=2*q+f-1
            t=s-f
            v=s-h
            d=w+rho
            m=t-h
            E=t+(s+f)/2-d+Q(1,4)-s+f/2+max(Q(0),v-2*x/7)/2
            yield (E,5*f-x, 2*f+h-s, f+h-t+Q(1,5000),v-2*x/7, d,x,f,h, q,t,v,m,rho,w,p,e,g)


def ari(top=510):
    for E,_,diag,_,_,d,x,f,h,q,t,v,m,rho,w,p,e,g in exps(top):
        theta=Q(7,64)
        base=rho+f/2+x/2+h-w
        cost=(f+h-rho)/2
        same=rho+f/2-w-t+3*h/2+(Q(1,2)-x-2*rho)/2+cost
        zero=2*h-x-w
        yield (h-t,zero,same,base,cost,base+cost,2*theta*(x+h)-h,x+w+rho+v-3*x,diag+3*g)


def phase_checks():
    stats=Counter()
    for u,v in [(3,5),(5,7),(7,3)]:
        for c0 in range(1,17):
            c=c0*v
            if gcd(u,c)>1:
                continue
            for s,t in product((11,13,17),repeat=2):
                if gcd(s*t,c)>1:
                    continue
                # A shares a factor with a number of the completed moduli.
                A,r = 16,2
                scale=Q(c0,11)
                for a,b in [(-2,1),(1,1),(1,3)]:
                    q0=u*s*t if s!=t else u*s
                    k=a*t-b*s if s!=t else a-b
                    if not k:
                        continue
                    const=-A*r*k*pow(q0,-1,c)
                    row={}
                    for h in range(1,c):
                        if gcd(h,c)>1:
                            continue
                        z=-A*r*(a*pow(h*u*s,-1,c)-b*pow(h*u*t,-1,c))
                        assert (z-const*pow(h,-1,c))%c==0
                        row[h]=z%c
                        stats['phases']+=1
                    # Independent check of Fourier signs by finite inversion.
                    def E(vv):
                        return exp(2j*pi*vv)
                    weight=[max(0.,1.-abs(h-float(scale))/4) for h in range(c)]
                    direct=sum(weight[h]*E(z/c) for h,z in row.items())
                    comp=0j
                    for j in range(c):
                        assert Q(j,c)*scale==Q(j,11*v)
                        hat=sum(w*E(-j*(h-float(scale))/c) for h,w in enumerate(weight) if w)
                        kloosterman=sum(E((const*pow(h,-1,c)+j*h)%c/c) for h in row)
                        comp+=hat*E(-j/(11*v))*kloosterman/c
                    assert abs(comp-direct)<1e-8
                    stats['completions']+=1
                    stats['same']+=s==t
                    stats['cross']+=c0%v==0
    return stats


def finite():
    print(phase_checks())
    rows=list(ari())
    assert len(rows)==32
    assert [max(z) for z in zip(*rows)]==[Q(z) for z in (
        '-.02495','-.20998','-.026185','.052505','.07127','.123765',
        '-.074568125','-.02246','.01508')]
    assert min(k for k in range(2,30) if k*Q('.025')/2>Q('.23')+Q('.04'))==22
    for g in [Q('.00507'),Q('.0051')]:
        assert Q('.0152')-3*g<0
        assert (max(v[8] for v in rows)+Q('.0002')-3*g<0)==(g==Q('.0051'))
    print(len(rows),'affine vertices, moment thresholds and both gamma endpoints')


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(419,'SelectedSector')
