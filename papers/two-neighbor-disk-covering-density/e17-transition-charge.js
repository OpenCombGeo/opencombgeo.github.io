
"use strict";
// Directed-rational numerical comparisons for the E17 transition charge.
function check(ok,msg){if(!ok)throw Error(msg);}
const S=10n**30n, I=(l,h=l)=>[l,h];
function floor(a,b){if(b<0n){a=-a;b=-b;}return a>=0n?a/b:-((-a+b-1n)/b);}
const ceil=(a,b)=>-floor(-a,b);
const iq=(a,b=1n)=>I(floor(BigInt(a)*S,BigInt(b)),ceil(BigInt(a)*S,BigInt(b)));
const d=(str)=>{const neg=str.startsWith("-");if(neg)str=str.slice(1);const [a,b=""]=str.split(".");return iq(BigInt((neg?"-":"")+a+b),10n**BigInt(b.length));};
const add=(a,b)=>I(a[0]+b[0],a[1]+b[1]), minus=(a)=>I(-a[1],-a[0]), sub=(a,b)=>add(a,minus(b));
const low=a=>a.reduce((x,y)=>x<y?x:y), high=a=>a.reduce((x,y)=>x>y?x:y);
const m=(a,b)=>{const c=a.flatMap(x=>b.map(y=>x*y));return I(floor(low(c),S),ceil(high(c),S));};
const div=(a,b)=>{check(b[0]>0n || b[1]<0n,"division interval");const lo=a.flatMap(x=>b.map(y=>floor(x*S,y))),hi=a.flatMap(x=>b.map(y=>ceil(x*S,y)));return I(low(lo),high(hi));};
const sq=a=>m(a,a), sc=(a,k,l=1)=>m(a,iq(k,l));
function isqrt(x){check(x>=0n,"negative square root");let lo=0n,hi=1n;while(hi*hi<=x)hi*=2n;while(hi-lo>1n){const p=(hi+lo)/2n;if(p*p<=x)lo=p;else hi=p;}return lo;}
const root=a=>I(isqrt(a[0]*S),isqrt(a[1]*S)+1n);
const gt=(a,b)=>a[0]>b[1], lt=(a,b)=>a[1]<b[0];
// Optional independent check of the one numerical constant used here.
// Machin's formula and alternating arctan sums bound pi far more tightly
// than the interval needed by the proof.

function atanInv(n){
 let y=iq(0),j=1,power=BigInt(n);
 for(let k=0;k<32;k++,j+=2,power*=BigInt(n*n)){
   let a=iq(1n,BigInt(j)*power);y=k%2?sub(y,a):add(y,a);
 }
 const a=iq(1n,BigInt(j)*power);
 return I(y[0],y[1]+a[1]);
}
const pi=sub(sc(atanInv(5),16),sc(atanInv(239),4));

const r3=root(iq(3)),r5=root(iq(5)),A=sc(r3,3,4),B=sc(add(iq(2),r3),1,4),D=sc(sub(r3,iq(1)),1,2),P=sub(r3,iq(3,2));
const e=div(iq(1),sc(r3,4)),l=iq(11,6),ep=iq(2,125),q=root(sub(iq(1),sc(sq(l),1,4)));
const B0=sub(A,sc(m(l,add(iq(1),q)),1,2));
const B1=sub(A,sc(m(m(sq(l),l),q),1,2));
const C0=sub(B,sc(l,1,2));
const C1=sub(B,sc(root(sub(sq(l),iq(1,4))),1,2));
check(gt(B0,ep)&&gt(B1,sc(ep,2)),"zero-mark losses");
check(gt(C0,ep)&&gt(C1,sc(ep,2)),"one-mark losses");
check(gt(div(sub(sq(l),iq(1,2)),sc(l,2)),sc(D,2)),"two-low one-mark monotonicity");
check(gt(sc(m(e,sub(iq(1),iq(81,100))),2),sc(ep,3)),"weak-trimer loss");
check(gt(iq(31,100),sc(sub(r5,iq(1)),1,4)),"central trimer angle below 72 degrees");
check(gt(add(iq(81,100),sq(l)),iq(4)),"acute base angles");
check(lt(div(iq(1),sc(l,2)),sc(sub(r5,iq(1)),1,4)),"apex angle below 36 degrees");
check(gt(sub(P,sc(ep,81,20)),iq(0)),"trimer-count slope");
check(gt(sub(sc(A,1),sc(D,2)),add(D,div(iq(1),sc(D,16)))),"two-mark tree exceptional face");
const area=sub(add(sc(B,2),sc(P,1,3)),sc(ep,3,4)),density=div(pi,area);
console.log(JSON.stringify({areaCap:Number(area[1])/Number(S),densityLower:Number(density[0])/Number(S)}));
