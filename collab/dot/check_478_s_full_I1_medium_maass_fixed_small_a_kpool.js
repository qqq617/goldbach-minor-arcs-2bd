// Node / ECMAScript. Exact exponent corners and reciprocal k collision arithmetic.
const as=(x,s)=>{if(!x)throw Error(s)};
const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
const md=(a,b)=>((a%b)+b)%b;
const theta=109375, eta=50, a_loss=500, den=24;
const rows=[
 ["s-full plain I=1",4,0,0,3,3,219200,205000,(v,s,g)=>v-2*g-eta],
 ["s-full extra/principal s-root I=1",5,0,0,3,3,241800,215000,(v,s,g)=>v-s-eta],
 ["s-full or principal s-root r-options",5,1,0,2,2,353000,326000,(v,s,g)=>v-2*s-eta],
 ["s-root nonprincipal r-options",6,1,1,3,4,233400,218000,(v,s,g)=>v-s-2*g-eta]
];
let outs=[];
for(let [name,q,i,chi,j1,j2,v,vl,beta] of rows){
 let sm=-Infinity,lg=-Infinity,bMin=Infinity,zMax=-Infinity,leftException=-Infinity;
 for(let s of [147645,147655])for(let g of [27200,28250]){
   let maxBase=(5*s-1000000-g+v-i*s+chi*s)/2;
   let b=beta(v,s,g);
   as(b>=0&&beta(vl,s,g)>=0,"large-b affine lower gate");
   let e1=maxBase-g/2+a_loss+theta/j1+Math.max(0,j1*v+chi*s/2-q*s)/(2*j1);
   let e2=maxBase+theta/j2-b/(2*j2)+Math.max(0,j2*v-(j2-1)*b+chi*s/2-q*s)/(2*j2);
   sm=Math.max(sm,Math.round(den*e1));lg=Math.max(lg,Math.round(den*e2));
   bMin=Math.min(bMin,b);
   zMax=Math.max(zMax,v-(2+i)*s-g);
   leftException=Math.max(leftException,(6+i-q)*s/2+(g-s-vl)/2);
 }
 as(sm<0&&lg<0&&zMax<0&&leftException<0,"strict actual corner and exception left radius");
 outs.push({name,small_b_over_24e6:sm,large_b_over_24e6:lg,
              minimum_large_b_exp_over_1e6:bMin,doubled_Z0_exp_over_1e6:zMax});
}
let collisions=0;
for(let c of [1,3,7])for(let b of [1,2,8,12,36,63,245])for(let k=-13;k<=13;k++)for(let l=-13;l<=13;l++)if(k&&l){
 let equal=md(b*(l-k),Math.abs(c*k*l))===0;
 if(equal){as(Math.abs(c*k)/gd(b,Math.abs(c*k))===Math.abs(c*l)/gd(b,Math.abs(c*l)),"reciprocal collision reduced denominator");collisions++;}
}

const inv=(x,m)=>{if(m===1)return 0;for(let a=0;a<m;a++)if(md(x*a,m)===1)return a;throw Error("unit");};
let reciprocity=0;
for(let P of [11,35,77]) for(let c of [1,3,19])for(let k=-13;k<=13;k++)if(k&&gd(c*k,P)===1)
for(let nu of [-47,-8,-1,1,7,49]){
 const ck=c*k,U=P*Math.abs(ck);
 const lhs=-nu*ck*inv(ck,P);
 const rhs=nu*P*inv(P,Math.abs(ck))-nu;
 as(md(lhs-rhs,U)===0,"full positive/negative k reciprocity including the real negative offset");
 reciprocity++;
}
console.log({rows:outs,exact_reduced_denominator_collision_checks:collisions,
 signed_real_offset_identities:reciprocity});
