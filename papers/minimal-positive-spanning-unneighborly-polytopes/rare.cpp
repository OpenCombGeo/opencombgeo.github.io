#include<bits/stdc++.h>
using namespace std;
int a[12],n,s;
int alpha(int b){if(!b)return 0;int i=__builtin_ctz(b);b^=1<<i;return max(alpha(b),1+alpha(b&~a[i]));}
int c[4];
bool color(int k=0){if(k==n)return 1;for(int u=0;u<s;u++)if(!(a[k]&c[u])){c[u]^=1<<k;bool w=color(k+1);c[u]^=1<<k;if(w)return 1;}return 0;}
int F(int r){int m=(2*(r+2)+2)/3;return m+(r+2-m)*m*(m-1)/2;}
int main(){ int failures=0;
for(s=2;s<=3;s++)for(n=2;n<=(s==2?8:10);n++){
 int bad[16]={};
 int cap=s==2?n/2:min(n-1,11-n); for(int t=s==2?1:cap;t<=cap;t++){
 vector<pair<int,int>> edges;
 for(int i=0;i<t;i++)for(int j=i+1;j<n;j++)if(s==3||j>=t)edges.emplace_back(i,j);
 int co=0;
 for(int m=0;m<(1<<edges.size());m++){
  memset(a,0,sizeof a);
  for(int b=m;b;b&=b-1){auto [i,j]=edges[__builtin_ctz(b)];a[i]|=1<<j;a[j]|=1<<i;}
  if(*min_element(a,a+n)==0||!color())continue;
  co++;
  int w=s==2?0:n-alpha((1<<n)-1);int cost=0,ma=0;
  for(int b=m;b;b&=b-1){auto [i,j]=edges[__builtin_ctz(b)];int x=n-2-alpha(((1<<n)-1) & ~(a[i]|a[j]));cost+=x;ma=max(ma,x);}
  for(int r=max(ma+1,4);r<=15;r++){
   int T=max(6*r,F(r));int extra=1+s*r+(4-s)*(r-3)-T;
   if(n+w>=extra+F(r-1))continue;
   int x=extra-w+__builtin_popcount(m)*(r-1)-cost;
   bad[r]=max(bad[r],x);
  }
 }
 cerr<<s<<" "<<t<<" "<<n<<" "<<co<<" ";for(int r=4;r<=15;r++)if(bad[r])failures++,cerr<<r<<":"<<bad[r]<<" ";cerr<<endl;
}}return failures?1:0;}
