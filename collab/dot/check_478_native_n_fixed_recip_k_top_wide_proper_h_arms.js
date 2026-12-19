// Full unit-mode proper h-Ramanujan reversion. Exact finite phase, CRT, gates.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,p){if(p===1)return 0;for(let q=1;q<p;q++)if(mod(a*q,p)===1)return q;throw Error("nonunit");}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
let phases=0,unit=0,IE=0,t1Rows=0,t2Rows=0,hRows=0,unitOverlap=0,disp=0,
    oneR=0,oneP=0,both=0,passive=0,pressR=0,freeP=0,vZero=0,DZero=0,pZero=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 const ds=[1,r,p,Q];
 for(const a of [1,17])for(const delta of [1,19])
 for(const k of [-17,-3,-1,1,3,17])if(gcd(k,N)===1)
 for(const eps of [-1,1])
 for(const x of [-7,-4,-1,1,4,7])for(let j=1;j<=15;j++){
  const Z=k*x+eps*j,A=17;
  if(!Z||gcd(x,j)!==1||gcd(x*j*Z,N)!==1)continue;
  const zz=crt(mod(A*inv(r*x,j),j),j,mod(k*A*inv(r*Z,p),p),p);
  const C=(zz*r*Z-k*A)/(j*p);
  assert(Number.isInteger(C),"true signed C quotient");
  const Y0=mod(A*inv(x,j),j),D0=(x*Y0-A)/j,Yp0=eps*Y0+k*D0;
  for(const lambda of [-99,-1,0,1,2,3,5,7,11,17,22,39,65,231]){
    const m=mod(-lambda*inv(j*P,R),R), n=mod(-lambda*inv(Z*R,P),P);
    const l=(lambda+j*P*m+Z*R*n)/N,den=j*p*T;
    assert(Number.isInteger(l),"full mode reindex");
    // First compare with modular denominators in a common exact multiple.
    const fullDen=N*j*p*T;
    const ratio=fullDen/den;
    const refN=m*Y0*(fullDen/R)+n*Yp0*(fullDen/P)+lambda*Y0*(fullDen/(N*j));
    const out=zz*lambda+zz*m*j*p*t2+C*n*j*p*t1;
    assert(mod(refN-out*ratio,fullDen)===0,"full compressed reference phase");
    assert(mod(A*l*inv(x,j)*p*T-k*A*n*t1-out,den)===0,"compressed inverse form");
    assert((gcd(m,R)===1&&gcd(n,P)===1)===(gcd(lambda,N)===1),"genuine all mode unit");
    if(gcd(lambda,N)===1)++unit;
    ++phases;
    for(const h of [-2,-1,1,2])if(gcd(h,Q)===1)
    for(const d of ds){
      const B=delta*lambda-eps*a*T*h;
      let restored=0;
      for(const dd of ds)if(lambda%dd===0){
        const mu=dd===r||dd===p?-1:1;
        if(B%d===0){
          if(gcd(d,dd)>1)throw Error("h unit forbids overlap");
          restored+=mu;
          assert(mod(lambda/dd-eps*a*T*h*inv(delta*dd,d),d)===0,"actual restored M residue");
        }else if(gcd(d,dd)>1)++unitOverlap;
      }
      assert(restored===+(mod(B,d)===0&&gcd(lambda,Q)===1),"full Q-unit IE");
      ++IE;
    }
  }
  for(const d of ds)for(const dp of ds)if(gcd(d,dp)===1)
  for(const q of [-19,-6,-2,-1,0,1,4,9,16,21]){
    const D=d*dp, Xi=D*zz-q*j*p;
    const aa=+(D%r===0),gg=+(D%p===0),ppow=gg?p:1;
    assert(Xi%ppow===0,"actual p shortening");++disp;
    const v=Xi/ppow,D2=(aa?1:r)*Z*v-k*A;
    assert(mod(v*r*x-(aa?r:1)*A,j)===0,"true reduced v class");
    if(!gg)assert(D2%p===0,"actual unshortened p carrier");
    const s1=q*inv(d*t2,t1)-dp*zz*inv(j*P,t1),s2=q*inv(d*t1,t2)-dp*C*inv(Z*R,t2);
    assert(mod(s1*d*j*P+Xi,t1)===0,"t1 Ramanujan sign");++t1Rows;
    assert(mod(s2*d*Z*R*j*p-(D*k*A-r*Z*Xi),t2)===0,"t2 Ramanujan carrier");++t2Rows;
    assert((s1%t1===0)===(v%t1===0)&&(s2%t2===0)===(D2%t2===0),"clearing only genuine units");
    const beta=mod(eps*a*q*inv(delta*dp,d),d);
    for(const h of [-2,-1,1,2])if(gcd(h,Q)===1){
      const c=mod(eps*a*T*h*inv(delta*dp,d),d);
      assert(mod(q*inv(T,d)*c-beta*h,d)===0,"h phase from exact CRT");++hRows;
    }
    if(d===1)++passive;
    if(d===r){
      assert(mod(a*v+eps*delta*beta*j*p,r)===0,"r-active true p multiplier");++oneR;
      const L=(a*v+eps*delta*beta*j*p)/r;
      if(dp===1){
        assert(mod(r*L*x-a*A,j)===0,"first L before p recovery");
        const read=r*Z*L-a*k*A;
        assert(read!==0&&mod(read,p)===0,"fixed nonzero L prime carrier");
        ++pressR;
      }else ++freeP;
    }
    if(d===p){
      const read=a*D2+eps*delta*beta*j*r*Z;
      assert(mod(read,p)===0,"p-active true beta multiplier");++oneP;
      if(!read){assert(a*k*A%Z===0,"zero p carrier divisor Z");++pZero;}
    }
    if(d===Q){
      const W=a*v+eps*delta*beta*j;
      assert(mod(W,r)===0&&mod(Z*W-a*k*A,p)===0&&W!==0&&Z*W-a*k*A!==0,"both active exact critical two carriers");
      ++both;
    }
    if(v===0){assert(A%j===0&&D2!==0,"v=0 exceptional divisor j");++vZero;}
    if(D2===0){assert(aa&&k*A%Z===0&&v!==0,"D2=0 exceptional divisor Z");++DZero;}
  }
 }
}
assert(phases&&IE&&unitOverlap&&oneR&&oneP&&both&&passive&&pressR&&freeP,"all scopes covered");
// Fixed conservative arithmetic budgets in quarter-millionth units.
const generic=-580000+36800, zero=-580000+42820;
const low=Math.max(generic,zero,-80000+25700);
const high=Math.max(generic,zero,-563200+25700);
assert(low===-54300&&high===-537180,"both genuine H envelopes");
console.log({phases,unit,IE,t1Rows,t2Rows,hRows,unitOverlap,disp,oneR,oneP,both,passive,pressR,freeP,vZero,DZero,pZero,generic,zero,low,high});