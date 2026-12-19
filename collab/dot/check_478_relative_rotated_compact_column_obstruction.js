"use strict";
const mod=(x,q)=>{q=q<0n?-q:q;return (x%q+q)%q;};
function inv(x,q){q=q<0n?-q:q;let a=mod(x,q),b=q,u=1n,v=0n;while(b){let j=a/b;[a,b]=[b,a-j*b];[u,v]=[v,u-j*v];}if(a!==1n)throw Error("unit");return mod(u,q);}
function gcd(x,y){x=x<0n?-x:x;y=y<0n?-y:y;while(y)[x,y]=[y,x%y];return x;}
let phases=0, negatives=0, oppositeCorner=0, partialA=0, products=0;
for(const ps of [[3n,5n,7n,11n],[5n,3n,11n,7n],[3n,11n,5n,7n]]){
 const [r,p,t1,t2]=ps,Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const xi of [-19n,-13n,13n,19n])for(const D of [-55n,-27n,-22n,-5n,5n,9n,14n,22n,34n,39n,49n,55n])for(const A of [2n,13n,38n,494n])for(const k of [-8n,-2n,2n,8n])for(const ep of [-1n,1n]){
  const D1=D+ep*k*xi,q=N*xi;
  if(gcd(D,P)!==1n||gcd(D1,R)!==1n||gcd(D,xi)!==1n||gcd(A*k,N)!==1n) continue;
  const id=xi*P*inv(xi*P,R),Dhat=D+ep*k*xi*id;
  const C0=mod(-A*inv(D,xi),xi),ibar=inv(xi,N);
  for(const h of [-4n,-1n,1n,4n])for(const lam of [-3n,-1n,1n,3n])for(const ell of [-2n,0n,1n]){
   if(gcd(h,Q)!==1n||gcd(lam,T)!==1n)continue;
   const L0=lam*Q-ep*h*T,L=L0+ell*N,max=xi<0n?-xi:xi;
   const C=C0+xi*(xi>0n?3n:-3n),n=(A+D*C)/xi,n1=n+ep*k*C;
   const u=mod((-n*inv(D,p))*r*inv(r,p)+(-n1*inv(D1,r))*p*inv(p,r),Q);
   const zt=mod(inv(D,t2)*t1*inv(t1,t2)+inv(D1,t1)*t2*inv(t2,t1),T);
   const zN=inv(Dhat,N);
   if(mod(-L0*ibar*(C+A*zN),N)!==mod(-ep*h*u*T-lam*ibar*(C+A*zt)*Q,N)) throw Error("original local phase");
   if(mod(-xi*L0*ibar*(C0+A*zN)+L*C0,q)!==mod(-A*L*inv(Dhat,q),q)) throw Error("signed j phase");
   for(const m of [-5n,0n,3n]){
    if(mod(m*D-A*L*inv(Dhat,q),q)!==mod(m*Dhat-A*L*inv(Dhat,q)-ep*k*m*inv(P,R)*P*xi,q))throw Error("signed second shift");
    phases++;if(xi<0n)negatives++;if(gcd(D,R)>1n||gcd(D1,P)>1n)oppositeCorner++;if(gcd(A,q)>1n)partialA++;
   }
  }
 }
 for(const h1 of [-5n,-2n,-1n,1n,2n,5n])for(const h2 of [-5n,-2n,-1n,1n,2n,5n])for(const l1 of [-5n,-2n,-1n,1n,2n,5n])for(const l2 of [-5n,-2n,-1n,1n,2n,5n]){
  if(gcd(h1*h2,Q)!==1n||gcd(l1*l2,T)!==1n)continue;
  const L1=l1*Q-h1*T,L2=l2*Q-h2*T;
  for(const beta of [1n,2n,4n,8n,13n])if(L1%beta===0n&&L2%beta===0n){
   const v=L1/beta*(L2/beta);
   if(mod(beta*beta*v-T*T*h1*h2,Q)!==0n||mod(beta*beta*v-Q*Q*l1*l2,T)!==0n)throw Error("right products");
   products++;
  }
 }
}
const numerator=(7*590620-4000000-108800)/2;
if(numerator!==12770||!negatives||!oppositeCorner||!partialA||!products)throw Error("coverage");
const result={phaseChecks:phases,negativeXi:negatives,oppositeCorner,partialA,rightProducts:products,rawBudget:[numerator,4000000]};
if(typeof text==="function")text(result);else console.log(result);
