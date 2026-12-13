"""Local checks for 424. The analytic estimates are separate."""
from collections import Counter
from cmath import exp
from math import gcd, pi
from fractions import Fraction as Q
from itertools import product
def costs():
    a,b=Q('.22999'),Q('.23001')
    for (x,y,z),p,e,g in product(((a,a,a),(a,a,b),(a,b,b),(b,b,b)),[Q('.49999'),Q('.5')],[Q('.06249'),Q('.0625')],[Q(0),Q('.0051')]):
        w=1-x-y-z;f=x+w-p-g;q=p+e;c=q+f;h=q+c-1;v=x-h;th=Q(7,64)
        E=Q(1,4)+3*x/2-c+th*f
        M=(x+h-f)/2-Q('.0006');N=(v-f)/2-Q('.0006')
        ang=f/2+Q('.0006')
        yield (E,E-v/2,E+f/2-v/2,E+f-v,v-f, (2*x-h), v-h, 2*v-x,v/2+h+x-c, M,N,N-v+f,2*ang-f,2*f-v, x+h-c, v, f, x-f-h,E-f*th)


def ep(n, q):
    return exp(2j*pi*(n % q)/q)


def certificates(stats):
    # The finite transforms use a test function with no reflection symmetry.
    # Only the DFT evaluation uses floating point.
    for a,c,s,t in product((12,70),range(3,19),(3,5,7,11),(3,5,7,11)):
        if s==t or gcd(s*t,a*c)>1:
            continue
        sv=pow(s,-1,t)
        w={d:(d%5+1)*(1+(d%3)*1j) for d in range(-2,c+3)}
        w_hat=[sum(wd*ep(-d*j,c) for d,wd in w.items()) for j in range(c)]
        mod=t*c
        g={y:1+((23*y+3)%13)*1j for y in range(-5,mod+7)}
        g_hat=[sum(gy*ep(-y*h,mod) for y,gy in g.items()) for h in range(mod)]
        dd=[d for d in range(1,c) if gcd(d,c)==1]
        kl=[[sum(ep((-a*h*pow(d*s*t,-1,c)+j*d),c) for d in dd)
             for h in range(c)] for j in range(c)]
        for k in range(-2,3):
            direct=0j
            zero=0j
            single=0j
            for d,wd in w.items():
                if gcd(d,c)>1:
                    continue
                b=(-a*pow(d*s*t,-1,c))%c
                assert all(((d*s*y+a)%c==0 and (s*y-k*c)%t==0)
                           == ((y-k*c*sv-t*b)%mod==0) for y in g)
                direct+=wd*sum(gy for y,gy in g.items() if
                               (d*s*y+a)%c==0 and (s*y-k*c)%t==0)
                zero+=wd*g_hat[0]/mod
                single+=wd*sum(g_hat[h]*ep(k*sv*h,t)*ep(b*h,c)
                               for h in range(1,mod))/mod
                stats['crt']+=len(g)
            double=sum(g_hat[h]*ep(k*sv*h,t)*w_hat[j]*kl[j][h%c]
                       for h in range(1,mod) for j in range(c))/(mod*c)
            assert abs(direct-zero-single)<2e-8
            assert abs(single-double)<2e-8
            stats['double']+=1
            stats['zero_k']+=k==0
            stats['nonunit_a']+=gcd(a,c)>1
    for s,t,b in product((17,19,23,29,31),(17,19,23,29,31),(1,2,3,5,10,30)):
        if s==t:
            continue
        z={k:complex(k%4,(k+1)%5) for k in range(-7,8) if k}
        before={k:k*b*pow(s,-1,t)%t for k in z}
        after={k:pow(before[k]*s,-1,t) for k in z}
        assert all(after[k]==pow(k*b,-1,t) for k in z)
        for freq in (before,after):
            lhs=sum(abs(sum(z[k]*ep(m*freq[k],t) for k in z))**2
                    for m in range(t))
            assert abs(lhs-t*sum(abs(v)**2 for v in z.values()))<1e-8
            stats['orthogonality']+=1
        stats['inverse']+=len(z)


def finite():
    stats=Counter()
    certificates(stats)
    rows=list(costs())
    assert len(rows)==32
    maxima=list(map(max,zip(*rows)))
    assert [maxima[j] for j in (0,1,2,6,8,14,18)]==list(map(Q,(
        '9351/6400000','-.033615','-99943/6400000','-.08969',
        '-.172425','-.20749','-.002355')))
    for row in rows:
        E,v,f=row[0],row[15],row[16]
        h=v-row[6]
        assert v<(1-Q(7,32))*h
        assert row[2]==E+(f-v)/2
        assert row[1]==E-v/2
    assert Q(1,4)+3*Q('.23')/2-Q('.6025')+Q(7,64)*Q('.04')==Q('-.003125')
    print(stats)
    print("32 vertices. E, total variation and sparse cost:",*maxima[:3])


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(424,'TranslationPairs')
