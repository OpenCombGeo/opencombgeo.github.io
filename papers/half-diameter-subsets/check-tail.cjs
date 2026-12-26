"use strict";
function verified(k,cut,strict) {
 const L=12*k,J=Array.from({length:k},(_,j)=>j), R=cut.concat(cut.map(x=>k-x));
 const D=(i,j)=>{const a=((2*i-12*j-1)%L+L)%L;return Math.min(a,L-a);};
 if(!R.every(x=>Number.isSafeInteger(x)&&1<=x&&x<k))throw Error('rank range');
 const F=Array.from({length:k+5},(_,i)=>{
  const raw=J.map(j=>D(i,j));
  if(new Set(raw).size!==k)throw Error('tie');
  return J.slice().sort((a,b)=>raw[b]-raw[a]).slice(0,R[i%6]);
 });
 for(let s=0;s<6;s++){
  const as=new Int32Array(k).fill(-1), mark=new Int32Array(k).fill(-1);
  function aug(i,tag){
   for(const j of F[s+i])if(mark[j]!==tag){
    mark[j]=tag;if(as[j]<0||aug(as[j],tag)){as[j]=i;return true;}
   }
   return false;
  }
  for(let i=0;i<k;i++)if(!aug(i,i))throw Error('no matching for '+k+','+s);
  if(!strict)continue;
  const g=J.map(()=>[]),rev=J.map(()=>[]);
  for(let i=0;i<k;i++)for(const j of F[s+i]){
   g[i].push(as[j]);rev[as[j]].push(i);
  }
  for(const H of [g,rev]){
   const seen=new Set([0]), Q=[0];
   for(let p=0;p<Q.length;p++)for(const j of H[Q[p]])if(!seen.has(j)){seen.add(j);Q.push(j);}
   if(Q.length!==k)throw Error('no strict Hall for '+k+','+s);
  }
 }
}
const exceptional={21:[1,12,5],33:[2,19,8]};
let early=0,large=0;
for(let k=17;k<=27;k+=2){
 verified(k,exceptional[k]??[1,Math.ceil(k/6)+1,Math.ceil((k+1)/3)+1],false);early++;
}
for(let k=29;k<=391;k+=2){
 verified(k,exceptional[k]??[2,Math.ceil(k/6)+2,Math.ceil((k+1)/3)+2],true);large++;
}
if(early!==6||large!==182)throw Error('coverage');
console.log({early,large});
const K=29,N=174,R=[2,7,12,27,22,17];
const raw=(i,j)=>{const a=((2*i-12*j-1)%348+348)%348;return Math.min(a,348-a);};
const f=Array.from({length:N},(_,i)=>Array.from({length:K},(_,j)=>j).sort((a,b)=>raw(i,b)-raw(i,a)).slice(0,R[i%6]));
function check(k,a,c){
 const A=new Set(a),C=new Set(c);
 if(A.size!==K-k||C.size!==K-k||[...A,...C].some(i=>i<0||i>=K))throw Error('wrong sizes');
 for(let s=0;s<N;s++){
  const as=new Int32Array(K).fill(-1),seen=new Int32Array(K).fill(-1);
  function aug(i,tag){for(const j of f[i%N])if(!C.has(j)&&seen[j]!==tag){
   seen[j]=tag;if(as[j]<0||aug(as[j],tag)){as[j]=i;return true;}
  }return false;}
  let n=0;
  for(let i=s;i<s+K;i++)if(!A.has(i%K)){if(!aug(i,i))throw Error('no matching '+s);n++;}
  if(n!==k)throw Error('wrong count');
 }
}
check(26,[6,17,21],[0,9,14]);
check(24,[2,12,15,27,28],[1,3,9,17,23]);
console.log("both subconfigurations certified");
