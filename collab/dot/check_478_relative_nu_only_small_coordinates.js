"use strict";
const assert=(x,tag)=>{if(!x)throw Error(tag);},mod=(a,n)=>((a%n)+n)%n;
function gcd(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
function inv(a,q){if(q===1)return 0;let x=0,y=1,b=mod(a,q),n=q;while(b){let z=Math.floor(n/b);[x,y]=[y,x-z*y];[n,b]=[b,n-z*b];}assert(n===1,"unit");return mod(x,q);}
let ct={twist:0,wrongTwist:0,raw:0,pass:0,negativeX:0,oneAxis:0,correction:0,passingNonzero:0,zeroHAddress:0};
for(const [r,p,t1,t2] of [[2,3,5,7],[3,5,2,7],[5,2,7,3],[7,3,2,5]])for(const ep of [-1,1])
for(const k of [-13,-11,1,11,13])for(const L of [1,2,3,4,7,11,13,25]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T,c=N*L,i=P*inv(P,R);if(gcd(k,N)!==1)continue;
 assert(i%P===0&&mod(i,R)===1,"CRT idempotent");ct.twist++;
 if(mod(L*i-L,c)!==0)ct.wrongTwist++;
 for(const A of [11,13,17,19,23,121,143,187])for(let m0=-27;m0<=27;m0+=2){
   const x=m0+ep*k*L,y=m0,X=m0+ep*k*L*i;if(gcd(X,c)!==1)continue;
   assert(gcd(x,R*L)===1&&gcd(y,P*L)===1,"actual mixed units");
   for(let n0=-50;n0<=50;n0+=1){
     const rhs=mod(n0-A*inv(X,c),c),passing=rhs%(T*L)===0;
     const E_num=x*n0-A,F_num=y*n0-A;
     if(E_num%L){assert(!passing,"L lock");continue;}
     const E=E_num/L,F=F_num/L;
     assert(E-F===ep*k*n0&&E*y-F*x===ep*k*A,"mixed determinant");
     assert(passing===(mod(E,t1)===0&&mod(F,t2)===0),"actual t1 and t2");
     if(mod(E,t1)===0&&mod(F,t2)!==0)ct.oneAxis++;
     ct.raw++;
     if(!passing)continue;
     const z=rhs/(T*L),u=mod(T*z,Q);
     assert(x!==0&&y!==0,"actual nonzero x and y");
     assert(E!==0&&F!==0,"two nonzero neutral carriers");
     for(const lift of [-2,-1,0,1,2]){
        const uu=u+lift*Q;
        assert(E-uu*x!==0&&F-uu*y!==0,"two nonzero h carriers at every lift");
        ct.passingNonzero++;
     }
     assert(gcd(x,L)===1&&gcd(y,L)===1,"both fixed-coordinate APs");
     assert(mod(n0-A*inv(x,L),L)===0&&mod(n0-A*inv(y,L),L)===0,"true n0 AP");
     if(mod(E,r)===0&&mod(F,p)===0)ct.zeroHAddress++;
     assert(mod(u*x-E,r)===0&&mod(u*y-F,p)===0,"actual h residues");
     if(x<0)ct.negativeX++;ct.pass++;
     if(gcd(x,p)===1){
       const delta=mod(E*inv(x,Q)-u,Q);
       assert(mod(delta,r)===0&&mod(delta-ep*k*A*inv(x*y,p),p)===0,"correction");
       for(const h of [-2,-1,1,2]){
         assert(mod(-ep*h*u-(-ep*h*E*inv(x,Q)+h*k*A*r*inv(r*x*y,p)),Q)===0,"p phase");
         ct.correction++;
       }
     }
   }
 }
}
// Exponents in units of 10^-7. Check actual W dependence at every corner.
let maxSmall=-Infinity,maxGcd=-Infinity,maxScale=-Infinity,maxX=-Infinity,maxN=-Infinity,nBudgets=0;
for(const m of [-250,250])for(const v of [-250,0])for(const n of [-5000,2250])
for(const w of [-2500,2500])for(const b of [0,35000]){
    const geometryScale=m-b-v-n/2+3*w/2; // M/S³ × X0/J_B × actual W adjustment.
    maxScale=Math.max(maxScale,geometryScale);
    const xCap=Math.max(0,v+n-w+6500), nCap=-m+6500;
    maxX=Math.max(maxX,xCap);maxN=Math.max(maxN,nCap);
    // Use the deliberately uniform stated coordinate envelopes, not joint strengthening.
    maxSmall=Math.max(maxSmall,-30000+7000+1000+geometryScale+10000);
    maxGcd=Math.max(maxGcd,-40000+11500+7000+1000+geometryScale+10000);
    nBudgets++;
}
assert(maxScale===6750&&maxSmall===-5250&&maxGcd===-3750,"full amplitude corners");
assert(maxX<=11500&&maxN<=7000,"actual real apertures");
console.log(JSON.stringify({ct,nBudgets,maxScale,maxX,maxN,maxSmall,maxGcd,unit:1e-7},null,2));