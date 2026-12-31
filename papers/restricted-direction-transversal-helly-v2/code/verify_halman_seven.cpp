#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint32_t;
constexpr int N=8,E=28;
const U ALL=(1u<<E)-1;
U edge[N][N],inc[N],known[N];
array<pair<int,int>,E> edgeends;
vector<U> opts[N];
U comp[N][25][N];
uint64_t nodes=0;
bool path(U m){
 if(!m)return true;
 int cnt=__builtin_popcount(m);
 if(cnt>3)return false;
 int deg[N]={},adj[N]={},v=-1,num=0;
 for(int k=0;k<E;k++)if(m>>k&1u){
  auto [a,b]=edgeends[k];deg[a]++;deg[b]++;adj[a]|=1<<b;adj[b]|=1<<a;v=a;
 }
 for(int a=0;a<N;a++){if(deg[a]>2)return false;num+=(deg[a]>0);}
 if(num!=cnt+1)return false;
 int seen=0,todo=1<<v;
 while(todo){
  int a=__builtin_ctz((unsigned)todo);todo&=todo-1;
  if(seen>>a&1)continue;
  seen|=1<<a;todo|=adj[a]&~seen;
 }
 return __builtin_popcount((unsigned)seen)==num;
}
void setup(){
 int k=0;
 for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
  edgeends[k]={i,j};edge[i][j]=edge[j][i]=1u<<k;
  inc[i]|=1u<<k;inc[j]|=1u<<k;k++;
 }
 assert(k==E);
 for(int i=0;i<N;i++){
  known[i]=ALL^inc[i];
  vector<int> p;
  for(int j=0;j<N;j++)if(j!=i)p.push_back(j);
  do {
   U m=0;
   for(int a=0;a<N-1;a++)for(int b=a+1;b<N-1;b++)
    if(p[a]>p[b])m|=edge[p[a]][p[b]];
   if(path(m))opts[i].push_back(m);
  }while(next_permutation(p.begin(),p.end()));
  assert(opts[i].size()==25);
 }
 for(int i=0;i<N;i++)for(int a=0;a<25;a++)
  for(int j=0;j<N;j++)if(j!=i)for(int b=0;b<25;b++)
   if(path((opts[i][a]^opts[j][b])&known[i]&known[j]))
    comp[i][a][j]|=1u<<b;
}
bool dfs(U used,U seen,U chosen,int cls,int geom,int mx0,int mn0,int fm,int fn,const array<U,N>& possible){
 nodes++;
 if(used==255u)return !geom || fm<0 || (mx0<=fm&&mn0>=fn);
 for(int i=0;i<N;i++)if(!(used>>i&1u)){
  U candidates=inc[i]&~seen;
  for(int s=cls;s<2;s++)for(int g=geom;g<2;g++)
   for(int j=0;j<N;j++)if(i!=j&&(candidates&edge[i][j])){
    int mx=g?min(i,j):max(i,j), mn=g?max(i,j):min(i,j);
    if(g==geom && (mx<mx0 || mn>mn0))continue;
    if(g && fm>=0 && (mx>fm || mn<fn))continue;
    int afm=(!used&&!g)?mx:fm,afn=(!used&&!g)?mn:fn;
    U choices=possible[i];
    while(choices){
     int k=__builtin_ctz(choices);choices&=choices-1;
     U inversions=s?known[i]^opts[i][k]:opts[i][k];
     U zero=known[i]^inversions;
     if((seen|chosen)&zero)continue;
     array<U,N> next{};
     bool ok=true;
     for(int l=0;l<N;l++)if(l!=i&&!(used>>l&1u)){
      next[l]=possible[l]&comp[i][k][l];
      if(!next[l]){ok=false;break;}
     }
     if(ok&&dfs(used|1u<<i,seen|inversions,chosen|edge[i][j],s,g,mx,mn,afm,afn,next))return true;
    }
   }
 }
 return false;
}
int main(){
 setup();array<U,N> p;p.fill((1u<<25)-1);
 bool exists=dfs(0,0,0,0,0,-1,N,-1,N,p);
 cout<<"options 25 for each omission; nodes "<<nodes<<"; feasible "<<exists<<endl;
 return exists?1:0;
}
