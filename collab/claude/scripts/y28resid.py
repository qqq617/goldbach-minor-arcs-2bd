# Residual after transferred tools + D31 (L52): dump and classify.
import sys, pickle, collections
sys.path.insert(0,'.')
import y26strict as S, y15
from y13d import comps
S.L52=True
def collect(t,eta,om,step=0.02):
    l=t+eta; out=[]
    for ai in range(round(1/16/step)+1,round(0.25/step)+1):
        al=ai*step; ga=om-al
        if ga<0.06-1e-9: continue
        for cs,cd in comps(ga,step):
            for bs,bd in comps(t,step):
                for r in y15.RS:
                    if r>al: continue
                    a=(om,l,eta,al,r,cs,cd,bs,bd)
                    if not S.strict(*a): out.append(a); break
    return out
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(',')); om=float(sys.argv[2])
    sh=collect(t,eta,om); pickle.dump(sh,open(sys.argv[3],'wb'))
    c=collections.Counter()
    for a in sh:
        om_,l,eta_,al,r,cs,cd,bs,bd=a
        c[('b-1block' if len(bs)==1 else f'b-{len(bs)}pieces', 'bdust>0' if bd>0 else 'nodust')]+=1
    print(f'l={t+eta:.4f} om={om}: residual {len(sh)}',dict(c.most_common()))
    for a in sh[::max(1,len(sh)//12)]:
        om_,l,eta_,al,r,cs,cd,bs,bd=a
        W=sorted(cs+[1-om_]+([round(al-r,6)] if al-r>1e-9 else []),reverse=True)
        print(f'  al={al:.2f} r={r} cd={cd} | Wsmooth={W} | b={bs} bd={bd} e={eta_}')
