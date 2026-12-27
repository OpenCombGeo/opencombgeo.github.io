
"use strict";
// Exact certificate for the eleven-piece diameter of the radius-1/2 disk.
// All tests use BigInt. The trigonometric tests are for lower-bound inequalities;
// the upper-bound construction itself uses only arithmetic and square roots.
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
// Alternating sums through term 12; enclose the remainder in term 13.
function trig(x,odd){
 check(x[0]>=0n&&x[1]<=d("2.06")[1],"Taylor range");
 let a=odd?x:iq(1),y=iq(0),j=odd?1:0;
 for(let k=0;k<=12;k++,j+=2){y=k%2?sub(y,a):add(y,a);a=sc(m(a,sq(x)),1,(j+1)*(j+2));}
 return I(y[0]-a[1],y[1]);
}
const sn=x=>trig(x,true),co=x=>trig(x,false);
const p=(a,x)=>a.reduceRight((s,k)=>add(m(s,x),iq(k)),iq(0));

const f=x=>p([1,-32,96,-64],x);
const t=I(d(".0347985367220740")[0],d(".0347985367220744")[1]);
check(gt(f(I(t[0])),iq(0))&&lt(f(I(t[1])),iq(0)),"root isolated");
check(lt(add(iq(-32),sc(I(t[1]),192)),iq(0)),"f strictly decreasing on the bracket");
const z=root(t),cc=root(sub(iq(1),t)),D2=sc(m(t,sub(iq(1),t)),4),cap=root(D2);
const A=I(d(".75057")[0],d(".75058")[1]),alpha=sc(pi,1,5),H=sub(A,alpha),bmin=sub(pi,sc(A,4));
check(lt(sn(sc(I(A[0]),1,2)),cap)&&gt(sn(sc(I(A[1]),1,2)),cap),"angular enclosure");
check(gt(sc(A,9),sc(pi,2))&&lt(sc(A,8),sc(pi,2)),"boundary count");
const half=iq(1,2),zero=iq(0);
const R=b=>sc(sub(co(b),root(sub(sc(D2,4),sq(sn(b))))),1,2);
const T=sub(sc(A,9),sc(pi,2)),b9=sub(A,sc(T,1,4)),arg9=sc(sub(sc(A,4),T),1,2);
check(gt(b9,d(".63"))&&lt(div(co(arg9),sn(arg9)),d(".35"))&&gt(sn(d(".63")),d(".58")),"9-arc monotonicity");
check(lt(sc(A,4),pi)&&lt(sc(D2,4),iq(1)),"9-arc sine range and slope bound");
check(gt(p([3,-20,16],t),zero),"9-arc smaller root");
check(gt(bmin,zero)&&gt(H,zero),"10-arc interval");
const Ra=R(alpha),slope=div(sn(alpha),root(sub(sc(D2,4),sq(sn(alpha)))));
const e=sub(bmin,alpha);
const rem=div(sub(sub(div(R(bmin),Ra),iq(1)),m(slope,e)),sq(e));
check(gt(rem,d("1.5")),"relative radius quadratic lower bound");
const logGrowth=sub(sc(sq(co(A)),3),sub(sc(D2,4),sq(sn(A))));
check(gt(logGrowth,zero),"log radius second derivative increasing");
const smax=sc(H,5,2),cosb=co(smax),tanb=div(sn(smax),cosb);
const M=div(add(iq(1),sc(sq(tanb),2)),cosb);
check(lt(M,d("1.27")),"secant second derivative");
check(lt(div(cap,sc(Ra,2)),iq(1)),"diameter to radius ratio");
check(gt(m(sc(Ra,2),co(sc(H,1,2))),cap),"10-arc contradiction baseline");
const cotAlpha=div(co(alpha),sn(alpha));
check(lt(sq(cotAlpha),iq(2)),"Fourier norm comparison");
// Polynomial identities over Q[t]: all coefficients below are scaled as indicated.
// 4*(z^2-z sin(5u)+1/4-d^2) = 1-32t+96t^2-64t^3.
function prod(a,b){const r=new Array(a.length+b.length-1).fill(0);for(let i=0;i<a.length;i++)for(let j=0;j<b.length;j++)r[i+j]+=a[i]*b[j];return r;}
function sum(a,b){return Array.from({length:Math.max(a.length,b.length)},(_,i)=>(a[i]??0)+(b[i]??0));}
function equal(a,b){return sum(a,b.map(n=>-n)).every(n=>n===0);}
const F=[1,-32,96,-64],D=[0,4,-4],Q=[1,-16,16]; // Q=2R(A)
check(equal(sum([1,4],sum([0,-20,80,-64],D.map(n=>-4*n))),F),"mixed root equation");
check(equal(sum(prod(Q,Q),sum(prod(Q,[0,12,-16]),[0,-12,16])),F),"mixed/saturated chord square identity");
// Upper geometry by interval arithmetic only.
const plus=(a,b)=>a.map((x,i)=>add(x,b[i])), dif=(a,b)=>a.map((x,i)=>sub(x,b[i]));
const times=([x,y],[u,v])=>[sub(m(x,u),m(y,v)),add(m(x,v),m(y,u))], conj=([x,y])=>[x,minus(y)];
const det=([x,y],[u,v])=>sub(m(x,v),m(y,u)), dot=([x,y],[u,v])=>add(m(x,u),m(y,v));
const multiple=(a,s)=>a.map(x=>m(x,s)), n2=a=>dot(a,a);
function power(x,k){let u=[iq(1),zero];while(k-->0)u=times(u,x);return u;}
const rot=[cc,z], lrot=power(rot,4), srot=multiple(conj(power(rot,14)),iq(-1));
check(gt(sub(pi,sc(A,7,2)),zero)&&lt(sub(pi,sc(A,7,2)),A),"short arc in (0,A)");
const B=[[half,zero]];
for(let i=0;i<8;i++)B.push(times(B.at(-1),i===4?srot:lrot));
const wI=i=>B[(9+i)%9];
const fix=(a,b)=>{
 const mid=multiple(plus(a,b),half), u=n2(mid),s=root(div(sub(add(D2,u),iq(1,4)),u));
 check(gt(s,zero)&&lt(s,iq(1)),"valid interior intersection");
 return multiple(mid,sub(iq(1),s));
};
const V=[];
for(let i=0;i<9;i++)V.push(fix(wI(i-1),wI(i+1)),fix(wI(i),wI(i+1)));
const at=i=>V[(18+i)%18],O=[zero,zero];
let count=0,max=0n;
function sd(a,b,msg){const u=n2(dif(a,b));check(lt(u,D2),msg);if(u[1]>max)max=u[1];count++;}
const centralEqual=new Set(["8,14","8,16","8,18","10,18","12,18"]);
for(let i=0;i<9;i++){
 const a=wI(i),b=wI(i+1),q=at(2*i),u=at(2*i+1),r=at(2*i+2),prev=at(2*i-1);
 check(gt(det(a,u),zero)&&gt(det(u,b),zero)&&gt(dot(a,u),zero)&&gt(dot(u,b),zero),"P in boundary angular interval");
 check(gt(det(prev,q),zero)&&gt(det(q,u),zero)&&gt(dot(prev,q),zero)&&gt(dot(q,u),zero),"Q inside midpoint sector");
 check(lt(det(dif(q,prev),dif(a,q)),zero)&&lt(det(dif(u,q),dif(a,q)),zero),"outward connector orientation");
 for(const v of [q,u,r]){check(lt(n2(v),iq(1,4))&&gt(n2(v),zero),"interior vertices");check(gt(dot(a,v),zero)&&gt(dot(b,v),zero),"acute arc-to-vertex directions");}
 sd(q,u,"outer inner-vertex pair");sd(q,r,"outer inner-vertex pair");sd(u,r,"outer inner-vertex pair");
 sd(a,q,"near endpoint");sd(b,r,"near endpoint");
}
for(const [f,g] of [[1,7],[7,19]])
 for(let i=f;i<=g;i++){sd(at(i),O,"center distance");
  for(let j=i+1;j<=g;j++)if(!centralEqual.has(i+","+j))sd(at(i),at(j),"strict central pair "+[i,j]);}

 // The same ten-arc argument gives the exact ten-selected-arc optimum.
const da=I(d(".36738979821")[0],d(".36738979823")[1]);
const Aa=I(d(".75240198")[0],d(".75240200")[1]),Ha=sub(Aa,alpha);
function RA(theta,D){return sc(sub(co(theta),root(sub(sc(sq(D),4),sq(sn(theta))))),1,2);}
check(lt(sn(sc(I(Aa[0]),1,2)),da)&&gt(sn(sc(I(Aa[1]),1,2)),da),"ten-arc companion angle bracket");
function exactG(D){ // cos((A-alpha)/2)=cos(asin(D)-alpha/2)
 const angleCos=add(m(root(sub(iq(1),sq(D))),co(sc(alpha,1,2))),m(D,sn(sc(alpha,1,2))));
 return sub(m(sc(RA(alpha,D),2),angleCos),D);
}
check(gt(exactG(I(da[0])),zero)&&lt(exactG(I(da[1])),zero),"ten-arc root sign bracket");
const aa0=sub(pi,sc(Aa,4)),ea=sub(aa0,alpha),radA=RA(alpha,da),la=div(sn(alpha),root(sub(sc(sq(da),4),sq(sn(alpha)))));
const rb=div(sub(sub(div(RA(aa0,da),radA),iq(1)),m(la,ea)),sq(ea));
check(gt(rb,d("1.5")),"ten-arc companion quadratic coefficient");
check(gt(sub(sc(sq(co(Aa)),3),sub(sc(sq(da),4),sq(sn(Aa)))),zero),"ten-arc companion radius monotonicity");
const sx=sc(Ha,5,2),cx=co(sx),tx=div(sn(sx),cx);
check(lt(div(add(iq(1),sc(sq(tx),2)),cx),d("1.27")),"ten-arc companion secant curvature");
function decimal(n){return Number(n)/Number(S);}
console.log(JSON.stringify({strictDistanceChecks:count,maxStrictSquaredUpper:decimal(max),exactCentralPairs:centralEqual.size,t:[decimal(t[0]),decimal(t[1])],d:[decimal(cap[0]),decimal(cap[1])],radiusQuadraticLower:decimal(rem[0]),secantCurvatureUpper:decimal(M[1])}));

