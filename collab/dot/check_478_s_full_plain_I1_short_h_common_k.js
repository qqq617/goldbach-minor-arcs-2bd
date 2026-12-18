/* Node or ordinary ECMAScript: finite checks for #478 short h/common k. */
const assert = (a,s) => { if (!a) throw Error(s); };
const mod=(a,q)=>((a%q)+q)%q;
const gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
const inv=(a,q)=>{ a=mod(a,q); let t=0,u=1,b=q; while(a){let k=Math.floor(b/a);[b,a]=[a,b-k*a];[t,u]=[u,t-k*u];}; assert(b===1,"nonunit"); return mod(t,q); };
const pr=[[7,11],[11,13],[13,17],[17,19],[19,23]];
let counts=[0,0,0,0];
for(let [p,t2] of pr) for(let A of [6,10,30,38,70]) for(let a=1;a<=5;a++){
  const P=p*t2,K=5;
  let vals=[];
  for(let k=-K;k<=K;k++) if(k!==0 && k%a===0 && gcd(A,k)===1) vals.push(k);
  assert(new Set(vals.map(k=>inv(k,P))).size===vals.length,"signed reciprocal collision");
  assert(vals.length <= 2*Math.floor(K/a),"a nonzero multiples");
  for(let k of vals) for(let l of vals) for(let sig of [-1,1]){
    let diff=mod(sig*(inv(k,P)-inv(l,P)),P);
    assert((diff===0)===(k===l),"exact finite Parseval character match");
    counts[0]++;
  }
}
for(let [r,p,t1,t2] of [[7,11,13,17],[11,7,17,13],[13,17,7,11],[17,13,11,7]]) {
 let A=30, C=r*p,R=r*t2;
 for(let k of [-3,-2,-1,1,2,3,4]) for(let extra of [0,1]) for(let m of [1,2,4,5]) {
   let C1=(extra?p:1)*t1*m, q=p*C1;
   assert(gcd(q,R)===1,"true CRT period");
   for(let z of [-2*C-1,-C+5,-2,-1,1,3,C+2,2*C+1].filter(z=>gcd(z,C)===1))
   for(let x of [1,2,3,5,7,q-1].filter(x=>gcd(x,q)===1))
   for(let n of [-1,0,1]) for(let o of [-1,0,1]) {
    let j=mod(C1*inv(z,C)+r*mod(A*inv(R,q)*inv(x,q),q),r*q)+n*r*q;
    let ell=mod(t2*x-C1*inv(k,p*t2),t2*q)+o*t2*q;
    let D=(j*ell-A)/C1, V=C1+k*ell,U=j*z-C1,F=z*(j+k*D)-V;
    assert(Number.isInteger(D),"true determinant");
    assert(mod(V,t2)===0 && V!==0,"true neutral gate and nonzero");
    assert(mod(U,r)===0 && U!==0,"true left gate and nonzero");
    assert(mod(F,p)===0 && gcd(V,p)===1 && gcd(j+k*D,p)===1,"true p address");
    assert(mod(z-V*inv(j+k*D,p),p)===0,"lock before r");
    assert(C1*F===U*V-z*k*A,"zero-carrier identity");
    assert(gcd(ell,C1)===1,"same original x unit");
    counts[1]++;
   }
 }
}
for(let [z,extra] of [[1,0],[8,1]]) {
 let [r,p,t1,t2]=[7,11,13,17], j=3,ell=2,k=1,A=j*ell;
 let C1=0; for(let c=t1;c<2*r*p*t1*t2;c+=t1)
    if(mod(c+k*ell,t2)===0 && mod(j*z-c,r)===0 && mod(j*z-c-k*ell,p)===0 && gcd(ell,c)===1){C1=c;break;}
 assert(C1>0 && ((C1%p===0)===(extra===1)),"true j ell=A test");
 assert(j*z-C1!==0 && C1+k*ell!==0,"zero first carrier keeps other denominators");
 const q=p*C1, C=r*p, x=mod(((C1+ell)/t2),q);
 assert(gcd(x,q)===1,"literal zero-row x unit");
 assert(mod(j-C1*inv(z,C)-r*mod(A*inv(r*t2,q)*inv(x,q),q),r*q)===0,
        "same first congruence on determinant zero");
 assert(mod(ell-t2*x+C1,t2*q)===0,"same second congruence on determinant zero"); 
 counts[2]++;
}
// An asymmetric rapidly decreasing test checks the sign of z after Poisson.
// f(h)=exp(-pi(h/H)^2) e(theta h/H), so hat f(-z/C)=H exp(-pi(theta+Hz/C)^2).
for(let C of [77,143,187]) for(let H of [1,2,5]) for(let y of [1,3,C-2]) {
 const theta=.328;
 let Lre=0, Lim=0, R=0;
 for(let h=-100;h<=100;h++){
   const A=2*Math.PI*h*(theta/H+y/C), amp=Math.exp(-Math.PI*(h/H)**2);
   Lre+=amp*Math.cos(A); Lim+=amp*Math.sin(A);
 }
 for(let n=-20;n<=20;n++){let z=y-C*n;R+=H*Math.exp(-Math.PI*(theta+H*z/C)**2);}
 assert(Math.abs(Lre-R)<1e-10 && Math.abs(Lim)<1e-10,"exact signed Poisson normalization");
 counts[3]++;
}
// Exponents in millionths, except doubled rows in units of 1/2e6.
let small=-Infinity,shape=-Infinity,lmin=Infinity,lzero=-Infinity;
for(let s of [147645,147655]) for(let g of [27200,28250]) for(let H of [0,140800]){
 for(let DK of [0,3*s]) for(let DV of [0,g,g+2*s]) for(let x of [0,100000]){
  small=Math.max(small,6*s-1000000-g+H+200-4*x-2*DK-2*DV+Math.max(0,DV-g));
 }
 shape=Math.max(shape,H-s);
 lmin=Math.min(lmin,1000000-g-2*g); // 2*log(Lmin/G) = 1-3g.
 lzero=Math.max(lzero,-1000000+s+g); // 2*log(L0/A).
}
assert(small===-270 && shape===-6845 && lmin===915250 && lzero===-824095,"integer corners");
console.log({signed_k_checks:counts[0],original_shared_p_checks:counts[1],
  first_zero_witnesses:counts[2],signed_poisson_checks:counts[3],
  small_a_numerator_over_2e6:small,large_a_numerator_over_1e6:-200,
  h_gap_over_1e6:shape,doubled_lmin_over_1e6:lmin,doubled_first_zero_over_1e6:lzero});
