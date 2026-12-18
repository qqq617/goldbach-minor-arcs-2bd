"use strict";
const assert=(a,b)=>{if(!a)throw Error(b)};
const mod=(a,p)=>((a%p)+p)%p;
const gcd=(a,b)=>{a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a};
function inv(a,p){for(let b=1;b<p;b++)if(mod(a*b,p)===1)return b;throw Error("unit");}
let centers=0,copies=0;
for(const p of [5,7,11,13])for(let c=1;c<2*p;c++)if(c%p)for(let x=-p;x<=p;x++){
 const v=[[-3,1],[-1,-2],[1,4],[2,3],[4,-1]];
 const direct=v.reduce((a,[j,b])=>a+b*(Number(mod(x-c*j,p)===0)-1/p),0);
 let re=0,im=0;
 for(let k=1;k<p;k++)for(const [j,b] of v){
    const ph=2*Math.PI*mod(k*(x*inv(c,p)-j),p)/p;
    re+=b*Math.cos(ph)/p;im+=b*Math.sin(ph)/p;
 }
 assert(Math.hypot(re-direct,im)<1e-11,"all prime-multiple aliases cancel");
 centers++;
}
for(const p of [17,19,23,29])for(let c=5;c<=26;c++)if(c%p)for(let x=-40;x<=40;x++)if(x%c)
for(let i=2;i<=9;i++)for(let j=2;j<=9;j++){
 const k=i*j;
 assert(gcd(k,p)===1,"true copied prime gate");
 assert(mod(k*x*inv(k*c,p)-x*inv(c,p),p)===0,"bare projective real representative copy");
 assert(k*x%(k*c)!==0,"no false zero c-residue");
 copies++;
}
let vol=-Infinity,floor=-Infinity,ghost1=-Infinity,ghost2=-Infinity,CL=-Infinity;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const h=z+q+s-1000000,F=z+s-q;
 vol=Math.max(vol,F+37500-s/4);
 floor=Math.max(floor,F+37500-s/4+(5400+2750+s-z)/2);
 ghost1=Math.max(ghost1,75000-s/4);
 ghost2=Math.max(ghost2,75000+(h-s)/2);
 CL=Math.max(CL,2*s-(2*s+z-5400-2750-h));
}
assert([vol,floor,ghost1,ghost2,CL].join(",")==="-9711.25,-568.75,27.5,1275,-129165","sparse spectator and long aspect corners");
console.log({centers,copies,vol,floor,ghost1,ghost2,CL});