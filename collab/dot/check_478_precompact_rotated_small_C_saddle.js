// Exact rational exponent checks. Unit: 1 / 2,000,000.
const assert=(x,m)=>{if(!x)throw Error(m)};
const deep=225+250+250+2*(365+450-1300);
assert(deep===-245,"deep all B");
const B1=-4*520+2*225+250+250+50;
const B2=2*(-400)+250+2*(-125)+50;
assert(B1===-1080&&B2===-750,"actual joint initial Bessel shapes");
const far1=B1+2*(365-280),far2=B2+2*(365-280);
assert(far1===-910&&far2===-580,"matched far all-C scopes");
const points=[0,125,280];
const near1=B1+Math.max(...points.map(x=>240+4*Math.max(125,x)-3*x));
const near2=B2+Math.max(...points.map(x=>240+2*Math.max(125,x)-x));
assert(near1===-340&&near2===-230,"matched near all-C scopes");
const res={deep,far1,far2,near1,near2,denominator:2000000};
if(typeof text==="function")text(res);else console.log(JSON.stringify(res));
