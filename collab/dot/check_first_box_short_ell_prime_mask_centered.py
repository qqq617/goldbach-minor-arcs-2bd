"""Check finite CRT coefficients, zero axes, and exact subtraction with toy hats."""
from itertools import product, combinations
import numpy as np

u=7
rs=(11,13,17)
ss=(11,13,17,19,23)
seq=(-2,-1,1,2)
phase=lambda n,p: np.exp(2j*np.pi*(n%p)/p)
psi=lambda s,a: ((s*a+2)%7-3)+1j*((s+3*a)%5-2)
axes={}
all_B={}
for distinct in (False,True):
    for r in rs:
        labels=tuple((s,a) for s,a in product(ss,seq) if s!=r)
        C=np.zeros(u,complex)
        B=np.zeros(u,complex)
        for i in range(u):
            for j in range(r):
                Z=[]
                for s in ss:
                    if s!=r:
                        Z.append(sum(psi(s,a)*phase(a*i*pow(r*s,-1,u),u)*phase(a*j*pow(u*s,-1,r),r) for a in seq))
                if not distinct:
                    B[i]+=abs(sum(Z))**4
                else:
                    B[i]+=4*sum(Z[a]*Z[b]*np.conj(Z[c]*Z[d]) for a,b in combinations(range(len(Z)),2)
                                for c,d in combinations(range(len(Z)),2) if len({a,b,c,d})==4)
        for (s,a),(t,b),(p,c),(q,d) in product(labels,repeat=4):
            if distinct and len({s,t,p,q})!=4:
                continue
            m=s*t*p*q
            n=a*(m//s)+b*(m//t)-c*(m//p)-d*(m//q)
            if n%r==0:
                ix=(n//r)*pow(m,-1,u)%u
                C[ix]+=r*psi(s,a)*psi(t,b)*np.conj(psi(p,c)*psi(q,d))
        assert np.allclose([sum(C[v]*phase(v*x,u) for v in range(u)) for x in range(u)],B,rtol=1e-10,atol=1e-6)
        all_B[distinct,r]=C
    C=sum(all_B[distinct,r] for r in rs)
    B=np.array([sum(C[v]*phase(v*x,u) for v in range(u)) for x in range(1,u)])
    rhs=u*np.sum(abs(C[1:])**2)-u/(u-1)*abs(sum(C[1:]))**2
    assert np.isclose(sum(abs(B-B.mean())**2),rhs,rtol=1e-11)
    x_axis=[]
    for x in range(1,u):
        unweighted=0j
        for r in rs:
            Z=[sum(psi(s,a)*phase(a*x*pow(r*s,-1,u),u) for a in seq) for s in ss]
            if not distinct:
                unweighted+=abs(sum(Z))**4
            else:
                unweighted+=4*sum(Z[a]*Z[b]*np.conj(Z[c]*Z[d]) for a,b in combinations(range(len(Z)),2)
                                   for c,d in combinations(range(len(Z)),2) if len({a,b,c,d})==4)
        x_axis.append(unweighted)
    g=3
    F=[]
    G=[]
    for h in range(u-1):
        z=pow(g,h,u)
        Z=[sum(psi(s,a)*phase(a*z*pow(s,-1,u),u) for a in seq) for s in ss]
        F.append(abs(sum(Z))**4 if not distinct else 4*sum(Z[a]*Z[b]*np.conj(Z[c]*Z[d]) for a,b in combinations(range(len(Z)),2)
                                                          for c,d in combinations(range(len(Z)),2) if len({a,b,c,d})==4))
        G.append(sum(r%u==z for r in rs))
    assert np.allclose(np.fft.ifft(np.fft.fft(F)*np.fft.fft(G)), [x_axis[pow(g,h,u)-1] for h in range(u-1)])
print("checked 2 quartic models over 3 r, CRT frequencies, unit centering, and axis multiplicative convolution")
