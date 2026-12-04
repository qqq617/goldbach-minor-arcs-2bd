# Y22: y15 + the averaged rational-energy tool EN of codex/024 (D20).
# Shape: N = (W side) + (V side), each side a product of pieces with total log-length 1.
# EN: on one side ("Poisson side") pick a smooth piece P as the Poisson variable; on the other side pick a
# smooth piece K as the determined variable; the modulus is the other side minus K, level Q = 1-K, with
# absolute values over the modulus (its structure is irrelevant).  D = (1-P)+Q-1 = Q-P is the dual length.
# The remaining pieces of the Poisson side (any type) are split into x | y; sets {1/x} (size u) and
# {h/y} (size z+D), z>D.  Saving (codex/024 (2)): G = (min(k r,Q)+min(b,Q)-Q)/(2k), (r,b) either order.
# Covered iff G > D for some k>=2 (or D<0: only the zero frequency survives).
# DM (codex/025, D21): Cauchy-Schwarz over (q,x), Poisson in q, Kuznetsov on Gamma_0([y1,y2]);
# DM2 (codex/026, D24, sparse differences): D<z, 2D<u<Q, (3z+D)/2<c and (3/2+theta)z+theta D<c, c=1/2-theta.
# DM3 (codex/028, D25, Selberg fixed index): D<z and E<0, E=-1/2+3z/2+max(D/2,theta z)+(1/4-z)_+ +(omega'-1/2)_+.
# DM4 (codex/029, D27, opposite cusp): as DM3 with (L-1/2)_+ in place of (omega'-1/2)_+, and 2D<L.
# covered iff D < z < 25/128 and 2D < u < Q for the group y of length z (y coprime to A) and x of length u.
import sys, itertools
sys.path.insert(0,'.')
import y15
from y13d import E
M=1e-6
ENCNT={}
def en_side(Psm,Prig,Osm):
    for i,P in enumerate(Psm):
        rest=Psm[:i]+Psm[i+1:]+[x for x in Prig if x>1e-9]
        for K in set(Osm):
            Q=1-K; D=Q-P
            if D< -M: return 'EN0'
            n=len(rest)
            for msk in range(1,(1<<n)-1):
                u=sum(rest[j] for j in range(n) if msk>>j&1); z=sum(rest)-u
                if z<=D+M: continue
                if DM:
                    for zz,uu in ((z,u),(u,z)):
                        if SEL and D+M<zz and Q<1:
                            Ex=-0.5+1.5*zz+max(D/2,THETA*zz)+max(0.25-zz,0)+_loss(sum(rest),zz,Q)
                            if Ex< -M: return 'DM3'
                            if CUSP and 2*D+M<Q:
                                Ex2=Ex-_loss(sum(rest),zz,Q)+max(Q-0.5,0)
                                if Ex2< -M: return 'DM4'
                        if D+M<zz and 2*D+M<uu<Q-M:
                            if zz<TH-M: return 'DM'
                            if SPARSE and (3*zz+D)/2<CC-M and (1.5+THETA)*zz+THETA*D<CC-M: return 'DM2'
                for k in (2,3,4):
                    for r,b in ((z+D,u),(u,z+D)):
                        G=(min(k*r,Q)+min(b,Q)-Q)/(2*k)
                        if G>D+M: return 'EN'
    return None
def energy(om,l,eta,al,r,cs,cd,bs,bd):
    ap=round(al-r,6)
    Wsm=sorted(cs+[1-om]+([ap] if ap>1e-9 else []),reverse=True)
    Vsm=sorted(bs+[1-l],reverse=True)
    Wr=[r,cd]; Vr=[eta,bd]
    return en_side(Wsm,Wr,Vsm) or en_side(Vsm,Vr,Wsm)
USE_EN=True
DM=True
TH=25/128
SPARSE=True
SEL=True
CUSP=True
THETA=7/64
LOSS=True   # False = hypothetical Y25 (drop the (omega'-1/2)_+ loss in DM3)
HECKE=False # True = Y25 via Hecke separation, DISCRETE SPECTRUM ONLY (claude/033): loss min(old, new)
def _loss(om_,z,Q):
    old=max(om_-0.5,0)
    if not LOSS: return 0
    if HECKE=='opt': return min(old,max(0,min((om_+z-Q)/2,z/2,(z-om_+Q)/2)))
    if HECKE: return min(old,max(0,min(z,om_+z-Q)/2))   # robust: gcd sum over e by triangle inequality
    return old
CC=0.5-THETA
_old=y15.covered
def covered(*a):
    if USE_EN:
        ok=energy(*a)
        if ok: ENCNT[ok]=ENCNT.get(ok,0)+1; return ok
    return _old(*a)
y15.covered=covered
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    oms=set(float(x) for x in sys.argv[2].split(',')) if len(sys.argv)>2 else None
    USE_EN = not (len(sys.argv)>3 and sys.argv[3]=='noen')
    DM = not (len(sys.argv)>3 and sys.argv[3] in ('noen','nodm'))
    print(f't={t} eta={eta} level={t+eta:.4f} EN={USE_EN}',flush=True)
    res=y15.run(t,eta,oms=oms)
    b=sum(v[0] for v in res.values()); T=sum(v[1] for v in res.values())
    print('TOTAL uncovered',b,T); print('EN hits',ENCNT)
