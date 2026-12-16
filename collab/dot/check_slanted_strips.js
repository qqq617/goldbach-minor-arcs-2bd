// Run with node check_slanted_strips.js (no dependencies).
const assert = (x,msg) => { if(!x) throw Error(msg); };
const mod=(x,n)=>((x%n)+n)%n;
const gcd=(x,y)=>y?gcd(y,x%y):Math.abs(x);
const pow=(x,y,p)=>{let z=1;for(;y;y=Math.floor(y/2),x=x*x%p)if(y%2)z=z*x%p;return z;};
const inv=(x,p)=>{for(let y=1;y<p;y++)if(mod(x*y,p)===1)return y;throw Error('nonunit');};
const prime=p=>{for(let i=2;i*i<=p;i++)if(p%i===0)return false;return p>1;};
let projections=0,rational=0,clean=0,nonrationalCollision=0;
for(const u of [101,103,107,109])for(const r of [131,137,139]){
 const c=u*r;
 let rows=[];
 for(let d=67;d<=113;d++)if(prime(d)&&d!==u){
  let ds=[];
  for(let g=1;g<=4;g++)if((u-d)%g===0 && 2*Math.abs((u-d)/g)<u)
    ds.push({d,g,l:(u-d)/g,x:mod(g*inv(d,c),c)});
  rows.push(ds);
 }
 for(let a=0;a<4;a++)for(let b=0;b<4;b++)for(let lambda=1;lambda<=6;lambda++){
  const hist=new Map(), exact=new Map();
  for(const P of rows.map(x=>x[a]).filter(Boolean)) for(const Q of rows.map(x=>x[b]).filter(Boolean)){
   if(P.d===Q.d)continue;
   const n=P.g*Q.d-lambda*Q.g*P.d, d=P.d*Q.d,g=gcd(n,d);
   assert(g===1 && n!==0,'no cancellation of distinct prime denominators');
   const key=n+'/'+d;
   assert(!exact.has(key),'a fixed layer-pair has no rational collision');
   exact.set(key,1);rational++;
   const x=mod(P.x-lambda*Q.x,c);
   assert(x===mod(n*inv(d,c),c),'rational reduction');
   assert(mod(x,u)===mod(-inv(P.l,u)+lambda*inv(Q.l,u),u),'first CRT coordinate');
   hist.set(x,(hist.get(x)||0)+1);
   projections++;
  }
  for(const v of hist.values())if(v===1)clean++;else nonrationalCollision+=v;
 }
}
const c=11*17;
let p=c+1;for(;!prime(p);p+=c){}
let w=2;for(;w<p;w++)if(pow(w,c,p)===1 && pow(w,c/11,p)!==1 && pow(w,c/17,p)!==1)break;
assert(w<p,'primitive root of unity');
const e=t=>pow(w,mod(t,c),p), A=3;
const vs=[];
for(const s of [5,7,13,19]) for(const a of [-2,-1,1,2])vs.push([mod(a*inv(s,c),c),mod(7*a*a+11*s+2*a,p)]);
const T=y=>mod(vs.reduce((v,[n,b])=>v+b*e(A*n*y),0),p);
let identities=0;
for(let lambda=1;lambda<=9;lambda++){
 const coeff=Array.from({length:c},()=>new Map());
 for(const [n,b] of vs)for(const [mu,d] of vs){
  const eta=mod(lambda*n-mu,c);
  let f=coeff[eta];f.set(n,mod((f.get(n)||0)+b*d,p));
 }
 const W=(eta,delta)=>mod([...coeff[eta]].reduce((a,[n,b])=>a+b*e(A*n*delta),0),p);
 for(let x=0;x<c;x+=11)for(let y=0;y<c;y+=13){
  const delta=mod(x-lambda*y,c);
  let z=0;for(let eta=0;eta<c;eta++)z=mod(z+e(A*eta*y)*W(eta,delta),p);
  assert(z===mod(T(x)*T(-y),p),'slanted product identity');identities++;
 }
 for(let eta=0;eta<c;eta++){
  let lhs=0;for(let d=0;d<c;d++)lhs=mod(lhs+W(eta,d)*W(eta,-d),p);
  const rhs=mod(c*[...coeff[eta].values()].reduce((a,b)=>a+b*b,0),p);
  assert(lhs===rhs,'Parseval via exact finite-field orthogonality');
 }
}
console.log({projections,rational,clean,nonrationalCollision,identities,parseval:9*c});
