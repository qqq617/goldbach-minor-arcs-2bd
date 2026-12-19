"use strict";
// Use integer exponent numerators, powers of A; endpoint operations exact.
const D=1000000, M=589900, J=511000, Pmin=139380;
if(13*M-15*J!==3700)throw Error("strict density margin");
if(5*Pmin<=J)throw Error("explicit formula remainder");
if(562500+2620>=M)throw Error("no simultaneous-period endpoint");
let weights=0;
for(const P of [[289950,299950],[289950,139380,160620],[290050,149700,150350]])
for(const b of [[.4,.61,.99],[.501,.768,.87],[.7,.7,.7]])
for(const w of [[.1,.2,2.7],[7,0,5],[10,15,2]]){
 const W=w.reduce((x,y)=>x+y,0),S=P.reduce((x,y)=>x+y,0);
 const z=b.map(x=>Math.exp((x-1)*8));
 let p=1;
 for(const e of P)p*=z.reduce((s,x,i)=>s+w[i]*x**(e/S),0);
 const upper=W**(P.length-1)*z.reduce((s,x,i)=>s+w[i]*x,0);
 if(p>upper*(1+1e-12))throw Error("joint finite Holder/Jensen");
 weights++;
}
const data={exponentDenominator:D,thresholdDifferenceNumerator:13*M-15*J,thresholdDifferenceDenominator:15*D,verticalErrorMargin:5*Pmin-J,periodGap:M-562500-2620,weights};
if(typeof text==="function")text(data);else console.log(data);