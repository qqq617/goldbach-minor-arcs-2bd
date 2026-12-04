# Two-sided role-swap scan.  Equation: (a-side smooth factors) + (e * p-component * r) = N.
# Original orientation: modulus = e*pcomp (level l=t+eta), sequence = a-shape, cofactor r.
# Swapped orientation: modulus = a-shape minus one factor a_j (level L=1-a_j), cofactor n_j,
#   sequence = e*pcomp*r, smooth parts {sigma_i, r=1-l}, non-smooth {eta, flex}.
# Weil-only tools: T1 Fouvry87 (unbalanced, needs well-factorable modulus), T2 Selberg-Hooley,
#   T3 Type I, T5 Zhang (Maynard Prop 8.2; uniformity in a pending D4).
import itertools
EPS=0.005
def subs(xs):
    out=set()
    for r in range(1,len(xs)+1):
        for c in itertools.combinations(xs,r): out.add(round(sum(c),6))
    return out
def packs(rigid,flex,u,v,tol=1e-9):
    # can rigid pieces + flexible mass be split into sizes <=u (q1) and <=v (q2)?
    for mask in range(1<<len(rigid)):
        s1=sum(r for i,r in enumerate(rigid) if mask>>i&1); s2=sum(rigid)-s1
        if s1<=u+tol and s2<=v+tol and s1+s2+flex<=u+v+tol: return True
    return False
def zhang(level,rigid,flex,seq_subs):
    # need split u+v=level, 12u+7v<4, and subproduct N in (v,1-v)
    for k in range(0,201):
        v=level*k/200; u=level-v
        if 12*u+7*v>=4: continue
        if not any(v+EPS<x<1-v-EPS for x in seq_subs): continue
        if packs(rigid,flex,u,v): return True
    return False
def orig(t,eta,sig,ashape):
    l=t+eta; flex=max(0.0,t-sum(sig)); rigid=[eta]+list(sig)
    S=subs(ashape)
    if max(ashape)>=l: return 'T3'
    g=sorted(ashape,reverse=True)
    if len(g)>=2 and l<=2/3-(1-g[0]-g[1]): return 'T2'
    numax=min(0.1,1-9*l/5)
    if max(rigid)<=0.05 and any(EPS<=x<numax for x in S): return 'T1'
    if zhang(l,rigid,flex,S): return 'T5'
    return None
def swapped(t,eta,sig,ashape):
    l=t+eta; flex=max(0.0,t-sum(sig)); r=1-l
    smooth=list(sig)+[r]
    Ysubs=subs(smooth+[eta]+([flex] if flex>EPS else []))
    for j in range(len(ashape)):
        L=1-ashape[j]; mod=[a for i,a in enumerate(ashape) if i!=j]
        if max(smooth)>=L: return 'S3'
        g=sorted(smooth,reverse=True)
        if len(g)>=2 and L<=2/3-(1-g[0]-g[1]): return 'S2'
        if zhang(L,mod,0.0,Ysubs): return 'S5'
    return None
def ashapes(maxk=5):
    grid=[i/20 for i in range(1,20)]
    for k in range(2,maxk+1):
        for f in itertools.combinations_with_replacement(grid,k):
            if abs(sum(f)-1)<1e-9: yield list(f)
if __name__=='__main__':
    A=list(ashapes())
    for (t,eta) in [(0.45,0.0625),(0.48,0.03),(0.5,0.0625),(0.47,0.05)]:
        print(f'== t={t} eta={eta} level={t+eta:.4f}',flush=True)
        for sig in ([],[0.15],[0.25],[t/2,t/2],[t]):
            bad=[a for a in A if not orig(t,eta,sig,a) and not swapped(t,eta,sig,a)]
            print(f'  pcomp smooth pieces {[round(s,3) for s in sig]}: uncovered {len(bad)}/{len(A)} e.g. {bad[:4]}',flush=True)
