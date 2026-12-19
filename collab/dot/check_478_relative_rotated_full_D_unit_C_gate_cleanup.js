"use strict";
const ok=(x,m)=>{if(!x)throw Error(m)},mod=(x,n)=>(x%n+n)%n;
function g(a,b){a=Math.abs(a);b=Math.abs(b);while(b)[a,b]=[b,a%b];return a;}
const cases={sharedP:0,sharedR:0,sharedT1:0,sharedT2:0,nonunit:0,zeroXi:0,zeroJ:0};
for(const [r,p,t1,t2] of [[3,5,7,11],[5,7,11,3],[7,3,5,11]])for(const A of [26,52,169,221])for(const k of [-2,1,2])for(const e of [-1,1]){
if(g(A*k,r*p*t1*t2)!==1)continue;
for(const C of [2,4,13,17,26,39,65,91,2*11,r,p,p*p,t1,t2,t1*t2,2*A]){
 const d=g(A,C);
 for(let n=-70;n<=70;n++)if(g(n,C)===1){
  const n1=n+e*k*C;
  for(let x=-52;x<=52;x++)if(mod(n*x-A,C)===0){
   const D=(n*x-A)/C,D1=D+e*k*x;
   ok(g(x,C)===d&&x%d===0&&g(x/d,C/d)===1,"actual ξ gcd");
   if(d>1)cases.nonunit++;if(x===0){ok(d===C,"zero xi");cases.zeroXi++;}
   if(x&&C%x===0){ok(Math.abs(x/d)===1&&Math.abs(C/x)===C/d,"integer J zero");cases.zeroJ++;}
   if(C%t1===0){ok(g(n1,t1)===1,"t1 column unit");cases.sharedT1++;}
   if(C%t2===0){ok(g(n,t2)===1,"t2 column unit");cases.sharedT2++;}
   if(C%p===0){ok(g(n*x,p)===1,"shared p");const active=Array.from({length:p},(_,u)=>u).filter(u=>mod(u*D+n,p)===0);ok(active.length===+(g(D,p)===1),"one true u class at shared p");cases.sharedP+=active.length;}
   if(C%r===0){ok(g(n1*x,r)===1,"shared r");const active=Array.from({length:r},(_,u)=>u).filter(u=>mod(u*D1+n1,r)===0);ok(active.length===+(g(D1,r)===1),"one true u class at shared r");cases.sharedR+=active.length;}
  }
 }
}
}
ok(Object.values(cases).every(Boolean),"full edge coverage");
const book=3625+13000+1000+10000+10000;
ok(book-100000===-62375&&book-1476450===-1438825,"two margins");
console.log(JSON.stringify({...cases,scale:10000000,sharedExponent:book-1476450,largeDExponent:book-100000}));