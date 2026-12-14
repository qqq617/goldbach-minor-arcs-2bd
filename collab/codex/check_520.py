"""The odd radial Fourier eigenfunction and its positive ray sum."""
from math import ceil,exp,fsum,hypot,pi


def W(t):
    u=pi*t*t
    return (2*u-1)*exp(-u)


def ray(t):
    if t<.5:
        return .5-2*pi/t**3*fsum(n*n*exp(-pi*(n/t)**2) for n in range(1,7))
    return fsum(W(n*t) for n in range(1,ceil(6/t)+1))


def mixed(t):
    return fsum(2.**(-12*i)*(ray(t*2.**-i)+2.**(2*i)*ray(t*2.**i))
                for i in range(48))


def positive():
    err=0.
    for k in range(-416,97):
        t=2.**(k/32)
        exact=fsum(W(n*t) for n in range(1,ceil(5/t)+1))
        p=ray(t)
        err=max(err,abs(exact-p))
        assert abs(exact-p)<2e-11 and p>0
    vals=[]
    for k in range(-1600,1601):
        t=2.**(k/64)
        v=mixed(t)*max(1,t)**12
        vals.append(v)
        assert .00001<v<10
    print('ray sums and maximum error',513,'%.3g'%err)
    print('mixtures, minimum and maximum scaled',len(vals),min(vals),max(vals))


def sign():
    from check_514 import kernel
    count=0
    err=0.
    for pp in [[3],[3,5],[3,5,7],[2,3,5,7]]:
        m,F=kernel(pp)
        norm=max(1,max(abs(F(1,i)) for i in range(m)))
        for v in [1.,2.3]:
            for b in [.77,1.,1.45]:
                c=(m/v)**.5*b
                d=m/(c*v)
                def grid(C):
                    return fsum(W(hypot(u,x/v)/C)*F(u,x)/norm
                                for u in range(1,ceil(5*C)+1)
                                for x in range(-ceil(5*C*v),ceil(5*C*v)+1))
                rows=[(t,grid(t*c),grid(t*d)) for t in [.5,1.,2.]]
                a=abs(rows[1][1]+c/d*rows[1][2])
                z=abs(rows[2][1]+4*rows[0][1]+c/d*(rows[2][2]+4*rows[0][2]))
                err=max(a,z,err)
                assert max(a,z)<1e-10
                count+=1
    print('pairs of planar identities, maximum error',count,'%.3g'%err)


def finite():
    positive()
    sign()


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(520,'RadialFourierSignAndRays')
