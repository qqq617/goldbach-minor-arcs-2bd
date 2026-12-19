// Finite checks for the exact directed marker and rational frame arithmetic.
"use strict";
const demand = (ok, msg) => { if (!ok) throw Error(msg); };
let entries = 0, nonunits = 0;
const mod = (x,p) => ((x % p) + p) % p;
for (const p of [2,3,5,7,11,13,17,19]) {
  for (let A=1; A<p; A++) {
    // Scale both local tables by p-1; compare the union with denominator p^2.
    const hit = (u,m) => (p-1) * Number(mod(u*m-A,p)===0);
    const center = (u,m) => Number(u!==0 && m!==0);
    for (let u=0; u<p; u++) for (let m=0; m<p; m++) {
      const union = fn => {
        let U=0, M=0, B=0;
        for (let v=0; v<p; v++) {
          U += fn(v,m); M += fn(u,v);
          for (let w=0; w<p; w++) B += fn(v,w);
        }
        return p*(U+M)-B;
      };
      const expected = (p-1)*(p*(Number(u!==0)+Number(m!==0))-(p-1));
      demand(union(hit)===expected && union(center)===expected, 'marker');
      if (u!==0 && m===0) {
        demand(union(hit)===p-1, 'one remaining right nonunit');
        nonunits++;
      }
      entries++;
    }
  }
}
// All frame data below are integers in millionths of the A exponent.
const x=149950,y=259950,z0=289950,z1=290050,t=299950;
const regular = q => [3*q-2*x-2*y-t-2*z0, 2*q-3*x-3*y+z1-t];
demand(regular(562500).join() === '-12150,-114600','ordinary frame');
demand(regular(502620).join() === '-191790,-234360','P0-only frame');
demand(13*(x+y)>15*355000, 'U zero-density range');
console.log(JSON.stringify({entries, nonunits, momentInput: 'analytic input not checked by this finite script'}));
