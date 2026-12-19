// Both native P' x-alias marks: exact R' phase expansion and t2-specific right return.
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}assert(x===1,"nonunit inv");return mod(s,m);}
function crt(a,r,b,p){return a+r*mod((b-a)*inv(r,p),p);}
const ds=(n)=>{const a=[];for(let d=1;d<=n;d++)if(n%d===0)a.push(d);return a;};
let left=0,removed=0,mainMass=0,unitMiss=0,phaseT2=0,phaseP=0,phaseH=0,
    right=0,constant=0,point=0,dTcase=0,readZeros=0,converse=0,gcdSum=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[7,11,5,13],[5,13,11,7]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const j of [1,2,4,9,17])if(gcd(j,N)===1)for(const k of [-19,-3,-1,1,3,19])if(gcd(k,N)===1)
 for(const eps of [-1,1])for(const [s0,s1] of [[p,t2],[t2,p]])
 for(const ar of [0,1,2])for(const at of [0,1,2]){
   const D=(ar===0?r:1)*(at===0?t1:1),L=R/D,
         c1=j*s1;
   let eL=0;
   for(const [q,a] of [[r,ar],[t1,at]])if(a===2)eL+= (L/q)*inv(L/q,q);
   for(const x0 of [-6,-1,0,1,4,9])for(const b of [-11,-3,-1,1,3,11]){
     const nu=s0*D*b, xL=mod(-eps*j*eL*inv(k,L),L);
     const X0=crt(mod(x0,c1),c1,xL,L);
     let phase=0;
     for(const [q,a] of [[r,ar],[t1,at]]){
       if(a===0){assert(nu%q===0,"true main detector");++mainMass;}
       if(a!==0){
         assert(a===1?mod(X0,q)===0:mod(k*X0+eps*j,q)===0,"actual omitted R' point constraint");
         if(a===2)phase+=-eps*nu*inv(k*(N/q),q)*(L/q);
         if(mod(nu,R)!==0)++unitMiss;
         ++removed;
       }
     }
     assert(mod(phase+eps*b*eL*inv(k*s1,L),L)===0,"point phase after real shortening");
     const split=b*inv(L,c1)*x0*L+phase*c1;
     assert(mod(split-b*X0,c1*L)===0,"actual full marked left CRT");
     assert(s0*c1===P*j,"left physical aperture");
     ++left;
   }
 }
 for(const a of [1,17])for(const delta of [1,19])for(const A of [1,17,221])if(gcd(A,N)===1)
 for(const k of [-17,-1,1,17])if(gcd(k,N)===1)for(const eps of [-1,1])
 for(let j=1;j<=10;j++)if(gcd(j,N)===1)
 for(const x of [-9,-4,-1,1,4,9])if(gcd(x,j)===1&&gcd(x*(k*x+eps*j),p)===1){
   const Z=k*x+eps*j,zp=mod(Z*inv(k,p),p), zh2=mod(eps*j*inv(k,t2),t2);
   for(const h of [-2,-1,1,2])if(gcd(h,Q)===1)
   for(const d of [1,t1,t2,T]){
     const mh=mod(eps*a*T*h*inv(delta*d,Q),Q),lam=d*(mh+Q);
     // Exact phases also after d_T IE extends lambda by a forbidden T multiple.
     const t2raw=A*lam*inv(j*p*R*zh2,t2);
     assert(mod(t2raw-eps*k*A*lam*inv(j*j*Q*t1,t2),t2)===0,"true t2 omitted unit point");++phaseT2;
     const praw=A*lam*inv(j*R*t2*zp,p), pkeep=eps*a*k*A*inv(delta*j*r*Z,p)*h;
     assert(mod(praw-pkeep,p)===0,"surviving p phase on true h class");++phaseP;
     for(const which of [0,1]){
       const cR=which?j*t2:j,E=which?t1:T;
       const wo=which?
         crt(mod(d*A*inv(t1*x,j),j),j,mod(eps*k*A*d*inv(j*t1,t2),t2),t2):
         mod(d*A*inv(T*x,j),j);
       for(let e=-2;e<=2;e++){
         const w=wo+e*cR,Y=E*w;
         assert(Y%d===0,"normalizable actual right ordinate");
         const y=Y/d,yp=(Z*y-k*A)/j;
         assert(mod(x*y-A,j)===0&&Number.isInteger(yp),"literal fixed determinant");
         const tcar=which?j*y-eps*k*A:y;
         assert(d%t1===0||y%t1===0,"true retained t1");
         assert(d%t2===0||tcar%t2===0,"true retained t2");
         if(d>1)++dTcase;
         assert(w*N*j===y*Q*d*cR,"same actual right transform");
         assert(mod(mh*w*inv(Q,cR)*Q-mh*w+eps*a*h*y*inv(delta*j,Q)*cR,Q*cR)===0,"right reciprocity and original h shift");++phaseH;
         const ur=mod(a*y*inv(delta*j,r),r),up=mod(a*yp*inv(delta*Z,p),p);
         const u=crt(ur,r,up,p),W1=a*y-delta*j*u,W2=a*yp-delta*Z*u;
         const leftPhase=-eps*a*y*inv(delta*j,Q)*h+pkeep*r;
         assert(mod(leftPhase+eps*u*h,Q)===0,"combined h and remaining p atom");++converse;
         assert(W1%r===0&&W2%p===0&&W1!==0&&W2!==0,"both true nonzero active carriers");
         if(!tcar||!y){
           assert((!y?A:k*A)%j===0,"genuine neutral zero divisor j");++readZeros;
         }
         if(which)++point;else ++constant;
         ++right;
       }
     }
   }
 }
 for(const j of [9,17,25,29,49])if(gcd(j,N)===1)
 for(const AofLam of [1,17,153,735,841])for(const B of [21,40,185,411]){
   let total=0,bound=0;
   for(let b=1;b<=B;b++) total+=gcd(b,R)*Math.sqrt(gcd(b,gcd(AofLam,j)));
   for(const d of ds(R))for(const e of ds(gcd(AofLam,j))){
      assert(gcd(d,e)===1,"actual relative modulus unit");
      bound+=d*Math.sqrt(e)*Math.floor(B/(d*e));
   }
   assert(total<=bound+1e-9,"genuine no-plus-one divisor weighted sum");++gcdSum;
 }
}
assert(left&&removed&&mainMass&&unitMiss&&phaseT2&&phaseP&&phaseH&&constant&&point&&readZeros&&gcdSum,"nonvacuous finite routes");
const generic=3000+9200-580000,zero=3000+9200+21320+9100-580000;
const intersect=3000+9200+9100+160000-860000;
assert(generic===-567800&&zero===-537380&&intersect===-678700,"all conservative corners");
console.log({left,removed,mainMass,unitMiss,phaseT2,phaseP,phaseH,right,constant,point,dTcase,readZeros,converse,gcdSum,generic,zero,intersect});