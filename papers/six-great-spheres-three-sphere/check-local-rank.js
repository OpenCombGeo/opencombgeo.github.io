#!/usr/bin/env node
"use strict";
// Exact arithmetic certificate for the rank table in the manuscript.
// This fixed-size geometry check does not search for an arrangement.
const result=(()=>{
const p=1009, z=x=>((x%p)+p)%p, add=(a,b)=>z(a+b), sub=(a,b)=>z(a-b), mul=(a,b)=>z(a*b);
const pow=(a,n)=>{let b=1;for(;n;n>>=1,a=mul(a,a))if(n&1)b=mul(a,b);return b;};
const div=(a,b)=>{if(!b)throw Error('zero denom');return mul(a,pow(b,p-2));};
const s=Array.from({length:p},(_,j)=>j).find(j=>mul(j,j)===3);
const frac=(a,b)=>div(z(a),z(b)),s2=frac(s,2),b2=frac(1,2);
const t=z(8-4*s),rho=div(1,z(9-4*s));
const COS=[1,s2,b2,0,z(-b2),z(-s2),z(-1),z(-s2),z(-b2),0,b2,s2];
const c=(i)=>COS[(i+36)%12],sn=(i)=>c(3-i);
const Q=Array.from({length:6},(_,i)=>[c(3*i),sn(3*i),c(5*i),sn(5*i)]);
const H=[Array.from({length:6},(_,i)=>c(4*i)),Array.from({length:6},(_,i)=>sn(4*i)),Array.from({length:6},(_,i)=>c(6*i))];
const G=[t,t,1,1];
const ip=(a,b)=>a.reduce((z0,x,i)=>add(z0,mul(mul(x,G[i]),b[i])),0);
const wsum=(V,L)=>V[0].map((_,i)=>V.reduce((a,v,j)=>add(a,mul(L[j],v[i])),0));
const diff=(a,b,k)=>a.map((z,i)=>sub(z,mul(k,b[i])));
const raw=(I,p)=>{const [i,j,k]=I;
 return wsum(I.map(i=>Q[i]),[sn(k-j),z(-sn(k-i)),sn(j-i)].map(x=>mul(x,p)));
};
const der=(I,p,H)=>{const [i,j,k]=I;
 const V=[mul(c(k-j),sub(H[k],H[j])),z(-mul(c(k-i),sub(H[k],H[i]))),mul(c(j-i),sub(H[j],H[i]))];
 return wsum(I.map(i=>Q[i]),V.map(x=>mul(x,p)));
};
const alpha=div(z(2*t*(s+1)-2*(s-1)),z(4*t+mul(z(s-1),z(s-1))));
const TA=[[0,1,4],[2,3,5],[0,3,4],[0,3,5]], TB=[[0,2,5],[0,3,4],[1,2,4],[0,3,5],[1,2,5],[1,3,4]];
const WA=[frac(alpha,2),frac(alpha,2),frac(z(1-alpha),2),frac(z(1-alpha),2)];
const WB=Array(6).fill(frac(1,6));
const XB=[div(1,z(2*s)),0,z(-div(1,z(2*s))),frac(-1,3),frac(1,6),frac(1,6)];
const YB=[frac(1,6),frac(-1,3),frac(1,6),0,z(-div(1,z(2*s))),div(1,z(2*s))];
const Reps=[[TA,WA],[TB,WB],[TB,WB.map((x,i)=>add(x,mul(frac(1,10),XB[i])))],[TB,WB.map((x,i)=>add(x,mul(frac(1,10),YB[i])))]];
const mapped=(I,k,R)=>{const V=I.map((i,j)=>{
 const h=(R?-i:i)+k;const a=(h+12)%6, g=((h+12-a)/6)%2===0?1:-1;return [a,z(j===1?-g:g)];
 });V.sort((v,w)=>v[0]-w[0]);return [V.map(v=>v[0]),V[0][1]];
};
const info=[];
for(let i=0;i<Reps.length;i++){
 const [tr,W]=Reps[i];
 for(let k=0;k<6;k++)for(const r of [0,1]){
  const T=tr.map(I=>mapped(I,k,r)),Z=T.map(([I,b])=>raw(I,b)),m=wsum(Z,W),q=ip(Z[0],Z[0]);
  if(Z.some(x=>ip(x,x)!==q)||div(ip(m,m),q)!==rho)throw Error('wrong witness');
  const P=(i,j)=>sub(mul(m[i],m[j]),mul(rho,Z.reduce((x,v,k)=>add(x,mul(W[k],mul(v[i],v[j]))),0)));
  const gr=[];
  for(let i=0;i<4;i++)for(let j=i;j<4;j++)if(i<3||j<3){
    gr.push(i===j?div(sub(P(i,i),P(3,3)),q):div(mul(2,P(i,j)),q));
  }
  for(const u of H){
   const dZ=T.map(([I,b])=>der(I,b,u));
   gr.push(div(mul(2,Z.reduce((a,v,i)=>add(a,mul(W[i],ip(diff(m,v,rho),dZ[i]))),0)),q));
  }
  if(gr[0]!==gr[4])throw Error('null direction lost');
  info.push({i,k,r,gr:gr.filter((_,j)=>j!==4)});
 }
}
const V=info.map(x=>[...x.gr]),R=info.map(x=>[x.i,x.k,x.r]);let loc=0,steps=[];
for(let j=0;j<V[0].length;j++){
 const i=V.findIndex((a,k)=>k>=loc&&a[j]!==0);
 if(i<0)continue;
 [V[loc],V[i]]=[V[i],V[loc]];[R[loc],R[i]]=[R[i],R[loc]];
 const c=V[loc][j];steps.push([j,c,R[loc]]);
 for(let k=j;k<V[0].length;k++)V[loc][k]=div(V[loc][k],c);
 for(let i=loc+1;i<V.length;i++){
  const c=V[i][j];for(let k=j;k<V[0].length;k++)V[i][k]=sub(V[i][k],mul(c,V[loc][k]));
 }
 loc++;
}
if(loc!==11)throw Error('rank '+loc);
return {p,s,t,rho,rank:loc,steps};
})();
const expected=[63,228,37,984,187,10,273,546,782,454,419];
const rows=[[0,0,0],[0,0,1],[0,1,0],[0,1,1],[0,2,0],[0,2,1],
            [2,0,0],[2,0,1],[2,1,0],[2,1,1],[1,0,0]];
if(JSON.stringify(result.steps.map(x=>x[1]))!==JSON.stringify(expected)
   || JSON.stringify(result.steps.map(x=>x[2]))!==JSON.stringify(rows))
  throw Error("rank table differs");
const det=expected.reduce((a,b)=>a*b%result.p,1);
if(det!==824)throw Error("minor determinant differs");
console.log("48 exact rows; selected 11-by-11 minor is "+det+" modulo "+result.p+".");
