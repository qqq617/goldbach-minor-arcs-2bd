// Exact integer exponent factors for the original width low-response extension.
let best=Array(6).fill(-1e20),n=0;
for(const z of [289950,290050])for(const sigma of [299890,300185])for(const q of [562400,562500]){
const f=z+sigma-q,h=z+sigma+q-1000000;
const a=[28000-2*f,2*(sigma+h-2*z),
         2*f-sigma+140000,2*(sigma+f-2*z)+430800,
         2*(f-z)+280000,2*(sigma+h+f-3*z)+581600];
for(let i=0;i<a.length;i++)best[i]=Math.max(best[i],a[i]);n++;
}
if(best.join()!=="-26680,-254160,-104515,-73160,-244430,-197190")throw Error(best);
console.log(n,best);