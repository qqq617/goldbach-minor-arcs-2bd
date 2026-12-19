"use strict";
function ok(x,m){if(!x)throw Error(m);}
const primes=[3,5,7,11], offsets=[0,0.1,0.71,1.93,4.2], size=16, Pidx=10;
const n=primes.reduce((x,y)=>x*y,1), I=primes.reduce((x,y)=>x*(1+y),1);
const d=Array.from({length:size},(_,a)=>primes.reduce((x,p,i)=>(a>>i&1)?x*p:x,1));
let gramCount=0, supports=0;
for(const t of offsets){
 const aa=primes.map(p=>2*Math.sqrt(p)*Math.cos(t*Math.log(p))/(p+1));
 const first=Array.from({length:size},(_,j)=>aa.reduce((x,a,i)=>x*((j>>i&1)?-a:1)/(1-a*a),1)/I);
 for(let i=0;i<size;i++){
  let sum=0;
  for(let j=0;j<size;j++){const gram=I*aa.reduce((x,a,k)=>x*((i^j)>>k&1?a:1),1);sum+=gram*first[j];gramCount++;}
  ok(Math.abs(sum-(i===0))<2e-12,"Gram inverse first column");
 }
 for(let a=0;a<size;a++)for(let m=1;m<=120;m++){
   const j=d[a^Pidx], count=Math.floor(m/j);
   ok(count<=m/j+1e-12 && (m>=j || count===0),"positive support/multiples");
   supports++;
 }
}
let lhs=0;for(let a=0;a<size;a++)lhs+=1/Math.sqrt(d[a]*d[a^Pidx]);
let rhs=1;for(let i=0;i<primes.length;i++){const p=primes[i];rhs*=Pidx>>i&1?2/Math.sqrt(p):(1+1/p);}
ok(Math.abs(lhs-rhs)<1e-12,"mixed Gram harmonic");
let scalars=0;
for(const W of [19,41,81])for(const G of [4,7,29])for(const H of [5,16,34])for(const a of [1,2,4]){
 const R=d[5], P=d[Pidx], Q=d[3], ell=77*a, Mp=R*R*P/W, Xi=29;
 const val=W/(R*Math.sqrt(P)*Xi*G)*Mp*G*H*(1+ell/Q)/(n*Math.sqrt(P));
 ok(Math.abs(val-H*(1+ell/Q)/(P*Xi))<1e-12,"original scalar");
 scalars++;
}
let num=-1n<<60n,corners=0; // denominator 4,000,000
const den=4000000n;
for(const sigma of [590580n,590620n])for(const g of [108800n,160000n])for(const w of [-4000n,4000n])for(const e of [-4000n,4000n])for(const v of [0n,1100n]){
 const Xi=(den-sigma-g+w-v)/2n;
 const exponent=(e>0n?e:0n)-Xi+14800n+4000n;
 if(exponent>num)num=exponent;
 corners++;
}
ok(num===-1599340n,"corner "+num);
({gramCount,supports,scalars,corners,worstNumerator:String(num)});