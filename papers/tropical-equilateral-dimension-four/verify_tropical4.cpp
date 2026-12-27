/*
   Exact finite verifier for the dimension-four tropical Sperner theorem.
   C++17, no external dependencies. All arithmetic is integer arithmetic.
*/
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
using Row=array<int,6>;using Mat=array<Row,6>;using Mask=uint64_t;
const array<pair<int,int>,6> es{{{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}}};
vector<Row> S; 
void require(bool b,const char* why){if(!b)throw runtime_error(why);}
int edgeid(int i,int j){if(i>j)swap(i,j);for(int k=0;k<6;k++)if(es[k]==make_pair(i,j))return k;throw runtime_error("bad edge");}
// Generate all unoriented simple path and simple cycle directions on K4.
void directions(){
 set<Row> all;
 for(int k=2;k<=4;k++){
   array<int,4> p{1,2,3,4};
   do{
    for(int closed=0;closed<=1;closed++){
     if(closed&&k==2)continue;
     Row z{};int ne=k-1+closed;
     for(int l=0;l<ne;l++){int i=p[l],j=p[(l+1)%k];z[edgeid(i,j)]+=i<j?1:-1;}
     auto it=find_if(z.begin(),z.end(),[](int a){return a!=0;});require(it!=z.end(),"zero direction");
     if(*it<0)for(int&a:z)a=-a;
     all.insert(z);
    }
   }while(next_permutation(p.begin(),p.end()));
 }
 S.assign(all.begin(),all.end());require(S.size()==37,"direction count");
}
// Fraction-free Bareiss elimination, with explicit exact division checks.
int det(Mat A) {
 long long d=1;int sign=1;
 for(int k=0;k<5;k++) {
  int j=k;while(j<6&&!A[j][k])j++;
  if(j==6)return 0;
  if(j!=k){swap(A[j],A[k]);sign=-sign;}
  long long p=A[k][k];
  for(int i=k+1;i<6;i++)for(int l=k+1;l<6;l++){
    long long num=p*A[i][l]-static_cast<long long>(A[i][k])*A[k][l];
    require(d&&num%d==0,"Bareiss inexact division");
    long long val=num/d;require(abs(val)<=4096,"unexpected minor"); A[i][l]=static_cast<int>(val);
  }
  for(int i=k+1;i<6;i++)A[i][k]=0;
  d=p;
 }
 return sign*A[5][5];
}
Mat A;map<int,long long> determinants;
void detrec(int k,int st){if(k==6){determinants[abs(det(A))]++;return;}for(int i=st;i+(6-k)<=int(S.size());i++){A[k]=S[i];detrec(k+1,i+1);}}
long long grid=0,rankok=0; map<int,long long> denominators,cliques;
int maxv=0,maxc=0;array<Mask,63> adj{};
int inv7(int x){static const int a[]={0,1,4,5,2,3,6};return a[x];}
int mod7(int x){return ((x%7)+7)%7;}
// Rank six over Q iff rank six over F7: all nonzero maximal minors <=6.
bool rankfull(const Row&b,int d){
 array<Row,6> E{};int pivot=0;
 for(auto r:S){
   int dot=inner_product(r.begin(),r.end(),b.begin(),0);
   if(dot%d)continue;
   for(int j=0;j<6;j++)r[j]=mod7(r[j]);
   for(int i=0;i<6;i++)if(r[i]){
     if(!E[i][i]){int k=inv7(r[i]);for(int j=i;j<6;j++)E[i][j]=(r[j]*k)%7;if(++pivot==6)return true;break;}
     int k=r[i];for(int j=i;j<6;j++)r[j]=mod7(r[j]-k*E[i][j]);
   }
 }
 return false;
}
struct Vtx{int high,low;};
vector<Vtx> verts(const Row&b,int d){
 vector<Vtx> V;
 // All vertices must be on the grid, because a spanning tree of tight
 // difference constraints determines every coordinate by integer path sums.
 for(int y1=0;y1<=d;y1++)for(int y2=0;y2<=d;y2++)for(int y3=0;y3<=d;y3++)for(int y4=0;y4<=d;y4++){
   int y[]={0,y1,y2,y3,y4};
   int high=0,low=0;int G[5]={};bool ok=true;
   auto connect=[&](int i,int j){G[i]|=1<<j;G[j]|=1<<i;};
   for(int i=1;i<=4;i++)if(y[i]==0){low|=1<<(i-1);connect(0,i);}else if(y[i]==d){high|=1<<(i-1);connect(0,i);}
   for(int k=0;k<6;k++){
     auto [i,j]=es[k];int diff=y[i]-y[j];
     if(diff>b[k]||diff<b[k]-d){ok=false;break;}
     if(diff==b[k]){high|=1<<(k+4);connect(i,j);}
     else if(diff==b[k]-d){low|=1<<(k+4);connect(i,j);}
   }
   if(!ok)continue;
   int reached=1;for(int a=0;a<4;a++)for(int i=0;i<5;i++)if(reached&(1<<i))reached|=G[i];
   // Vertex iff tight difference-constraint graph is connected.
   if(reached==31)V.push_back({high,low});
 }
 return V;
}
int pc(Mask m){int x=0;while(m){m&=m-1;x++;}return x;}
int lowbit(Mask m){require(m!=0,"empty bitmask");int i=0;while(!(m&1)){i++;m>>=1;}return i;}
int best=0;
void clique(Mask m,int cnt){
  if(cnt+pc(m)<=best)return;
  best=max(best,cnt);
  while(m){
    if(cnt+pc(m)<=best)return;
    int v=lowbit(m);m&=~(Mask(1)<<v);
    clique(m&adj[v],cnt+1);
  }
}
void check(const Row&b,int d){
 auto V=verts(b,d);int n=int(V.size());require(0<n&&n<=63,"vertex count");
 maxv=max(maxv,n);
 fill(adj.begin(),adj.end(),Mask(0));
 // Two vertices are diametral iff some width-one inequality is tight at opposite ends.
 for(int i=0;i<n;i++)for(int j=0;j<i;j++)if((V[i].high&V[j].low)||(V[i].low&V[j].high)){adj[i]|=Mask(1)<<j;adj[j]|=Mask(1)<<i;}
 best=0;clique((Mask(1)<<n)-1,0);cliques[best]++;
 maxc=max(maxc,best);
 require(best<=10,"clique exceeds ten");
 if(best>=8)for(int a:b)require(2*a==d,"noncentral large clique");
}
void rec(Row&b,int d,int j){
 if(j==6){grid++;int g=d;for(int a:b)g=gcd(g,a);if(g!=1)return;
  if(!rankfull(b,d))return;
  rankok++;denominators[d]++;check(b,d);return;
 }
 for(int i=0;i<=d;i++){b[j]=i;rec(b,d,j+1);}
}
// Explicit seven-point distance-two example excluded from any radius-one
// ball. The cycle inequalities are z0-z1<=-1, z1-z2<=-1, z2-z0<=1.
void seven(){
 const int X[7][5]={{0,0,0,0,1},{0,0,0,1,0},{0,0,1,0,0},
 {0,0,1,2,2},{0,0,2,1,2},{0,0,2,2,1},{0,2,2,2,2}};
 for(int i=0;i<7;i++)for(int j=0;j<i;j++){
   int lo=10,hi=-10;for(int a=0;a<5;a++){int z=X[i][a]-X[j][a];lo=min(lo,z);hi=max(hi,z);}
   require(hi-lo==2,"seven example distance");
 }
 int sum=0;array<int,3> cycle{0,1,2};
 for(int h=0;h<3;h++){
  int i=cycle[h],j=cycle[(h+1)%3];int mx=-10;for(auto&r:X)mx=max(mx,r[j]-r[i]);sum+=1-mx;
 }
 require(sum==-1,"seven example obstruction");cout<<"seven-point witness: pairwise distance 2, negative center cycle -1\n";
}
int main(){
 directions();detrec(0,0);
 const map<int,long long> edt{{0,1195252},{1,918626},{2,185524},{3,17607},{4,7100},{5,360},{6,315}};
 require(determinants==edt,"determinant histogram");
 cout<<"directions "<<S.size()<<"\n";
 for(auto [k,v]:determinants)cout<<"det "<<k<<" "<<v<<"\n";
 Row b;
 for(int d=1;d<=6;d++)rec(b,d,0);
 cout<<"grid "<<grid<<" rank "<<rankok<<" max_vertices "<<maxv<<" max_clique "<<maxc<<"\n";
 const map<int,long long> edn{{1,64},{2,237},{3,472},{4,716},{5,384},{6,630}};
 const map<int,long long> ecl{{2,54},{3,976},{4,656},{5,726},{6,40},{7,50},{10,1}};
 require(grid==184819&&rankok==2503&&maxv==62&&maxc==10&&denominators==edn&&cliques==ecl,"parameter histogram");
 for(auto [k,v]:denominators)cout<<"den "<<k<<" "<<v<<"\n";
 for(auto [k,v]:cliques)cout<<"clique "<<k<<" "<<v<<"\n";
 seven();cout<<"PASS\n";
}
