function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
function mod(a,b){return (a%b+b)%b}
function inv(a,b){for(let u=0;u<b;u++)if(mod(a*u,b)===1%b)return u;throw Error('inverse')}
function lcm(a,b){return a*b/gcd(a,b)}
let lift=0,cls=0,det=0;
for(let w=2;w<=25;w++)for(let z=1;z<=37;z++){
 let P=1,d=z;while(gcd(d,w)>1){let t=gcd(d,w);P*=t;d/=t;}
 const M=w*P;
 for(let h=-5;h<=5;h++)if(h)for(let t=-4;t<=4;t++)if(t){
  if(lcm(z,M/gcd(h,M))*Math.abs(h)<z*w)throw Error('AP collision step');
  for(const r of [29,31,37,41])for(const s of [29,31,37,41])
    if(r!==s&&(h*s+t*r)%z===0 && gcd(r*s,w)===1){
   const ell=(h*s+t*r)/z;
   for(const x of [1,2,3])if(gcd(x,w)===1){
    const base=mod(ell*x*inv(r*s,w),w);
    for(let j=0;j<P;j++){
      const X=x+j*w;
      const lhs=mod(X*inv(d,M)*(h*inv(r,M)+t*inv(s,M)),M);
      if(lhs!==base*P)throw Error('lifted phase');
      lift++;
    }
    cls++;
   }
  }
 }
}
for(const r of [7,11,13])for(const s of [7,11,13])if(r!==s)
for(let A=1;A<=31;A++)if(gcd(A,r*s)===1)
for(let u=-8;u<=8;u++)for(let v=-8;v<=8;v++)
  if(6*u*v*r*s===A)throw Error('determinant');
  else det++;
let top=-1e10,offs=[-1e10,-1e10],cs=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const f=z+s-q;cs++;
 top=Math.max(top,14000-f);
 offs[0]=Math.max(offs[0],2*f+32400-s);  // 2(f-s/2+3*.0054)
 offs[1]=Math.max(offs[1],f-z+21600);    // f-z+4*.0054
}
if(top!==-13340||offs[0]!==-212115||offs[1]!==-240615)throw Error([top,offs]);
console.log(lift,cls,det,cs,top,offs);