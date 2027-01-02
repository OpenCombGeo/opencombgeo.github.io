#include <bits/stdc++.h>
using namespace std;
int r,t,cap,eY,id[6][6],A[6],B[32],T[32],allowed[64],orig[64],per[720][64],ords[32],idx[64],aut,lim[25][2],f;
long long visits, tested, survivors;
int pc(int x){return __builtin_popcount(x);}
int lb(int x){return __builtin_ctz(x);}
int low(int x){return x&-x;}
bool canonical(int h) {
 
 for(int j=1;j<aut;j++){
   int m=100,minc=0;
   for(int i=0;i<h;i++){
     int x=ords[i],y=per[j][x];
     if(x==y) continue;
     if(x<m)m=x,minc=1;else if(x==m)minc++;
     if(y<m)m=y,minc=-1;else if(y==m)minc--;
   }
   if(minc<0)return false;
 }
 return true;
}
bool score(int h,int end,int &total){
 int z[32],in[15],C[64]={};
 fill(z,z+32,-100);fill(in,in+eY,-100);
 for(int j=0;j<h;j++)for(int b=B[j];b;b-=low(b))C[low(b)]|=1<<j;
 int U=(1<<t)-1;
 for(int k=1;k<=U;k++)if(k!=low(k))C[k]=C[k-low(k)]|C[low(k)];
 for(int s=1;s<=U;s++){
   if(allowed[s]==-2)continue;
   int q=r-t+pc(s)-pc(C[s]);
   if(allowed[s]>=0){int &a=in[allowed[s]];a=max(a,q);continue;}
   if(end&&q>r-t)return false;
   int v=q+1;

   for(int k=C[s];k;k-=low(k)){
     int j=lb(k),p=B[j]&s;
     if(!(p&(p-1)))z[T[j]+pc(B[j]&(p-1))]=max(z[T[j]+pc(B[j]&(p-1))],v);
   }
 }
 total=0;
 for(int i=0;i<eY;i++){if(in[i]<0)return false;total+=min(cap,in[i]);}
 for(int i=0;i<h;i++)for(int k=T[i];k<T[i]+pc(B[i]);k++){if(z[k]<0)return false;total+=min(cap,z[k]);}
 return true;
}
void search(int h,int e,int start){
 visits++;
 if(h&&!canonical(h))return;
 int sum=0;
 if(!score(h,0,sum))return;
 int hi=0;
 for(int n=max(14,t+h);n<=23;n++){
  int rem=n-t-h;
  if(e+rem>lim[n][1]||sum+(lim[n][1]-e)*cap+n+2*(r-3)<=f)continue;
  if(rem==0){
   if(e<lim[n][0]||sum+n+2*(r-3)<=f)continue;
   tested++;
   if(!score(h,1,sum))continue;
   survivors++;
   if(survivors<10){cout<<t<<" "<<n<<" "<<e<<" "<<sum<<" : ";for(int j=0;j<t;j++)cout<<A[j]<<" ";cout<<"; ";for(int j=0;j<h;j++)cout<<B[j]<<" ";cout<<endl;}
  }
  else hi=max(hi,lim[n][1]-e-rem+1);
 }
 for(int k=start;k<(1<<t)-1;k++){
   int b=idx[k];if(pc(b)>hi)continue;
   B[h]=b;T[h]=e-eY;ords[h]=k;search(h+1,e+pc(b),k);
 }
}
int main(int argc,char**argv){
 if(argc!=3)return 1;r=atoi(argv[1]);t=atoi(argv[2]);if(r<6||r>7||t<1||t>6)return 1;f=(r==6?36:51);cap=r-t+1;int D=t*(t-1)/2;
 for(int n=14;n<=23;n++)lim[n][0]=max(r==6?11:14,n-3),lim[n][1]=r==6?17:20;
 int U=(1<<t)-1;
 iota(idx,idx+U,1);stable_sort(idx,idx+U,[](int a,int b){return pc(a)>pc(b);});for(int i=0;i<U;i++)orig[idx[i]]=i;
 for(int H=0;H<(1<<D);H++){
   eY=pc(H);
   if(eY+14-t>20)continue;
   fill(A,A+t,0);int p=0,m=0;
   for(int i=0;i<t;i++)for(int j=0;j<i;j++){
     id[i][j]=id[j][i]=m++;
     if(H>>id[i][j]&1)A[i]|=1<<j,A[j]|=1<<i;
   }
   int P[6];iota(P,P+t,0);aut=0;bool ok=true;
   do {
     int q=0;
     for(int i=0;i<t;i++)for(int j=0;j<i;j++)if(A[i]>>j&1)q|=1<<id[P[i]][P[j]];
     if(q<H){ok=false;break;}
     if(q==H){for(int k=0;k<U;k++){int b=idx[k],u=0;for(int x=b;x;x-=low(x))u|=1<<P[lb(x)];per[aut][k]=orig[u];}aut++;}
   }while(next_permutation(P,P+t));
   if(!ok)continue;
   for(int s=1;s<=U;s++){
     int q=H,j=0;allowed[s]=-1;
     for(;q;q-=low(q),j++){
       int i=lb(q),x=0;while((x+1)*x/2<=i)x++;int y=i-x*(x-1)/2;
       if((s>>x&1)&&(s>>y&1))allowed[s]=allowed[s]==-1?j:-2;
     }
   }
   search(0,eY,0);
 }
 cerr<<r<<" "<<t<<" visits "<<visits<<" tested "<<tested<<" survived "<<survivors<<"\n";
 return survivors?1:0;
}
