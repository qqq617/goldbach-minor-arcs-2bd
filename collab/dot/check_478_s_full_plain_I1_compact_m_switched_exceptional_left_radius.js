"use strict";
// Exact denominator 10^7, but express each affine row with common multiplicative 64.
const den=10000000, smin=1476450,smax=1476550,bmin=740000,bmax=810000;
const thetaNum=7, thetaDen=64;
const E=(s,z,b)=>thetaDen*(3*s-den/2+z/2-b)+thetaNum*(den/2+Math.max(0,2*b-z-4*s+den/2));
let corners=0,fullWeight= -Infinity,worst=-Infinity, checkedSwitches=0;
for(const s of [smin,smax])for(const b of [bmin,bmax]){
 const f=2*b-5*s+den/2;
 fullWeight=Math.max(fullWeight,f);
 if(f>=0)throw Error("top K weight not absorbed");
 for(const z of [0,s]){
  const physicalEndpoint=2*s+z-den/2,physicalMain=3*s+z/2-den/2;
  if(physicalEndpoint>physicalMain)throw Error("lost true K normalization");
  if(E(s,z,b)>E(s,s,b))throw Error("wrong endpoint dominance");
  worst=Math.max(worst,E(s,z,b));corners++;
 }
 const zSwitch=2*b-4*s+den/2;
 if(0<zSwitch&&zSwitch<s){
  if(E(s,zSwitch,b)>E(s,s,b))throw Error("interior branch");
  checkedSwitches++;
 }
}
if(thetaDen/2-thetaNum<=0||worst!==-1612800||fullWeight!==-762250)throw Error("wrong exact result");
console.log(JSON.stringify({corners,checkedSwitches,worst,denominator:thetaDen*den,fullWeight,weightDenominator:den}));