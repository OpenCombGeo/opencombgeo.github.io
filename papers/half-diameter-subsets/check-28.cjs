"use strict";
const coords=[[503040559,4153481],[481442634,126776321],[435089442,252484098],[351155377,349870286],[252076741,436609722],[127246697,479687166],[2398013,503040559],[-132042724,478402074],[-247923259,437722644],[-355951404,351155377],[-430293416,252484098],[-486238660,125491230],[-496959441,4153481],[-484483193,-132042724],[-430935961,-247515902],[-355951404,-357236496],[-247923259,-429415682],[-131572348,-486238660],[2398013,-496959441],[126776321,-487523752],[252076741,-428302760],[351155377,-355951404],[435731988,-247515902],[479687166,-133327816],[3040559,3040559],[1112922,4153481],[-3040559,-3040559],[-1112922,-4153481]];
const P=coords.map(q=>q.map(BigInt)), k=4,n=24;
if(P.length!==28||new Set(coords.map(x=>x.join(','))).size!==28)throw Error('distinctness');
const d=(i,j)=>(P[i][0]-P[j][0])**2n+(P[i][1]-P[j][1])**2n;
let D=0n,equatorChecks=0,matchingChecks=0,slack=null;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++)if(d(i,j)>D)D=d(i,j);
function check(i,j){
 const s=4n*d(i,j)-D;
 if(s<=0n)throw Error('not forbidden '+i+','+j);
 if(slack===null||s<slack)slack=s;
}
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)
 if(Math.min(j-i,n-j+i)>=k){check(i,j);equatorChecks++;}
const seedMatch=[];
for(let s=0;s<n;s++){
 const m=Array(k).fill(-1);
 function aug(i,seen){
  for(let j=0;j<k;j++)if(4n*d(i,n+j)>D&&!seen.has(j)){
   seen.add(j);if(m[j]<0||aug(m[j],seen)){m[j]=i;return true;}
  }
  return false;
 }
 for(let i=0;i<k;i++)if(!aug((s+i)%n,new Set()))throw Error('unmatched '+s);
 for(let j=0;j<k;j++){check(m[j],n+j);matchingChecks++;}
 if(s===0)seedMatch.push(...m);
}
if(D!==1000000001320345954n||slack!==1647365562834n||equatorChecks!==204||matchingChecks!==96)throw Error('coverage');
console.log({D:String(D),slack:String(slack),equatorChecks,matchingChecks,seedMatch});
