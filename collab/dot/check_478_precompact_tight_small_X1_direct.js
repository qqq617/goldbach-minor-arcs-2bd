// Exact exponent arithmetic in units 1/2,000,000.
const assert=(x,m)=>{if(!x)throw Error(m)};
const E1=({b,u,w,z})=>-4*b+2*u+w+z+930;
const E2=({b,u,w,z})=>-4*b+2*u+w+2*z+610;
let max1=-Infinity,max2=-Infinity,cs1=0,cs2=0;
for(const b of [520,3500])for(const u of [-500,225])for(const w of [-250,250])for(const z of [-250,250]){
  max1=Math.max(max1,E1({b,u,w,z}));cs1++;
}
for(const b of [0,3500])for(const u of [-500,-400])for(const w of [-250,250])for(const z of [-250,-125]){
  max2=Math.max(max2,E2({b,u,w,z}));cs2++;
}
assert(max1===-200&&max2===-190,"two strict scopes");
assert(-2*520+225+50===-765,"first genuine input Bessel radius");
assert(-400+50===-350,"second genuine input Bessel radius");
const res={cs1,cs2,max1,max2,denominator:2000000};
if(typeof text==="function")text(res);else console.log(JSON.stringify(res));
