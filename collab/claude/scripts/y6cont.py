# Y6 continuous model.  Modulus component: e of size h (level l=t+h), smooth rigid pieces Ls, flexible mass f=t-sum(Ls).
# Adversarial shape (N,(1-N)/2,(1-N)/2) isolates any N in [1/3,1/2]; it is covered by P1/P2/PII iff
#   some modulus subproduct r lies in [N-delta(N), N].  (T1/T2/T3/T5 do not cover these shapes for N in [1/3,1/2].)
# delta(N): P1 (5N-27l+12)/15, P2 (4N-28l+13)/16 [v from leftover flexible mass, needs H=2l-1 <= f-used or h],
#           PII (18-34l)/14 when N>=1-l.
import itertools
def S_intervals(h,Ls,f):
    out=[]
    for k in range(len(Ls)+1):
        for c in itertools.combinations(range(len(Ls)),k):
            base=sum(Ls[i] for i in c)
            for eh in (0,h): out.append((base+eh,base+eh+f,eh))
    return out
def delta(N,l,f_left,h_used,h):
    H=max(0.0,2*l-1); best=-1
    if N<=1-l+1e-12:
        best=max(best,(5*N-27*l+12)/15)
        vok = f_left>=H-1e-12 or (not h_used and h>=H)   # v from leftover flexible mass or from e
        if vok: best=max(best,(4*N-28*l+13)/16)
    if N>=1-l-1e-12: best=max(best,(18-34*l)/14)
    return best
def covered(N,l,h,Ls,f):
    for lo,hi,eh in S_intervals(h,Ls,f):
        if lo>N+1e-12: continue
        r=min(hi,N); used=r-lo   # flexible mass used
        d=delta(N,l,f-used,eh>0,h)
        if N-r<=d+1e-12 and d>=0: return True
    return False
def ok(t,h,Ls):
    l=t+h; f=t-sum(Ls)
    return all(covered(1/3+i*(1/6)/400,l,h,Ls,f) for i in range(401))
def maxL(t,h,npieces):
    best=0.0
    for i in range(1,1001):
        L=i/1000*t/npieces
        if ok(t,h,[L]*npieces): best=L
        else: break
    return best
print('level  t     h      max single piece   max each of two   max each of three')
for t in (0.44,0.45,0.46,0.47,0.48,0.49,0.5):
    for h in (0.0,0.02,0.04,0.0625):
        l=t+h
        if l<=0.5 or l>0.5125: continue
        print(f'{l:.4f} {t:.3f} {h:.4f}  {maxL(t,h,1):.3f}  {maxL(t,h,2):.3f}  {maxL(t,h,3):.3f}',flush=True)
