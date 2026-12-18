'use strict';
const assert=require('node:assert/strict');
// Exponents scaled by 4,000,000.
let short=-Infinity,all=-Infinity,minShortAbove=-Infinity,checks=0,signs=0;
for(const S of [590580,590620]) for(const G of [108800,113000]){
 for(const B of [0,196000,296000]){
  const cap=2*S+G-45600+2*B;
  minShortAbove=Math.max(minShortAbove,2*S-cap);
  const E=v=>7*S/2-2000000-G/2-B+8800+(Math.max(v,2*S)-2*S-G)/2;
  assert(E(0)<=E(2*S)&&E(2*S)<=E(cap));
  short=Math.max(short,E(cap));checks++;
 }
 for(const B of [23600,296000]){
  const cap=2*S+G+900;
  const E=7*S/2-2000000-G/2-B+8800+(Math.max(cap,2*S)-2*S-G)/2;
  all=Math.max(all,E);checks++;
 }
}
// Same-sign reflection keeps the chosen actual signed Poisson integer unchanged.
for(const k of [-5,5])for(const nu of [-9,9]){
 const m=Math.sign(k)*nu,n=-11;
 if(m*n>0){assert(m<0&&n<0);assert.equal((-m)*(-n),m*n);signs++;}
}
assert.equal(minShortAbove,-63200);
assert.equal(short,-1230);assert.equal(all,-1580);
console.log({checks,signs,short,all,minShortAbove});

// Additional literal holomorphic test: x exponent -b+(v-2σ-g)/2+.0000375.
// A separate finite derivative ledger has already been charged in E.
let smallShort=-Infinity,smallAll=-Infinity,maxXshort=-Infinity,maxXall=-Infinity,schecks=0;
for(const S of [590580,590620]) for(const G of [108800,113000]){
 const H=v=>Math.max(v,2*S);
 for(const B of [0,296000]){
  const cap=2*S+G-26000+2*B;
  assert(cap-2*S>=82800);
  const X=-B+(cap-2*S-G)/2+150;
  const E=7*S/2-2000000-G/2-B+8800+(H(cap)-2*S-G)/2+X;
  smallShort=Math.max(smallShort,E);maxXshort=Math.max(maxXshort,X);schecks++;
 }
 for(const B of [14000,296000]){
  const cap=2*S+G+900;
  const X=-B+(cap-2*S-G)/2+150;
  const E=7*S/2-2000000-G/2-B+8800+(H(cap)-2*S-G)/2+X;
  smallAll=Math.max(smallAll,E);maxXall=Math.max(maxXall,X);schecks++;
 }
}
assert.equal(smallShort,-4280);assert.equal(smallAll,-5380);
assert.equal(maxXshort,-12850);assert.equal(maxXall,-13400);
console.log({schecks,smallShort,smallAll,maxXshort,maxXall});
