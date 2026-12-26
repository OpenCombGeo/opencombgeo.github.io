"use strict";
const direct = [
  [4,[6,-2,6,-2],[4,2,3,1,2,2,3,1,4,2,1,3]],
  [5,[2,2,-2,4,2],[5,3,1,2,4,3,3,1,2,4,3,4,1,2,5]],
  [6,0,[2,6,1,2,2,6,3,2,1,2,3,6,3,1,3,3,2,3]],
  [7,0,[1,6,2,4,4,2,3,1,5,2,6,4,1,7,2,3,7,2,3,2,4]],
  [8,0,[3,3,7,1,6,5,4,2,5,2,8,1,3,7,2,3,4,3,5,2,4,3,1,8]],
  [9,1,[8,8,5,9,2,1,7,4,6,3,9,4,8,3,1,5,9,7,2,5,7,3,7,3,5,9,7]],
  [10,1,[9,4,7,6,1,9,2,7,4,5,10,2]],
  [11,1,[1,5,3,11,7,9]],
  [12,1,[3,8,10,5,12,3,7,9,1,11,5,8,2,11,6,4,8,1,12,8,3,6,11,6,8,8,1,2,11,6,12,4,8,2,6,12]],
  [13,1,[1,4,6,13,10,8]],
  [14,1,[14,5,10,7,3,13,1,10,5,8,12,2]],
  [15,1,[1,9,4,15,7,12]],
  [16,1,[1,9,6,11,14,8,6,3,11,16,3,7,7,1,15,11,4,8,14,13,8,2,11,6,9,14,1,4,9,4,11,14,7,16,13,5,11,1,7,14,12,4,2,7,11,15,4,1]],
  [18,1,[4,11,8,17,5,1,15,8,11,2,14,18]],
  [20,1,[5,7,16,11,1,16,5,20,12,6,10,2,16,14,5,10,20,5,16,1,9,15,11,19]],
  [22,1,[5,11,16,1,9,2,18,12,7,22,14,21]]
];
const thinnings = [
  {"k":18,"A":[1,2,3,4,6,17,18,19,20,21,22],"C":[0,2,4,8,11,14,16,19,21,24,26],"r":[2,7,12,27,22,18,2,6,12,27,22,17,2,7,11,27,22,17,2,7,12,27,22,17,2,12,7,27,21,17,2,7,12,27,21,17,1,7,12,28,22,17,2,7,11,28,22,17,2,7,12,27,23,17,1,12,7,28,24,17,2,7,12,18,22,21,6,2,12,27,17,20,2,7,11,27,22,17,2,7,12,27,19,22,12,2,7]},
  {"k":20,"A":[0,2,3,11,13,14,15,16,28],"C":[2,6,8,10,14,21,23,25,28],"r":[2,7,12,27,28,18,2,7,12,25,23,17,2,7,12,27,22,18,2,7,12,25,22,15,2,7,15,28,22,17,2,7,12,27,22,16,2,8,12,26,22,17,2,7,12,27,21,10,2,9,8,27,16,20,2,17,22,27,22,9,2,7,9,26,26,17,3,9,14,27,18,17,2,7,12,27,23,5,12,9,3,16,22,27,19,3,12]},
  {"k":22,"A":[5,8,13,16,23,24,27],"C":[3,6,9,13,17,21,26],"r":[2,7,12,27,22,17,2,7,12,27,22,17,3,7,12,27,22,17,2,7,12,27,22,17,2,7,12,27,22,17,1,7,12,27,22,19,2,7,12,27,17,12,2,5,20,27,24,16,2,8,13,26,22,17,2,7,12,20,17,25,2,7,12,27,24,22,2,7,12,16,26,17,2,13,12,18,26,18,2,7,9,27,22,21,2,7,12]}
];

const mod=(i,n)=>(i%n+n)%n;
const phi=[null];
function divide(f,g){
 const p=f.slice(), q=Array(Math.max(0,p.length-g.length+1)).fill(0n);
 for(let i=p.length-g.length;i>=0;i--){
  const x=q[i]=p[i+g.length-1];
  for(let j=0;j<g.length;j++)p[i+j]-=x*g[j];
 }
 return [q,p];
}
function cyl(n){
 for(let m=phi.length;m<=n;m++){
  let p=Array(m+1).fill(0n);p[0]=-1n;p[m]=1n;
  for(let d=1;d<m;d++)if(m%d===0){
   const [q,r]=divide(p,phi[d]);if(r.some(Boolean))throw Error('division');p=q;
  }
  phi[m]=p;
 }
 return phi[n];
}
function verify(k,e,r){
 const n=6*k,h=3*k,L=12*k, J=[...Array(k).keys()];const E=j=>Array.isArray(e)?e[j]:e;
 if(new Set(J.map(j=>mod(12*j+E(j),L))).size!==k)throw Error('repeated center direction');
 const D=(i,j)=>{const a=mod(2*i-12*j-E(j),L);return Math.min(a,L-a)};
 const G=Array.from({length:n},(_,i)=>[...new Set(J.map(j=>D(i,j)))].sort((a,b)=>b-a));
 const C=G.map((g,i)=>g[(i<h?r[i%r.length]:g.length+1-r[(i-h)%r.length])-1]);
 const F=C.map((b,i)=>J.filter(j=>D(i,j)>=b));
 const nonzero=(terms)=>{
  const p=Array(L).fill(0n);
  for(const [a,s] of terms){p[mod(a,L)]+=BigInt(s);p[mod(-a,L)]+=BigInt(s);}
  return divide(p,cyl(L))[1].some(Boolean);
 };
 for(let i=0;i<n;i++)if(C[i]===undefined||C[(i+h)%n]!==h*2-C[i])throw Error('antipodal rank');
 for(let i=0;i<k;i++){
  const t=m=>C[(i+m*k)%n];
  if(!nonzero([[t(0),1],[t(1),-1],[t(2),1]]))throw Error('zero b '+[k,i]);
  for(let m=0;m<3;m++)for(let j of J)if(D(i+m*k,j)===t(m)){
   const a=12*j+E(j)-2*(i+m*k);
   if(!nonzero([[t(m+1),1],[t(m+2),1],[a-2*k,-1],[a+2*k,1]]))throw Error('zero tangent '+[k,i,m,j]);
  }
 }
 for(let s=0;s<n;s++){
  const owner=J.map(()=>-1);
  function aug(i,seen){
   for(const j of F[i])if(!seen.has(j)){
    seen.add(j);if(owner[j]<0||aug(owner[j],seen)){owner[j]=i;return true;}
   }
   return false;
  }
  for(const t of J)if(!aug((s+t)%n,new Set()))throw Error('Hall '+[k,s]);
 }
 return k;
}

function verifyThinning({k,A,C,r}) {
 const K=29,N=6*K,H=3*K,L=12*K, J=[...Array(K).keys()];
 for (const del of [A,C]) {
  if(del.length!==K-k || new Set(del).size!==K-k ||
     del.some(i=>!Number.isInteger(i)||i<0||i>=K))throw Error('deletion list');
 }
 if(r.length!==H||r.some(i=>!Number.isInteger(i)||i<1||i>=K))
  throw Error('midpoint rank range');
 const Aset=new Set(A),Cset=new Set(C);
 function D(i,j){const x=mod(2*i-12*j-1,L);return Math.min(x,L-x);}
 const F=Array.from({length:N},(_,i)=>{
  if(new Set(J.map(j=>D(i,j))).size!==K)throw Error('midpoint projection tie');
  const rank=i<H?r[i]:K-r[i-H];
  return J.slice().sort((a,b)=>D(i,b)-D(i,a)).slice(0,rank)
   .filter(j=>!Cset.has(j));
 });
 for(let s=0;s<N;s++){
  const owner=J.map(()=>-1);
  function aug(i,seen){
   for(const j of F[i])if(!seen.has(j)){
    seen.add(j);
    if(owner[j]<0||aug(owner[j],seen)){owner[j]=i;return true;}
   }
   return false;
  }
  let n=0;
  for(let t=0;t<K;t++){
   const i=(s+t)%N;
   if(Aset.has(i%K))continue;
   if(!aug(i,new Set()))throw Error('thinning Hall '+[k,s]);
   n++;
  }
  if(n!==k)throw Error('survivor count');
 }
 return k;
}
console.log('Direct:', direct.map(args=>verify(...args)).join(', '));
console.log('Thinned:', thinnings.map(verifyThinning).join(', '));
