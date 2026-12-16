// node check_primitive_row_projection.js
const mod=(x,n)=>((x%n)+n)%n;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
const pow=(a,b,p)=>{let r=1;for(;b;b=Math.floor(b/2),a=a*a%p)if(b%2)r=r*a%p;return r;};
const inv=(x,p)=>{for(let y=1;y<p;y++)if(mod(x*y,p)===1)return y;throw Error("not unit");};
const prime=p=>{for(let k=2;k*k<=p;k++)if(p%k===0)return false;return p>1;};
const assert=x=>{if(!x)throw Error("identity failed")};
const c=385;
let Q=c+1;while(!prime(Q))Q+=c;
let w=2;while(!(pow(w,c,Q)===1 && [5,7,11].every(p=>pow(w,c/p,Q)!==1)))w++;
const e=(j,n)=>pow(w,mod(j,n)*(c/n),Q);
const outerA=13;
const table=[];
for(const u of [13,17,19])for(const v of [23,29])for(const a of [-4,-2,-1,1,2,4])
 if(gcd(a,u*v)===1)table.push({u,v,s:u*v,a,t:mod(a*inv(u*v,c),c),b:mod(a*a+u+2*v,Q)});
let projected=0,ramanujan=0;
for(const m of [5,7,11,35,55,77]){
 const d=c/m;
 for(const kind of ["all","off","u","v"]){
 const keep=(x,y)=>kind==="all"||kind==="off"&&x.u!==y.u&&x.v!==y.v||kind==="u"&&x.u===y.u||kind==="v"&&x.v===y.v;
 const pairs=table.flatMap(x=>table.filter(y=>keep(x,y)).map(y=>[x,y]));
 const B=(x,prim)=>mod(pairs.reduce((v,[a,b])=>v+(prim&&(a.t-b.t)%m?0:mod(a.b*b.b,Q)*e((a.t-b.t)*x,c)),0),Q);
 const Z=Array(d).fill(0);
 for(let z0=1;z0<d;z0++)if(gcd(z0,d)===1){
   const x0=mod(outerA*inv(z0,d),d);
   const xb=mod(x0*inv(m,d),d)*m;
   const projectedAverage=mod(Array.from({length:m},(_,j)=>B(xb+j*d,false)).reduce((a,b)=>a+b,0)*inv(m,Q),Q);
   Z[z0]=B(xb,true);
   assert(projectedAverage===Z[z0]);projected++;
 }
 for(let k=1;k<c;k++)if(gcd(k,c)===1 && k%9===1){
   let L=0;for(let z=1;z<c;z++)if(gcd(z,c)===1) L=mod(L+B(mod(outerA*inv(z,c),c),true)*e(k*z,c),Q);
   let R=0;for(let z0=1;z0<d;z0++)if(gcd(z0,d)===1) R=mod(R+Z[z0]*e(k*inv(m,d)*z0,d),Q);
   assert(L===mod((prime(m)?-1:1)*R,Q));ramanujan++;
 }
 }
}
console.log({projected,ramanujan});
