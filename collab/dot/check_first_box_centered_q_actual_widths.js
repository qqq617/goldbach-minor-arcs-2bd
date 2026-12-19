"use strict";
let top=0, joins=0;
const L=1000, le=(a,b)=>{if(a>b+1e-15)throw Error("width");};
const vals=[1,2,3,17,40,60,125,400,1000];
for(const x of vals)for(const y of vals)for(const z of vals){
 const ar=[x,y,z], a=Math.max(...ar), c=Math.min(...ar), b=x*y*z/(a*c), rho=x*y*z/L**3;
 const s=c*a,t=b*c;
 le(rho*rho/s,rho/L**2);le(rho*rho/t,rho/L**2);le(rho*rho/(s*t),1/L**4);top++;
 for(let k=0;k<3;k++){const other=ar.filter((_,i)=>i!==k), J=Math.min(...other), rhoj=J*ar[k]/L**3;
   le(rhoj*rhoj/J,rho/L**2);le(rhoj*rhoj/(c*ar[k]),rho/L**2);le(rhoj*rhoj/(J*c*ar[k]),1/L**4);joins++;}
}
const a=Math.max(-576325-100000+2480000/4,-2084150+3*2480000/4);
const b=Math.max(-644675-100000+2755000/4,-2152500+3*2755000/4);
if(a!==-56325||b!==-55925)throw Error("strict endpoint");
({top,joins,exponentNumerators:[a,b],denominator:10000000});