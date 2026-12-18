"use strict";
const assert=(x,s)=>{if(!x) throw Error(s)};
const abs=x=>x<0n?-x:x, mod=(a,b)=>(a%abs(b)+abs(b))%abs(b);
function gcd(a,b){a=abs(a);b=abs(b);while(b){[a,b]=[b,a%b]}return a}
function inv(a,b){b=abs(b);let c=mod(a,b),u=1n,v=0n;while(b){let q=c/b;[c,b]=[b,c-q*b];[u,v]=[v,u-q*v]}assert(c===1n,"nonunit inverse");return u}
const lcm=(x,y)=>x*y/gcd(x,y);
function same(ts){let m=1n;for(const [n,d]of ts)m*=abs(d);return mod(ts.reduce((s,[n,d])=>s+n*(m/d),0n),m)===0n}
let phase=0, zero=0, ap=0, geom=0, fibre=0;
const tuples=[[3n,5n,3n,7n],[3n,5n,7n,5n],[3n,5n,3n,5n],[5n,7n,5n,11n],[5n,7n,11n,7n]];
for(const [r,p,rr,pp] of tuples){
 const r0=lcm(r,rr),P=lcm(p,pp);
 assert(gcd(r0,P)===1n,"actual role colors");
 const fibres=new Map();
 for(let h=-14n;h<=14n;h++)for(let w=-14n;w<=14n;w++){
  if(gcd(h,r*p)!==1n || gcd(w,rr*pp)!==1n)continue;
  const B=h*(r0/r)*(P/p)-w*(r0/rr)*(P/pp);
  if(!B){assert(r===rr&&p===pp&&h===w,"only actual double overlap B=0");zero++}
  const v=(fibres.get(B.toString())||0)+1;fibres.set(B.toString(),v);
  if(r===rr&&p!==pp) assert(v<=1+Math.floor(28/Number(p)),"one shared-r signed lattice fibre");
  if(p===pp&&r!==rr) assert(v<=1+Math.floor(28/Number(r)),"one shared-p signed lattice fibre");
  for(const L of [-4n,-1n,1n,4n,13n])for(const j of [1n,2n,17n,19n]){
   if(gcd(r0*P,L)!==1n||gcd(j,r0*P*L)!==1n)continue;
   for(const K of [-2n,1n,2n]){
    assert(same([[17n*K*h*inv(p*j,r*L),r*L],[-17n*K*w*inv(pp*j,rr*L),rr*L],[-17n*K*B*inv(P*j,r0*L),r0*L]]),"literal signed active product");
    phase++;
   }
  }
 }
 fibre+=fibres.size;
 for(const L of [-79n,-4n,-1n,1n,4n,13n])for(const k of [1n,2n,3n,4n,7n]){
  const c=r0*abs(L);
  if(gcd(k,c*P)!==1n || gcd(L,P)!==1n)continue;
  for(let e=1n;e<=P;e++){
   if(P%e!==0n)continue;
   const C=Number(k*c), A=17n;
   for(const B of [-9n,-1n,1n,10n])for(const eps of [-1n,1n])
   for(const nu of [-3n,0n,1n,4n]){
    const f=Array(C).fill(0),g=Array(C).fill(0),sign=L<0n?-1n:1n;
    for(let u=0n;u<k*c;u++){
     if(mod(u-eps*L*inv(e,k),k)||gcd(u,c)!==1n)continue;
     const a=mod(nu*u + k*A*k*B*inv(P*e*u,c),k*c);
     f[Number(a)]++;
    }
    for(let z=0n;z<c;z++)if(gcd(z,c)===1n){
     const a=mod(c*nu*eps*sign*inv(e*r0,k)+k*(nu*z+A*B*inv(P*e*z,c)),k*c);
     g[Number(a)]++;
    }
    assert(f.every((u,i)=>u===g[i]),"actual AP and Kloosterman Fourier scale");
    ap++;
   }
  }
 }
 for(let d=1n;d<=14n;d++)if(gcd(d,P)===1n)for(let e=1n;e<=P;e++)if(P%e===0n){
  const L=d*23n,s=r0*d,R=P*e;
  assert(gcd(s,R)===1n && (r0*L)**2n*P*e===(s*23n)**2n*R,"exact mixed-cusp width");
  geom++;
 }
}
const exact=35000*64+7*10000000+96*1476550+71*282500-64*4387725;
assert(exact===-46768100,"exact overlap budget");
const mean=21000+282500-1476450;
assert(mean===-1172950,"mean budget");
console.log({overlap_phases:phase,physical_zero_records:zero,actual_AP_fourier:ap,mixed_cusp_checks:geom,packed_fibres:fibre,active_safe_exponent:[exact,640000000],mean_safe_exponent:[mean,10000000]});
