// Exact full-level ordinary proper spectral checks (finite algebra and exponents).
const assert=(p,m)=>{if(!p)throw Error(m);};
const mod=(x,m)=>(x%m+m)%m;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
function inv(a,m){if(m===1)return 0;let x=mod(a,m),v=m,s=1,t=0;while(v){let q=Math.floor(x/v);[x,v]=[v,x-q*v];[s,t]=[t,s-q*t];}assert(x===1,"nonunit");return mod(s,m);}
const det=([a,b,c,d])=>a*d-b*c;
const sq=([a,b,c,d])=>[a*a+b*c,a*b+b*d,c*a+d*c,c*b+d*d];
let AL=0,otherAL=0,gram=0,b1old=0,b2old=0,Qunit=0,short=0,Farey=0,deltaEq=0;
for(const [r,p,t1,t2] of [[11,13,17,19],[7,11,13,17],[17,19,23,29]]){
 const Q=r*p,T=t1*t2,R=r*t1,P=p*t2,N=Q*T;
 for(const q of [r,p,t1,t2]){
   const M=N/q,u=inv(q,M),v=(q*u-1)/M;
   let W=[q*u,v,N,q]; // W_q normalized by sqrt(q)
   const lower=[u,v,M,q];
   assert(det(W)===q&&det(lower)===1&&lower[2]%M===0,"exact Wq times lower dilation");
   const W2=sq(W).map(n=>n/q);
   assert(W2.every(Number.isInteger)&&det(W2)===1&&W2[2]%N===0,"true Wq old flip twice");++AL;
   for(const E of [1,R/gcd(R,q),M])if(gcd(E,q)===1){
     const C=N/E,a=inv(E,C),b=(E*a-1)/C,
           mat=[E*a,q*b,N/q,E];
     assert(det(mat)===E&&mat[2]%M===0&&gcd(E,M/E)===1,"prime-to-dropped-AL lower gauge");++otherAL;
   }
   const flipped=R%q===0;
   for(const eig of [-2,-1,0,1,2]){
     const alpha=Math.sqrt(q)*eig/(q+1), a=1/((q+1)*(1-alpha*alpha)),b=-alpha*a;
     assert(Math.abs((q+1)*(a+alpha*b)-1)<1e-12&&Math.abs((q+1)*(b+alpha*a))<1e-12,"true inverse Gram");
     const unit=flipped?b:a;
     assert(Math.abs(unit)<=2/q,"unit old no extra q loss");++gram;
     if(flipped){
       const e1=b*eig+a*Math.sqrt(q);
       assert(Math.abs(e1)<=4/Math.sqrt(q),"left one old power real right flip");++b1old;
       const e2=b*(eig*eig-1)+a*Math.sqrt(q)*eig;
       assert(Math.abs(e2)<=8/Math.sqrt(q),"left square includes no second dilation");++b2old;
     }
   }
 }
 for(const a of [1,31])for(const del of [1,37])for(const d of [1,31,37])
 for(const eps of [-1,1]){
   const hlist=[...Array(2*Math.min(r,p)-1).keys()].map(n=>n-(Math.min(r,p)-1)).filter(h=>h&&gcd(h,Q)===1);
   const seen=new Map();
   for(const h of hlist){const m=mod(eps*a*T*h*inv(del,Q),Q);
     assert(!seen.has(m)&&gcd(m,Q)===1,"true unique h per class");seen.set(m,h);++Qunit;
   }
   for(const V of [71,351,1201]){
     let count=0;
     for(let v=1;d*v<=V;v++)if(gcd(d*v,N)===1&&seen.has(mod(d*v,Q)))++count;
     assert(count<=hlist.length*(1+V/(d*Q)),"true good-divider shortened right norm");++short;
   }
 }
 for(const b of [1,r,t1,r*r,t1*t1,r*t1])for(const sign of [-1,1]){
   let rows=[];
   for(let d=1;d<=80;d++)if(gcd(d,N)===1&&gcd(d,b)===1){
     const x=mod(sign*b*inv(P,d),d);assert(gcd(x,d)===1,"exact reduced k denominator");
     for(const [y,e] of rows){
       const cross=x*e-y*d;
       assert(cross!==0,"same signed k fractions distinct");
       assert(Math.abs(cross)>=1,"literal Farey spacing");++Farey;
     }
     rows.push([x,d]);
   }
 }
 for(const a of [1,31])for(const del of [1,37])for(const V of [23,57,71])
 for(const C of [11,13]){
   // Exact replacement of v* and Voronoi scalars in the physical square.
   const [aa,dd,qq,tt,vv,cc]=[a,del,Q,T,V,C].map(BigInt);
   const VstarNum=aa*qq*qq*tt*cc,VstarDen=dd*vv;
   const rawNum=vv*vv*VstarNum,rawDen=VstarDen*aa*aa*qq*qq*tt;
   assert(rawNum*aa*dd===rawDen*vv*cc,"right Voronoi physical cancellation");
   ++deltaEq;
 }
}
let older=-Infinity,twopow=-Infinity,cont=-Infinity,physical=0;
for(const s of [145000,147655])for(const g of [27200,40000]){
 // old/one prime and continuous output in 1/4M units; square case in 1/256M.
 older=Math.max(older,10*s-2000000-2*g+437500+24000);
 twopow=Math.max(twopow,540*s-98464000);
 cont=Math.max(cont,6*s-2000000+2*g+24000);++physical;
}
assert(older===-116350&&twopow===-18730300&&cont===-1010070,"true conservative spectral corners");
console.log({AL,otherAL,gram,b1old,b2old,Qunit,short,Farey,deltaEq,physical,older,twopow,cont});