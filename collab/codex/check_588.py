"""Progressions in the inverse Fourier variable and their product windows."""
from math import gcd
from check_586 import e


def finite():
    tests=mixed=exception=0
    ratio=0.
    J=11
    for u in (13,16,21,26,33,34,35,37,44):
        for A in (11,21,38,42):
            for step in range(1,8):
                for start in range(1-J,J):
                    freq=list(range(start,J,step))
                    L=len(freq)
                    w=[1-abs(h)/J for h in freq]
                    for x in range(u):
                        if gcd(x,u)>1:continue
                        y=A*pow(x,-1,u)%u
                        z=step*y%u
                        x0=e(start*y,u)
                        direct=sum(t*e(h*y,u) for t,h in zip(w,freq))
                        V=0j
                        rec=0j
                        for i in range(L):
                            V+=e(i*z,u)
                            rec+=V*(w[i]-(w[i+1] if i+1<L else 0))
                        assert abs(direct-x0*rec)<1e-10
                        bound=min(L,u/min(z,u-z)) if z else L
                        ratio=max(ratio,abs(direct)/bound)
                        tests+=1
                        mixed+=int(gcd(A*step,u)>1)
                        exception+=int(z==0)
    assert ratio<=3 and exception
    print('progression evaluations, nonunit shifts, exceptional divisibility, peak ratio',
          tests,mixed,exception,ratio)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(588,'ArithmeticProgressionsInTheRowTransform')
