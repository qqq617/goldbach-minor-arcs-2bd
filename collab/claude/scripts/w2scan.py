# Main modulus component: e (size h) * mu-piece (tiny) * smooth l of length L ~ t.  kappa = l - L.
# Tools: T1-T3,T5 (swap.orig), Polymath P1/P2/PII (polyscan.poly), and new W2:
#   W2 (reciprocity + Weil, pending proof): a single smooth sequence piece N with kappa < N < 2/3 - l.
import sys
sys.path.insert(0,'.')
import swap, polyscan
A=list(swap.ashapes())
def w2(t,h,L,ashape):
    l=t+h; kap=l-L
    return any(kap<N<2/3-l for N in ashape)
for (t,h) in [(0.44,0.0625),(0.45,0.0625),(0.47,0.035),(0.48,0.03),(0.47,0.05),(0.5,0.0625)]:
    l=t+h
    for L in (t-0.02,t-0.08):
        sig=[L]
        rest=[a for a in A if not swap.orig(t,h,sig,a) and not polyscan.poly(t,h,sig,a)]
        rest2=[a for a in rest if not w2(t,h,L,a)]
        print(f'l={l:.4f} t={t} h={h} L={L:.2f}: before W2 {len(rest)}, after W2 {len(rest2)}; e.g. {rest2[:5]}',flush=True)
