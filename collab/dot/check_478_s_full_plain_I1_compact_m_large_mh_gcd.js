// Node / ECMAScript. Literal m,h congruence and large-gcd endpoint.
const a=(x,s)=>{if(!x)throw Error(s)};
const gd=(a,b)=>b?gd(b,a%b):Math.abs(a);
const md=(a,b)=>((a%b)+b)%b;
let tests=0,seen=0, both=0;
for(let Q of [35,77,143]) for(let T of [221,323]) for(let ad of [1,2,4,9]) for(let d0 of [1,2,11]) {
 if(gd(T*ad*d0,Q)>1)continue;
 for(let H of [3,5,11])for(let M of [17,88,404])for(let G0 of [2,3,4,6]){
  let direct=0, over=0;
  for(let h=-H;h<=H;h++)if(h&&gd(h,Q)===1)for(let m=-2*M;m<=2*M;m++)if(Math.abs(m)>=M&&md(d0*m+ad*T*h,Q)===0) {
   a(gd(m,Q)===1,"literal joint congruence unit");
   if(gd(h,m)>=G0){direct++;if(h*m<0)both++;}
  }
  for(let g=G0;g<=H;g++)if(gd(g,Q)===1)for(let h=-H;h<=H;h++)
  if(h&&md(h,g)===0&&gd(h,Q)===1){
    let raw=[];
    for(let m=-2*M;m<=2*M;m++)if(Math.abs(m)>=M&&md(m,g)===0&&md(d0*m+ad*T*h,Q)===0)raw.push(m);
    if(raw.length)for(let m of raw)a(md(m-raw[0],g*Q)===0,"one genuine gQ progression");
    a(raw.length<=2*(1+Math.floor(M/(g*Q))),"both signed endpoints");
    over+=raw.length;
  }
  a(direct<=over,"actual gcd union covered");tests++;seen+=direct;
 }
}
let main=-Infinity,endpt=-Infinity;
for(let s of [147645,147655])for(let g of [27200,28250]){
 main=Math.max(main,7*s-1000000-g-7000+200);
 endpt=Math.max(endpt,6*s-1000000-g);
}
a(main===-415&&endpt===-141270&&seen>0&&both>0,"exact powers or no finite witness");
console.log({complete_selector_tests:tests,actual_literal_witnesses:seen,opposite_signed_hm_witnesses:both,
                main_over_2e6:main,endpoint_over_2e6:endpt});
