# second pass over y10b pickles: add classical Weil-only tools (swap.orig: T1,T2,T3,T5; swap.swapped: S2,S3,S5)
import sys, pickle, glob, collections
sys.path.insert(0,'.')
from swap import orig, swapped
D='/tmp/claude-0/-home-user-Artical/095940f3-7e32-54a2-ad18-2669777b3630/scratchpad/explore/'
for fn in sorted(glob.glob(D+'y10b_*.pkl')):
    t,h=map(float,fn.split('y10b_')[1][:-4].split('_')); l=t+h
    rep=pickle.load(open(fn,'rb')); left={}
    for (Ls,f),bad in rep.items():
        keep=[]
        for seq,sig in bad:
            a=list(seq)+([sig] if sig>0 else [])
            if orig(t,h,list(Ls),a) or swapped(t,h,list(Ls),a): continue
            keep.append((seq,sig))
        if keep: left[(Ls,f)]=keep
    tot=sum(len(v) for v in left.values())
    L1s=collections.Counter(round(max(k[0]),2) for k in left)
    print(f't={t} eta={h} level={l:.4f}: comps with gaps {len(left)}/{len(rep)}, bad pairs {tot}; L1 of gapped comps {sorted(L1s)}')
    for k,v in sorted(left.items(),key=lambda kv:-len(kv[1]))[:4]:
        print('   mod',k,'kappa',round(l-max(k[0]),3),'#',len(v),v[:4])
    pickle.dump(left,open(fn.replace('.pkl','.left.pkl'),'wb'))
