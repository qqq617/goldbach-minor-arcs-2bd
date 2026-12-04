"""复核 079 的四槽余量与 080 的选槽余量（网格扫描，最坏值）。"""
import itertools
th=7/32
# 079: (q,b0,b1,b2)=(z-v, r, v, 0), short n in [.398,.402], v=z-n+xi+D, D in [0,.0004]
xi=.001; worst=dict(q=9,diag=0,s1=0,s2=0,f1=0,Yq=9)
for r in [i*5/64/20 for i in range(21)]:
    for z in [107/256+k*((1-r)/2-107/256)/20 for k in range(21)]:
        for n in [.398,.400,.402]:
            for D in [0,.0004]:
                v=z-n+xi+D; q=z-v
                if v<0: continue
                U0=n+q+8*r+5*v
                worst['q']=min(worst['q'],n-q)
                worst['diag']=max(worst['diag'],2*n+v)
                worst['s1']=max(worst['s1'],th+U0)
                worst['s2']=max(worst['s2'],U0+7/16*(n-3*r-v))
                worst['f1']=max(worst['f1'],r+v+1.5*n)
                Y=1-4*.201; worst['Yq']=min(worst['Yq'],Y-(r+v))
print('079',{k:round(x,4) for k,x in worst.items()},' (need q>0, diag<1, s1,s2<2, f1<1, Yq>0)')
# 080
c=1/40; eps=.001; W=dict(g=9,diag=-9,s1=0,s2=0,f1=0,room=9)
for t in [111/256+k*(1/2-111/256)/30 for k in range(31)]:
  for eta in [k/16/20 for k in range(21)]:
    ell=t+eta
    if ell<.5 or ell>9/16+1e-12: continue
    for al in [1/16+k*(3/16)/20 for k in range(21)]:
      for g in [eps+k*c/10 for k in range(11)]:
        q=al-g; us=max(0,2*t-1+2*g+eps)
        for u in ([0] if us==0 else [us+k*c/10 for k in range(11)]):
          w=2*t-u
          s1=8*ell-3*w+g+th; s2=8*ell-3*w+g+2*th*(2*w-3*ell+g)
          W['g']=min(W['g'],g); W['diag']=max(W['diag'],w+2*g)
          W['s1']=max(W['s1'],s1); W['s2']=max(W['s2'],s2)
          W['f1']=max(W['f1'],ell-q+1.5*al); W['room']=min(W['room'],al+.028-(q+us))
print('080',{k:round(x,4) for k,x in W.items()},' (need g>0, diag<1, s1,s2<2, f1<1, room>0: 所需供给 q+u_* <= alpha+.028)')
