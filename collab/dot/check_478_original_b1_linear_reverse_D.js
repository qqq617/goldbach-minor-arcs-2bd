const mod=(x,q)=>(x%q+q)%q;
const gcd=(x,q)=>q?gcd(q,mod(x,q)):Math.abs(x);
const inv=(x,q)=>{let a=mod(x,q),b=q,u=1,v=0;while(b){const t=Math.floor(a/b);[a,b]=[b,a-t*b];[u,v]=[v,u-t*v];}if(a!==1)throw Error("inverse");return mod(u,q);};
const ok=(x,m)=>{if(!x)throw Error(m);};
let n=0, shifts=0, zeroLam=0,signed=0, units=0, gNontriv=0, sharedDg=0, centeredAlias=0;
const r=3,p=5,t1=7,t2=11,Q=r*p,T=t1*t2,R=r*t1,E=p*t2,N=Q*T;
for(const A of [16,32,64,104,136])
for(let f=1;f<=A;f++)if(A%f===0)
for(const g of [1,2,4,8,13,17,19,23,29])if(A%(f*g)===0&&gcd(g,N)===1)
for(const D0 of [-29,-19,-16,-8,-2,-1,1,2,8,16,19,29])if(gcd(D0,N)===1)
for(const k of [-23,-1,1,23])
for(const eps of [-1,1])
for(let xi=-17;xi<=17;xi++){
 const D=Math.abs(D0),sg=Math.sign(D0),c=D*R,P=D*N,a=A/(f*g),D1=D0+eps*k*xi,sh=D0*inv(eps*k,R);
 ok((gcd(xi,D)===1&&gcd(D1,R)===1)===(gcd(xi+sh,c)===1),"single pole class");
 if(gcd(xi+sh,c)>1)continue;
 const ns=mod(a*inv(xi,D),D),cs=(ns*xi-a)/D0,n1s=ns+eps*k*cs;
 const jT=mod(-ns*inv(D0,t2)*t1*inv(t1,t2)-n1s*inv(D1,t1)*t2*inv(t2,t1),T);
 ok(mod(ns+D0*jT,t2)===0&&mod(n1s+D1*jT,t1)===0,"true two fixed neutral flags");
 const u=mod(-f*inv(g,p)*ns*inv(D0,p)*r*inv(r,p)-f*inv(g,r)*n1s*inv(D1,r)*p*inv(p,r),Q);
 for(const h of [-2,-1,1,2])for(const lam of [-14,-7,-1,0,2,11,14]){
   const hs=mod(h*f*inv(g,Q)+Math.floor(Q/2),Q)-Math.floor(Q/2),Delta=lam*Q-eps*hs*T;
   ok(Delta!==0&&gcd(Delta,Q)===1,"right Delta active units, no zero");
   const val=mod((-eps*h*u*(P/Q))-eps*hs*ns*sg*(P/(D*Q))+lam*jT*(P/T)+lam*ns*sg*(P/(D*T)),P);
   const rhs=mod(sg*a*Delta*inv(E,c)*inv(xi+sh,c)*(P/c),P);
   ok(val===rhs,"full linear identity with continuous j phase and f");
   for(const ell of [-17,0,28]){
    ok(mod(val+ell*xi*(P/c),P)===mod(rhs+ell*(xi+sh)*(P/c)-sg*ell*inv(eps*k,R)*(P/R),P),"signed xi Poisson exterior");shifts++;
   }
   for(const z of [-2,3])ok((lam+eps*z*T)*Q-eps*(hs+z*Q)*T===Delta,"right alias invariant");
   n++;if(g>1)gNontriv++;if(gcd(g,D)>1)sharedDg++;if(hs!==h*f)centeredAlias++;if(lam===0)zeroLam++;if(D0<0)signed++;if(gcd(u,Q)>1)units++;
 }
}
const out={n,shifts,zeroLam,signed,nonunitU:units,gNontriv,sharedDg,centeredAlias};
if(typeof text==="function")text(out);else console.log(JSON.stringify(out));