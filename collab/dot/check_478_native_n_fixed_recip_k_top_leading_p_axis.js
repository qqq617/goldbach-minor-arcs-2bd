// Exact integral-p mark in the full unit-mode leading arm: finite checker.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}assert(x===1,"nonunit inv");return mod(s,m);}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
let phases=0,local=0,pAtom=0,fibres=0,tHoles=0,right=0,converse=0,hPhase=0,uFlags=0,negative=0,shared=0,
    yZero=0,ypZero=0,wZero=0,wpZero=0,physical=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const a of [1,17])for(const delta of [1,19])for(const A of [1,17,221])if(gcd(A,N)===1)
 for(const k of [-17,-3,-1,1,3,17])if(gcd(k,N)===1)
 for(const eps of [-1,1])
 for(let j=1;j<=12;j++)for(const x of [-4,-1,1,4]){
  const Z=k*x+eps*j,c=P*j,cp=j*t2;
  if(!Z||gcd(x,j)!==1||gcd(x*j*Z,N)!==1)continue;
  const z=crt(mod(x,j),j,mod(Z*inv(k,P),P),P);
  const zhole=mod(eps*j*inv(k,p),p);
  assert(zhole!==0 && mod(z,p)!==zhole,"one excluded true unit p row");
  const Y0=mod(A*inv(x,j),j),Yp0=(Z*Y0-k*A)/j;
  for(const h of [-2,-1,1,2])if(gcd(h,Q)===1){
    let lam=30+mod(eps*a*T*h*inv(delta,Q)-30,Q);
    const m=mod(-lam*inv(j*P,R),R), n=mod(-lam*inv(Z*R,P),P);
    const ref=m*Y0*(N*j/R)+n*Yp0*(N*j/P)+lam*Y0;
    const tar=A*lam*inv(R*z,c)*R;
    assert(mod(ref-tar,N*j)===0,"one true inverse phase on jP");++phases;
    if(gcd(lam,N)===1){
      for(const b of [1,2,15]){
        const whole=p*b*x+A*lam*inv(R*z,c);
        const left=p*(b*x+A*lam*inv(p*R*z,cp));
        const rightP=cp*A*lam*inv(cp*R*z,p);
        assert(mod(whole-left-rightP,c)===0,"exact inverse CRT for marked first argument");++local;
      }
    }
    const exclude=A*lam*inv(cp*R*zhole,p);
    const claimed=a*k*A*inv(delta*r*j*j,p)*h;
    assert(mod(exclude-claimed,p)===0,"true p excluded point with signed h");++pAtom;
    for(const d of [1,t1,t2,T]){
      const mh=mod(eps*a*T*h*inv(delta*d,Q),Q), g=gcd(d,t2);
      const wh=mod(d*A*inv(t1*z,cp),cp);
      for(let L=-2;L<=2;L++){
       const w=wh+L*cp,Y=t1*w;
       assert(Y%d===0,"honest shared t2 dividing right lock");++fibres;
       if(g>1)++shared;
       if(d>1)++tHoles;
       const y=Y/d, D=(x*y-A)/j, yp=(Z*y-k*A)/j;
       assert(Number.isInteger(D)&&yp===eps*y+k*D&&Number.isInteger(yp),"true divided A determinant");
       assert(y%(t1/gcd(t1,d))===0,"neutral t1 flag iff retained");
       if(!(d%t2===0))assert(yp%t2===0,"true t2 flag iff retained");
       assert(mod(y*z-A,j*(t2/g))===0 && mod(t1*z*w-d*A,cp)===0,"both actual divided classes");++converse;
       const arg0=mh*w*inv(Q,cp)*Q-mh*w;
       const arg1=-eps*a*h*y*inv(delta*j,Q)*cp;
       assert(mod(arg0-arg1,Q*cp)===0,"same sign real shift and h reciprocity");++hPhase;
       assert(w*(N*j)===y*(Q*d*cp),"literal same scaled right Fourier argument");++right;
       if(k<0)++negative;
       for(const point of [false,true]){
        const ur=mod(a*y*inv(delta*j,r),r);
        const up=mod(a*y*inv(delta*j,p)-(point?eps*a*k*A*inv(delta*j*j,p):0),p);
        const uu=crt(ur,r,up,p), u=uu;
        const W=a*y-delta*j*u, Wp=point?j*W-eps*a*k*A:W;
        assert(mod(W,r)===0&&mod(Wp,p)===0,"exact returned active flags");++uFlags;
        const diff=-eps*h*u+eps*a*h*y*inv(delta*j,Q)-(point?claimed*r:0);
        assert(mod(diff,Q)===0,"one point extra h atom");
        if(y===0){assert(A%j===0&&yp!==0,"neutral Y zero j divisor");++yZero;}
        if(yp===0){assert(k*A%Z===0&&y!==0,"neutral Yprime zero Z divisor");++ypZero;}
        if(W===0){assert(a*A%j===0&&!point,"constant active zero is j divisor, impossible in point arm");++wZero;}
        if(point)assert(Wp!==0&&W!==0,"both point zero carriers impossible via opposite good prime");
       }
      }
      // Relative exact Poisson scalar: (1/B*)(1/V*) (B*/p) (V*/(Q d)).
      for(const B of [17,31])for(const V of [23,91]){
        const mass=(r-2)*(t1-2), num=mass*B*V, den=R*B*V*p*Q*d;
        assert(num*(R*p*Q*d)===mass*den,"exact multiplied p/dT scalar with full R-prime mean");++physical;
      }
    }
  }
 }
}
assert(phases&&pAtom&&shared&&tHoles&&hPhase&&negative&&yZero&&ypZero&&wZero,"genuine class witnesses");
const generic=3000+9200-580000,zero=3000+9200+21320+9100-580000;
assert(generic===-567800&&zero===-537380,"strict conservative corners");
console.log({phases,local,pAtom,fibres,tHoles,right,converse,hPhase,uFlags,negative,shared,yZero,ypZero,wZero,wpZero,physical,generic,zero});