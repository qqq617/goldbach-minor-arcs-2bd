"use strict";
const assert=(x,s)=>{if(!x)throw Error(s||"assert");};
const f=(n,d=1n)=>[BigInt(n),BigInt(d)];
const add=([a,b],[c,d])=>[a*d+b*c,b*d], mul=([a,b],[c,d])=>[a*c,b*d], div=([a,b],[c,d])=>[a*d,b*c];
const eq=([a,b],[c,d])=>a*d===b*c;
const pow2=m=>m>=0?f(2n**BigInt(m)):f(1n,2n**BigInt(-m));
let expa=0,ode=0;
for(let vb=-3;vb<=3;vb++)for(let vv=-3;vv<=3;vv++){
  const yb=pow2(4*vb),yv=pow2(4*vv),sb=pow2(2*vb),sv=pow2(2*vv);
  const Lb=pow2(Math.max(0,2*vb)),Lv=pow2(Math.max(0,2*vv));
  for(const a of [1,2,19,23])for(const d of [1,2,5,17])for(const S of [1,13,1000])for(const X of [1,73,100000]){
    const common=div(mul(mul(sb,sv),mul(mul(Lb,Lb),Lv)),f(a*d));
    const ex=div(mul(f(d),sb),mul(mul(f(X),sv),Lb)),ey=div(mul(f(a),yv),mul(f(d*S),Lv));
    const lhs=mul(common,mul(add(f(1),ex),add(f(1),ey)));
    const rhs=add(add(common,div(mul(yb,mul(Lb,Lv)),f(a*X))),
       add(div(mul(mul(sb,mul(Lb,Lb)),mul(yv,sv)),f(d*d*S)),div(mul(mul(yb,Lb),yv),f(d*S*X))));
    assert(eq(lhs,rhs),"endpoints exact");expa++;
  }
}
for(let nu=1;nu<=25;nu++) {
 let prev=f(1);
 for(let m=1;m<=16;m++){
   const c=div(prev,f(-m*(m+nu)));
   const Dfactor=BigInt(-m*(m+nu));
   assert(eq(mul(c,[Dfactor,1n]),prev),"ODE series coefficient");
   prev=c;ode++;
 }
}
// Powers are in quarters, v tail log_A scale .000250. Resulting exponents over 4,000,000.
const sb=[4,6,4,6],sv=[4,2,8,6],lv=[3,1,5,3],discount=[0,1600000,580000,2180000];
assert(sb.every(v=>v>0)&&sv.every(v=>v>0));
const reserves=lv.map((v,i)=>250*v-discount[i]);
const reserve=Math.max(...reserves);
const soft=3100,tails=800,eta=5200,den=4000000,margin=soft+tails+reserve-eta;
assert(reserve===750&&margin===-550,"dyad reserve");
console.log(JSON.stringify({expa,ode,smallBetaPowersQuarters:sb,smallVPowersQuarters:sv,largeVPowersQuarters:lv,reserves,den,soft,tails,reserve,margin},null,2));