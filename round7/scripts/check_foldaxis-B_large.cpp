#include <bits/stdc++.h>
using namespace std; typedef vector<int> V;
bool per(const V&x){int n=x.size();for(int d=1;d<n;d++)if(n%d==0){bool ok=true;for(int i=0;i<n&&ok;i++)ok=x[i]==x[(i+d)%n];if(ok)return true;}return false;}
int sg(int v){return (v>0)-(v<0);}
bool good(const V&x,int&good_axes){int n=x.size();good_axes=0;V D(n),r;for(int c=0;c<n;c++){for(int i=0;i<n;i++)D[i]=sg(x[i]-x[(c-i+n)%n]);r.clear();for(int i=0;i<n;i++)if(D[i]!=D[(i+n-1)%n])r.push_back(D[i]);if(r.size()&&!per(r)){good_axes++;return true;}}return false;}
void show(const V&x){for(int v:x)printf("%d",v);puts("");}
int main(int c,char**a){string m=a[1];int g;
 if(m=="bin"){for(int n=21;n<=26;n++){long miss=0,tot=0;V x(n);
   // necklaces via FKM
   V w(n+1,0);function<void(int,int)>gen=[&](int t,int p){if(t>n){if(p==n){for(int i=0;i<n;i++)x[i]=w[i+1];tot++;if(!good(x,g)){if(miss++<3)show(x);}}return;}w[t]=w[t-p];gen(t+1,p);for(int j=w[t-p]+1;j<2;j++){w[t]=j;gen(t+1,t);}};gen(1,1);printf("n=%d lyndon=%ld miss=%ld\n",n,tot,miss);fflush(stdout);}}
 if(m=="kary"){int k=atoi(a[2]),N=atoi(a[3]);for(int n=2;n<=N;n++){long miss=0,tot=0;V x(n),w(n+1,0);function<void(int,int)>gen=[&](int t,int p){if(t>n){if(p==n){for(int i=0;i<n;i++)x[i]=w[i+1];tot++;if(!good(x,g)){if(miss++<3)show(x);}}return;}w[t]=w[t-p];gen(t+1,p);for(int j=w[t-p]+1;j<k;j++){w[t]=j;gen(t+1,t);}};gen(1,1);printf("k=%d n=%d tot=%ld miss=%ld\n",k,n,tot,miss);fflush(stdout);}}
 if(m=="runs"){ // near-regular binary words with 2r runs, lengths base+eps
  mt19937 R(1);int T=atoi(a[2]);for(int r=2;r<=12;r++)for(int E=1;E<=4;E++)for(int B:{1,4}){long miss=0,tot=0;for(int t=0;t<T;t++){V x;V e(2*r);int mode=t%3; if(mode==0)for(int&v:e)v=R()%(E+1);else{ // sum of periodic + sparse defect / sums of two periodic
     int K=2*r;V ds;for(int d=2;d<K;d+=2)if(K%d==0)ds.push_back(d);if(ds.empty())ds.push_back(2);int d1=ds[R()%ds.size()],d2=ds[R()%ds.size()];V p(d1),q(d2);for(int&v:p)v=R()%(E+1);for(int&v:q)v=(mode==2)?R()%(E+1):0;for(int i=0;i<K;i++)e[i]=p[i%d1]+q[i%d2];if(mode==1)e[R()%K]+=1+R()%E;}
    for(int i=0;i<2*r;i++)for(int j=0;j<B+e[i];j++)x.push_back(i&1);if(per(x))continue;tot++;if(!good(x,g)){if(miss++<2)show(x);}}
   printf("r=%d E=%d B=%d tot=%ld miss=%ld\n",r,E,B,tot,miss);fflush(stdout);}}
}
