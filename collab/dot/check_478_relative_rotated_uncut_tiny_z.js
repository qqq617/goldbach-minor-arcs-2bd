// Node or V8. Exact budget and four-term norm identity for tiny uncut z.
"use strict";
const D=4000000;
const unpooled=67170+1950, kpool=54400, modes=2000;
const caps=[unpooled-kpool+modes+500,unpooled-kpool+modes+1500];
const pay=19200;
if(caps.join()!=="17220,18220") throw Error(caps);
if((caps[0]-pay)!==-1980||(caps[1]-pay)!==-980) throw Error("margins");
if(caps[1]-295240!==-277020) throw Error("occupancy floor");
let n=0;
for(const M of [9n,21n,105n]) for(const Q of [3n,7n])
for(const T of [5n,11n]) for(const g of [1n,2n,5n])
for(const d of [1n,3n,7n]) for(const a of [1n,2n,11n])
for(const zDen of [3n,9n,64n]){
 const N=Q*T, Xnum=d*M*a, Xden=g*zDen;
 // Divide (1+X/Q)(1+X/N)/d² by M/Q and clear denominators.
 const num=(Q*Xden+Xnum)*(N*Xden+Xnum)*Q;
 const den=Q*N*Xden**2n*d**2n*M;
 const rd=M*d*d*g*g*zDen*zDen*N;
 const rn=Q*g*g*zDen*zDen*N+a*M*d*g*zDen*N+
          a*Q*M*d*g*zDen+a*a*M*M*d*d;
 if(num*rd!==rn*den) throw Error("normalized four terms");
 n++;
}
const result={denominator:D, tinyZ:1200, caps, strict:[caps[0]-pay,caps[1]-pay], occupancy: caps[1]-295240, symbolicExact:n};
if(typeof text==="function")text(result);else console.log(result);