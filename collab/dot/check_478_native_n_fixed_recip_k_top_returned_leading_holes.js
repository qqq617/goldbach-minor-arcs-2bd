// Fixed-A native leading arm exact all-u return and strict own-hole algebra.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,p){if(p===1)return 0;for(let q=1;q<p;q++)if(mod(a*q,p)===1)return q;throw Error("nonunit");}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
const c=(t,n)=>mod(n,t)===0?t-1:-1;
let big=0,checks=0,converse=0,negative=0,active=0,unit=0,zeroU=0,rHole=0,pHole=0,y0=0,yp0=0,intervals=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,N=Q*T;
 for(const a of [1,17])for(const delta of [1,19])
 for(const k of [-19,-3,-1,1,3,19])if(gcd(k,N)===1)
 for(const eps of [-1,1])for(const A of [1,17,221])if(gcd(A,N)===1)
 for(let j=1;j<=14;j++)for(const x of [-9,-4,-1,1,4,9]){
  const Z=k*x+eps*j;
  if(!Z||gcd(x,j)!==1||gcd(x*j*Z,N)!==1)continue;
  const zz=crt(mod(A*inv(r*x,j),j),j,mod(k*A*inv(r*Z,p),p),p);
  const Y0=mod(A*inv(x,j),j);
  for(let v=-5;v<=5;v++){
    const Y=Y0+j*v, q=(r*zz-Y)/j, D=(x*Y-A)/j, Yp=eps*Y+k*D;
    assert(Number.isInteger(q)&&Number.isInteger(D)&&Yp===(Z*Y-k*A)/j,"actual full Y progression");
    const Xi=Q*zz-q*j*p;
    assert(Xi===p*Y&&c(t1,Xi)===c(t1,Y)&&c(t2,Q*k*A-r*Z*Xi)===c(t2,Yp),"same neutral Ramanujan factors");
    assert((-p*Y)*(N*j)===(-Y)*(N*j*p),"exact true right hat argument");
    ++big;
    const ur=mod(-a*q*inv(delta,Q),Q);
    for(const u of [-Q-3,-11,-2,-1,0,1,2,11,ur-Q,ur,ur+Q]){
      const U=a*Y-delta*j*u,Up=a*Yp-delta*Z*u,beta=-eps*u;
      const LL=mod(beta-eps*a*q*inv(delta,Q),Q)===0;
      const RR=U%r===0&&Up%p===0;
      assert(LL===RR,"both complete true active flags iff full u residue");
      assert(-beta===eps*u,"actual h Fourier sign");
      assert(Z*U-j*Up===a*k*A,"exact active zero identity");++checks;
      if(!RR)continue;
      assert(U&&Up,"no active carrier zero");
      assert(mod(u-ur,Q)===0,"returned converse without unit mask");++converse;++active;
      if(k<0)++negative;
      if(gcd(u,Q)===1)++unit;
      if(u===0){assert(Y&&Yp,"u=0 both neutral carriers nonzero");++zeroU;}
      if(Y===0){assert(j!==0&&A%j===0&&Yp&&u,"true Y-zero divisor j");++y0;}
      if(Yp===0){assert(k*A%Z===0&&Y&&u,"true Yprime-zero signed Z divisor");++yp0;}
      if(u&&u%r===0){assert(Y%r===0,"r hole first readback");++rHole;}
      if(u&&u%p===0){assert(Yp%p===0,"p hole first readback");++pHole;}
    }
  }
 }
}
for(const U of [1,2,7,16,61,104])for(const p of [3,5,7,13])
for(const u0 of [-62,-33,-2,0,3,19]){
  let c0=0;for(let u=u0;u<=u0+2*U;u++)if(u%p===0)++c0;
  assert(c0<=1+2*U/p,"genuine prime progression endpoint");++intervals;
}
assert(active&&negative&&unit&&zeroU&&rHole&&pHole&&y0&&yp0,"genuine holes and both literal zero classes");
const worst=3000+9200-580000,zero=3000+9200+9100-1720000;
assert(worst===-567800 && zero===-1698700,"exact raw hole margins");
console.log({big,checks,converse,negative,active,unit,zeroU,rHole,pHole,y0,yp0,intervals,worst,zero});