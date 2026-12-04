# Y14: y13 + divisor switching.  On each side of N = (a*c*j) + (e*b*k), ANY one smooth factor X of that side
# (the free variable j/k, or a smooth HB piece of c/b) may be left as the "cofactor"; the modulus is then the
# rest of the side, of level 1-X.  y13 only used X = j (option B) and X = k (option A).
# Also: corrected T2 (codex/006: l < 2(u+v)/3) and DET2 (longest smooth factor per side as m1,m2).
import sys
sys.path.insert(0,'.')
import y13d as Y
from y13d import tools, comps, det, det2, E
cnt={}
def side_options(rig,sm,dust):
    # yields (level, h, Ls, f) for modulus = side minus one smooth factor X
    seen=set()
    for i,X in enumerate(sm):
        if round(X,6) in seen: continue
        seen.add(round(X,6))
        rest=tuple(sorted(sm[:i]+sm[i+1:],reverse=True))
        yield (1-X, rig, rest, dust)
def run(t,eta,step=0.02,switch=True):
    l=t+eta; res={}
    bcomps=comps(t,step)
    for oi in range(1,round(1/step)):
        om=oi*step
        if om<=1-l+E: continue
        if det(om,l): res[om]=('DET',0,0); continue
        if om<=0.5+E: res[om]=('B-BV',0,0); continue
        bad=tot=0
        for ai in range(round(1/16/step)+1,round(0.25/step)+1):
            al=ai*step; ga=om-al
            if ga<0.06-E: continue
            for cs,cd in comps(ga,step):
                Wsm=cs+[1-om]
                for bs,bd in bcomps:
                    tot+=1
                    Vsm=bs+[1-l]
                    if det2(max(Wsm),max(Vsm)): continue
                    ok=None
                    Wopts=list(side_options(al,Wsm,cd)) if switch else [(om,al,tuple(cs),cd)]
                    Vopts=list(side_options(eta,Vsm,bd)) if switch else [(l,eta,tuple(bs),bd)]
                    for (L,h,Ls,f) in Vopts:      # modulus inside V side, sequence = W side
                        ok=tools(round(L,6),h,Ls,f,Wsm,[al],cd)
                        if ok: break
                    if not ok:
                        for (L,h,Ls,f) in Wopts:  # modulus inside W side, sequence = V side
                            ok=tools(round(L,6),h,Ls,f,Vsm,[eta],bd)
                            if ok: break
                    if ok: cnt[ok]=cnt.get(ok,0)+1
                    else:
                        bad+=1
                        if bad<=3: print('   gap',om,'a',al,'c',cs,cd,'b',bs,bd,flush=True)
        res[om]=('scan',bad,tot)
        print(f'   omega={om:.2f}: uncovered {bad}/{tot}',flush=True)
    return res
if __name__=='__main__':
    t,eta=map(float,sys.argv[1].split(','))
    sw = not (len(sys.argv)>2 and sys.argv[2]=='noswitch')
    print(f't={t} eta={eta} level={t+eta:.4f} switch={sw}',flush=True)
    r=run(t,eta,switch=sw)
    b=sum(v[1] for v in r.values()); T=sum(v[2] for v in r.values())
    print('TOTAL uncovered',b,T,f'{100*b/max(T,1):.3f}%'); print('tools',cnt)
