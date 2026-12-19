"use strict";
const assert=(b,m)=>{if(!b)throw Error(m||"assert");};
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;};
const mod=(a,m)=>((a%m)+m)%m;
const inv=(a,m)=>{if(m===1)return 0;let [s,t,x,y]=[mod(a,m),m,1,0];while(t){const q=Math.floor(s/t);[s,t,x,y]=[t,s-q*t,y,x-q*y];}assert(s===1);return mod(x,m);};
const U=m=>Array.from({length:m},(_,i)=>i).filter(i=>gcd(i,m)===1);
const e=(x,n)=>[Math.cos(2*Math.PI*mod(x,n)/n),Math.sin(2*Math.PI*mod(x,n)/n)];
let farey=0,cases=0,local=0,steps=0,ratios=0;
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,13],[7,11,13,17],[11,13,17,19]]){
 const Q=r*p,T=t1*t2,R=r*t1,Pp=p*t2,P=p*t1,N=Q*T;
 const ks=Array.from({length:35},(_,i)=>i+2).filter(k=>gcd(k,N)===1);
 for(const b of [1,r,p,t1,t2,r*r,r*p,t1*t2])for(const eps of [-1,1]){
   const a=ks.map(k=>[mod(eps*b*inv(Pp,k),k),k]);
   for(let i=0;i<a.length;i++)for(let j=i+1;j<a.length;j++){
     const [x,k]=a[i],[y,l]=a[j],d=mod(x*l-y*k,k*l);
     assert(gcd(x,k)===1&&gcd(y,l)===1);assert(Math.min(d,k*l-d)>=1);farey++;
   }
 }
 const H=Math.min(r,p);
 const h=Array.from({length:2*H-1},(_,i)=>i-H+1).filter(i=>i!==0);
 for(const d of [1,r,p,Q]){
   const q=Q/d;
   for(const cc of [1,2,3,5,7,11,17].filter(x=>gcd(x,Q)===1))for(const ep of [-1,1]){
     const mu=(d===1||d===Q)?1:-1, shortU=U(q), all=U(Q), di=inv(d,q);
     const fh=u=>{const w=[0,0];for(const n of h){const E=e(-ep*n*u*di,q);w[0]+=(n%5)*E[0];w[1]+=(n%5)*E[1];}return w;};
     const shortNorm=shortU.reduce((s,u)=>{let w=fh(u);return s+(w[0]**2+w[1]**2)/(d*d*q);},0);
     let directNorm=0;
     for(let j=0;j<q;j++){
       const w=[0,0],v=[0,0];
       for(const u of all)for(const n of h){const E=e(-ep*n*u+cc*u*d*j,Q);w[0]+=(n%5)*E[0]/Q;w[1]+=(n%5)*E[1]/Q;}
       for(const u of shortU){const E=e(cc*u*j,q),a=fh(u);v[0]+=mu*(E[0]*a[0]-E[1]*a[1])/Q;v[1]+=mu*(E[1]*a[0]+E[0]*a[1])/Q;}
       assert(Math.abs(w[0]-v[0])+Math.abs(w[1]-v[1])<1e-7);directNorm+=w[0]**2+w[1]**2;cases++;
     }
     assert(Math.abs(directNorm-shortNorm)<1e-7);local++;
     for(const a2 of [2,3,5,7,13].filter(x=>gcd(x,q)===1)){assert(new Set(Array.from({length:q},(_,j)=>mod(a2*j,q))).size===q);steps++;}
   }
 }
 for(const A of [10,100,1000])for(const VD of [100,1000])for(const W of [40,400])for(const B of [50,500])for(const a of [1,3])for(const de of [1,3]){
 const C=Math.sqrt(A*W*VD)/(Q*Math.sqrt(T)),k=3,G=4,H=7,yb=0.8,yv=1.3,Bs=k*k*N/B*yb,Vs=a*Q*Q*T/(de*VD)*yv;
 const lhs=C*Math.sqrt(P)/(A*G*t1)*B/(k*Math.sqrt(N))*1/(a*Q*Math.sqrt(T))*Math.sqrt(G*Bs*H*Vs/Q);
 const rhs=Math.sqrt(W*B*H/(A*G))*Math.sqrt(yb*yv/(a*de))*Math.sqrt(P)/(t1*Q**1.5*Math.sqrt(T));
 assert(Math.abs(lhs/rhs-1)<1e-12);ratios++;
 }
}
const den=256000000,theta=28; let margins={},corners=0,minY=Infinity;
const record=(name,val)=>{if(!(name in margins)||val>margins[name])margins[name]=val;assert(val<0);corners++;};
for(const s of [145000,147655])for(const g of [27200,40000])for(const eta of [0,1300]){
 const E=896*s-128000000-128*g,D=E+563200;
 record("holo",D-2*2800*256);record("cont",D-5600*256);
 record("unitDeep",D+14e6+128*g+128*eta+500*256-78000*256);
 minY=Math.min(minY,5*s-500000-2275);
 const bFloor2=g+2*s+eta+1000;
 assert(bFloor2<3*s);assert(2*(bFloor2-s)<3*s);assert(2*(bFloor2-2*s)<2*s);
 for(const [b,o] of [[1,0],[1,1],[2,0],[2,1],[2,2]]){
   const c=b===1?-128*s:128*g-256*s;
   const l=b===1?-128*s:o===0?-256*s:o===1?(-128+theta)*s:-128*s;
   record("nonunit",E+2560000+c+l+14000000+64*Math.max(0,500000-(4-o)*s));
 }
 record("nonunitDirect",D-128*s);
}
assert(minY===222725&&minY>2*78000);
assert(margins.holo===-53120&&margins.cont===-53120&&margins.unitDeep===-811520&&margins.nonunit===-16772160);
console.log(JSON.stringify({farey,cases,local,steps,ratios,corners,den,margins,minY},null,2));