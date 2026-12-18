// Elastic corridor integer corners and sparse conductor capacity.
let t1=-1e9,t2=-1e9,ex1=-1e9,ex2=-1e9,corners=0;
for(const z of [289950,290050])for(const s of [299890,300185])for(const q of [562400,562500]){
 // All in units of 1/(2*10^6).
 t1=Math.max(t1,q-z-2*142000);
 t2=Math.max(t2,2*(q-z+s-500000)-156600);
 ex1=Math.max(ex1,q-z-284000);
 ex2=Math.max(ex2,2*(q-z+s-500000)-284000);
 corners++;
}
if([t1,t2,ex1,ex2].join()!=="-11450,-11130,-11450,-138530")throw Error([t1,t2,ex1,ex2]);
let sq=0;for(let W=1;W<=384;W++)for(let H=1;H*H<=2*W;H++){
 let set=new Set;
 for(let m=H;m<=Math.floor(Math.sqrt(2*W));m++){
   for(let u=Math.ceil(W/(m*m));u<=Math.floor(2*W/(m*m));u++)set.add(u*m*m);
 }
 if(set.size>6*W/H)throw Error('square divisor count');sq++;
}
console.log(corners,sq,[t1,t2,ex1,ex2]);