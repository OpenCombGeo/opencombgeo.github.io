#include <bits/stdc++.h>
using namespace std;
using mask=uint32_t;
int bit[8][8];mask observe[8],inv[8][25],ok[8][25][8];long long nodes=0;
array<pair<int,int>,28> ep;
bool shortpath(mask g){
 if(g==0)return true;
 vector<vector<int>> adj(8);int cnt=0,st=-1;
 for(int k=0;k<28;k++)if(g&(1u<<k)){auto [x,y]=ep[k];adj[x].push_back(y);adj[y].push_back(x);cnt++;}
 if(cnt>3)return false;
 for(int x=0;x<8;x++){if(adj[x].size()>2)return false;if(adj[x].size()==1)st=x;}
 if(st<0)return false;int prev=-1,x=st,walk=0;
 while(true){int y=-1;for(int z:adj[x])if(z!=prev){y=z;break;}if(y<0)break;if(++walk>cnt)return false;prev=x;x=y;}
 return walk==cnt;
}
void init(){
 int k=0;for(int x=0;x<8;x++)for(int y=x+1;y<8;y++){bit[x][y]=bit[y][x]=k;ep[k++]={x,y};}assert(k==28);
 for(int i=0;i<8;i++){
  vector<int> p;for(int x=0;x<8;x++)if(x!=i)p.push_back(x);
  for(int x:p)for(int y:p)if(x<y)observe[i]|=1u<<bit[x][y];
  int t=0;do {mask a=0;for(int x=0;x<7;x++)for(int y=x+1;y<7;y++)if(p[x]>p[y])a|=1u<<bit[p[x]][p[y]];
  if(shortpath(a)){assert(t<25);inv[i][t++]=a;}}while(next_permutation(p.begin(),p.end()));assert(t==25);
 }
 for(int i=0;i<8;i++)for(int k=0;k<25;k++)for(int j=0;j<8;j++)if(j!=i)for(int l=0;l<25;l++)if(shortpath((inv[i][k]^inv[j][l])&(observe[i]&observe[j])))ok[i][k][j]|=1u<<l;
}
bool visit(int left,mask up,mask force,int last_s,int last_g,int prevmax,int prevmin,int firstmax,int firstmin,const array<mask,8>& choices){
 ++nodes;if(!left)return true;
 for(int i=7;i>=0;i--)if(left&(1<<i)){
  int rem=left^(1<<i);
  for(int z=24;z>=0;z--)if(choices[i]&(1u<<z)){
   array<mask,8> updated{};bool good=true;
   for(int j=0;j<8;j++)if(rem&(1<<j)){updated[j]=choices[j]&ok[i][z][j];if(!updated[j]){good=false;break;}}if(!good)continue;
   for(int s=last_s;s<=1;s++){
    mask yes=inv[i][z]^(s?observe[i]:0);
    if((observe[i]&~yes)&(up|force))continue;
    for(int g=last_g;g<=1;g++)for(int j=7;j>=0;j--)if(j!=i){
     mask f=1u<<bit[i][j];if(up&f)continue;
     int x=g?min(i,j):max(i,j), y=g?max(i,j):min(i,j);
     if(last_g==g && (x<prevmax||y>prevmin))continue;
     if(g && firstmax>=0 && (x>firstmax||y<firstmin))continue;
     int a=firstmax,b=firstmin;if(!g&&firstmax<0){a=x;b=y;}
     if(visit(rem,up|yes,force|f,s,g,x,y,a,b,updated))return true;
    }
   }
  }
 }
 return false;
}
int main(){init();array<mask,8> c;c.fill((1u<<25)-1);bool found=visit(255,0,0,0,0,-1,8,-1,8,c);cout<<"independent reverse-order DFS nodes "<<nodes<<" found "<<found<<endl;return found;}
