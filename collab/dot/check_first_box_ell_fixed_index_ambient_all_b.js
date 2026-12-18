// Ambient bℒ cusp, first-input nonunit and exact all-b power checks.
function gcd(a,b){while(b){[a,b]=[b,a%b]}return Math.abs(a)}
function mod(a,b){return(a%b+b)%b}
function inv(x,p){for(let a=0;a<p;a++)if(mod(a*x,p)===1%p)return a;throw Error("inverse")}
const tr=(x,p)=>[Math.cos(2*Math.PI*mod(x,p)/p),Math.sin(2*Math.PI*mod(x,p)/p)];
const plus=(x,y)=>[x[0]+y[0],x[1]+y[1]], sc=(a,x)=>[a*x[0],a*x[1]];
const eq=(x,y)=>Math.hypot(x[0]-y[0],x[1]-y[1])<1e-7;
function mu(n){let out=1;for(let p=2;p*p<=n;p++)if(n%p===0){n/=p;out=-out;if(n%p===0)return 0}return n>1?-out:out}
function kl(a,b,v){let out=[0,0];for(let x=0;x<v;x++)if(gcd(x,v)===1)out=plus(out,tr(a*x+b*inv(x,v),v));return out}
let reduce=0,lifts=0,synth=0;
for(const b of [1,2,4,6])for(const r of [7,11])for(const L of [5*13*17,13*17*19])
for(let v=1;v<=35;v++)if(gcd(v,b*L)===1)for(let A=1;A<=20;A++)if(gcd(A,b*r*L)===1)
for(const n of [-5,-3,-1,1,2,4,5])if(gcd(n,r)===1)for(const k of [-3,1,4]){
 const G0=gcd(A*r,v),w=v/G0;
 let a=[0,0];
 for(let e=1;e<=G0;e++)if(G0%e===0&&gcd(e,w)===1&&n%(G0/e)===0&&mu(e)){
   if(gcd(r,w)!==1||gcd(A/gcd(A,v),w)!==1)throw Error('unit');
   a=plus(a,sc(mu(e)*G0/e,kl(n/(G0/e)*inv(e,w),A*r/G0*k*inv(b*L,w),w)));
 }
 if(!eq(a,kl(n,A*r*k*inv(b*L,v),v)))throw Error('first argument reduction');
 reduce++;
}
for(const b of [1,2,4,6])for(const r of [7,11])for(const L of [5*13*17,13*17*19])
for(let w=1;w<=21;w++)if(gcd(w,b*r*L)===1)for(const q of [2,4,6,9,15])if(gcd(q,r*L)===1)
for(const ep of [0,1])for(const A of [1,5,13])if(gcd(A,w)===1)
for(const n of [-5,-1,1,3])for(const B of [-21,-9,-4,1,6,14,21]){
 const c=q*w,m=r*L;
 let out=[0,0];
 for(let x=0;x<c;x++)if(gcd(x,w)===1)
   out=plus(out,tr(q*n*A*r**(2-2*ep)*inv(b*x,w)+x*B*inv(m,c),c));
 const ex=B%q===0?sc(q,kl(n*inv(r**ep,w),A*r**(1-ep)*(B/q)*inv(b*L,w),w)):[0,0];
 if(!eq(out,ex))throw Error('ambient lifting');
 lifts++;
}
for(const b of [1,2,4,6])for(const A of [1,2,4,9])for(const r of [7,11]){
 const ps=[5,13,17,r],L=5*13*17;
 for(let mask=0;mask<16;mask++){
   if(mask.toString(2).replace(/0/g,"").length>2)continue;
   let u=1;for(let i=0;i<4;i++)if(mask&(1<<i))u*=ps[i];
   if((r*A*u)%L===0)throw Error('synthetic determinant');
   synth++;
 }
}
const e=Array(7).fill(-1e20);let corners=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 const f=z+s-q,h=z+s+q-1000000;
 const a=[-2*f, -2*f+2*s+2*h-4*z,3*h-z-s,
   5*h+s-5*z+270000,s-360000,s+h-6*z,4*(q+2*h-3*z-2*s)];
 for(let i=0;i<a.length;i++)e[i]=Math.max(e[i],a[i]);corners++;
}
if(e.join()!=="-54680,-309430,-132030,-116390,-59815,-1286880,-2409800")throw Error(e);
console.log(reduce,lifts,synth,corners,e);