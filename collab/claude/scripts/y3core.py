# Y3 / core: modulus c*l (c ~ x^kap arbitrary short, l ~ x^L smooth), sequence alpha_m beta_n, n ~ x^N, m ~ x^(1-N), residue a ~ x.
# Cauchy-Schwarz over (c,m); inside smooth l1,l2 and n1,n2.  Off-diagonal k=(n1-n2)/c != 0 via Lichtman Thm 1.8 (q0=1),
# variables (c,d,n,r,s) := (l2, l1, |hk|, n2, n1), sizes C=D=L, R=S=N, n <= H*K, ||b||^2 = (N^2/C) H.
# Need: (M/L^2) * J  <  M N^2 / C   i.e.  J < 2L + 2N - kap   (exponents, log_x).
TH=7/32
def J2(kap,L,N,alpha=1.0):
    M=1-N; H=kap+2*L-M
    if H<0: H=0.0
    K=max(0.0,N-kap); NL=H+K; b2=2*N-kap+H
    C=D=L; R=S=N
    A1=alpha*TH + C+S+max(NL,R+S)+max(C,D+R) + b2
    A2=alpha*TH + alpha + NL+R+S + b2
    B1=C+S+2*TH*(C+D+R/2)+(1-TH)*max(NL,R+S)+(1-2*TH)*max(C,D+R) + b2
    B2=2*D+NL+R + b2
    return max(A1,A2,B1,B2)
def ok(kap,L,N,alpha=1.0,eps=1e-9):
    return J2(kap,L,N,alpha)/2 < 2*L+2*N-kap-eps and N>kap
def window(kap,L,alpha=1.0):
    good=[i/1000 for i in range(1,1000) if ok(kap,L,i/1000,alpha)]
    if not good: return None
    # compress
    segs=[];s=good[0];p=good[0]
    for x in good[1:]:
        if x-p>0.0015: segs.append((s,p)); s=x
        p=x
    segs.append((s,p)); return segs
if __name__=='__main__':
    for l in (0.505,0.52,0.54,0.5625):
        for L in (0.34,0.40,0.45,0.50):
            kap=l-L
            if kap<0: continue
            print(f'level {l} L={L} kappa={kap:.3f}: N-window {window(kap,L)}')
