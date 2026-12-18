// True linear zero removal and independent shared-p covariance.
const check=(b,s)=>{if(!b)throw Error(s)};
const md=(x,n)=>((x%n)+n)%n;
const gcd=(a,b)=>b===0?Math.abs(a):gcd(b,a%b);
function inv(a,n){let x=md(a,n),y=n,s=1,t=0;
 while(y!==0){const c=Math.floor(x/y);[x,y]=[y,x-c*y];[s,t]=[t,s-c*t];}
 check(x===1,"nonunit");return md(s,n);
}
let rows=0,f0=0,u0=0,rare=0,mob=0,removed=0;
for(const t1 of [5,7,11,17])for(const m of [-15,-6,-2,1,6,13])for(const la of [-11,-3,-1,1,2,7])for(const j of [2,3,5,8,9,13]) {
 if(gcd(j,t1*la)!==1)continue;
 for(const e of [-5,-2,-1,1,3,8]){
 const A=t1*m*la-j*e,D=t1*m*la-A;
 if(!A||gcd(A,t1)!==1)continue;
 for(const eps of [1,-1]){
 const K=[-4,-3,-2,-1,1,2,3,4].filter(k=>Math.abs(k)<j && gcd(k,A*t1)===1);
 const get=k=>[la*k+eps*j,e*k+eps*t1*m];
 for(const k of K){
  const [L,C]=get(k);
  check(L!==0&&C!==0&&D%j===0,"actual axis exclusions");
  if((A*j)%L===0)++rare;
  if(C%L===0){
   ++f0;
   check((A*k)%L===0 && (A*j)%L===0,"whole k divisor cut not containing F=0");
   const u=C/L,U=j*u-t1*m;
   check(U*L===-A*k,"true F=0 determinant");
  }
  if((t1*m)%j===0){
   ++u0;check(gcd(A,m*la)%j===0,"U=0 survived A,mu*lambda selector");
  }
  ++rows;
 }
 for(let i=0;i<K.length;i++)for(let h=0;h<i;h++)for(const p of [13,19,23,29]) {
   if(gcd(A*j,p)!==1)continue;
   const k=K[i],k2=K[h],[L,C]=get(k),[L2,C2]=get(k2);
   check(C*L2-C2*L===eps*A*(k2-k),"Möbius determinant identity");
   if(L%p===0){check(C%p!==0,"false active at p pole");++removed;continue;}
   if(L2%p===0){check(C2%p!==0,"false second pole");++removed;continue;}
   const b=md(C*inv(L,p),p),b2=md(C2*inv(L2,p),p);
   let cov=0;
   for(let u=0;u<p;u++)cov+=(p*(u===b?1:0)-1)*(p*(u===b2?1:0)-1);
   check(b!==b2&&cov===-p,"shared p offdiag not exact");
   ++mob;
 }
 }
 }
}
check(rows&&f0&&u0&&rare&&mob&&removed,"missing a true profile");
console.log({rows,f0,u0,rare,mob,removed});
