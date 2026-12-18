// Node / ordinary ECMAScript. Exact neutral mean and changed projective flag checks.
const a=(x,s)=>{if(!x)throw Error(s)};
const md=(x,p)=>((x%p)+p)%p;
let loc=[0,0],zeros=[0,0],phase=0,split=0,overlap=0;
for(let p of [5,7,11,13]) for(let j=-5;j<=5;j++)for(let D=-5;D<=5;D++)
for(let C=-2;C<=2;C++)for(let l=-3;l<=3;l++)for(let k of [-2,-1,1,2]){
 const A=j*l-C*D;if(md(k*A,p)===0)continue;
 for(let i of [0,1]){
  const slope=j+i*k*D,constant=C+i*k*l;
  let exact=0;for(let u=0;u<p;u++)exact+=(p+1)*(md(constant+slope*u,p)===0)-1;
  a(exact===1-(p+1)*(md(slope,p)===0),"exact mean at neutral prime");
  loc[i]++;if(md(slope,p)===0)zeros[i]++;
 }
 for(let d of [1,2,3]){ // original M has second column multiplied by d, unit mod p.
   const WMW=[-l,D,C,-j], imageE1=[WMW[0],WMW[2]],imageE2=[WMW[1],WMW[3]];
   for(let sl of [0,k]){
    a((md(imageE1[1]-sl*imageE1[0],p)===0)===(md(d*(C+sl*l),p)===0),"original line through e1");
    a((md(imageE2[1]-sl*imageE2[0],p)===0)===(md(j+sl*D,p)===0),"marked line through e2");
    phase++;
   }
 }
}
for(let [p,q] of [[5,7],[7,11],[11,13]]) {
 const T=p*q,w=(j,s)=> +(md(j,s)===0)-1/(s+1), mean=(s)=>1/(s*(s+1));
 for(let m=-2*T;m<=2*T;m++){
   let C=[0,0],P=[0,0],Q=[0,0],B=[0,0];
   for(let u=0;u<T;u++){
     const ang=2*Math.PI*md(m*u,T)/T,cs=Math.cos(ang),sn=Math.sin(ang);
     const F=w(u,p),G=w(u-1,q);
     for(let i=0;i<2;i++){let x=i?sn:cs; C[i]+=F*G*x; P[i]+=mean(p)*G*x;Q[i]+=F*mean(q)*x;B[i]+=mean(p)*mean(q)*x;}
   }
   for(let i=0;i<2;i++){
     a(Math.abs(P[i]-(m%p===0?C[i]:0))<1e-8,"true whole p mode projection");
     a(Math.abs(Q[i]-(m%q===0?C[i]:0))<1e-8,"true whole q mode projection");
     a(Math.abs(P[i]+Q[i]-B[i]-((m%p===0||m%q===0)?C[i]:0))<1e-8,"exact marked union with intersection");
   }
   split++;
 }
}
for(let [p,q] of [[5,7],[7,11],[11,13]]) for(let d of [1,2,3])for(let z=-30;z<=30;z++) {
 const w=30,maxC=p;
 let count=0;
 for(let c=-maxC;c<=maxC;c++)if(md(c,p)===0)for(let zp=-w;zp<=w;zp++)if(md(zp-z-d*c,q)===0)count++;
 a(count<=(1+2*Math.floor(maxC/p))*(1+Math.floor(2*w/q)),"true fixed-prime + moving-prime overlap");
 overlap++;
}
// Exponents in half-millionths (denominator 2e7, theta=7/64).
const den=2e7;let sgl=-Infinity,it=-Infinity,empty=-Infinity;
for(let s of [147645,147655])for(let g of [27200,28250]){
 const theta=2187500, derivative=64000;
 sgl=Math.max(sgl,50*s-10000000+theta+derivative);
 it=Math.max(it,40*s-10000000+theta+derivative);
 empty=Math.max(empty,10*(g+s)-10000000+theta+derivative);
}
a(sgl===-365750&&it===-1842300&&empty===-5989450,"exact marked exponents");
a(zeros.every(x=>x>0)&&loc.every(x=>x>0),"both live slope cases");
console.log({local_mean_counts:loc,zero_slopes:zeros,changed_flags:phase,exact_mode_unions:split,
  cross_z_overlaps:overlap,single_mark_over_2e7:sgl,intersection_over_2e7:it,empty_fallback_over_2e7:empty});
