// g++ -O3 -std=c++17 grid2310.cpp -o /tmp/grid && /tmp/grid
#include <algorithm>
#include <array>
#include <bitset>
#include <iostream>
#include <vector>
using namespace std;
constexpr int N=2310;
using Mask=bitset<N>;
struct Chord {
    int a,b;
    Chord(int i,int p):a(i%N),b((i+N/p)%N){if(a>b)swap(a,b);}
    bool inside(int i)const{return a<i&&i<b;}
    bool fits(Chord y)const{
        return a!=y.a&&a!=y.b&&b!=y.a&&b!=y.b&&inside(y.a)==inside(y.b);
    }
};
vector<Chord> family(int i,int p,int q){
    vector<Chord> v;
    for(int j=0;j<q;j++)for(int k=0;k<2;k++)v.emplace_back(i+j*(N/q)+k,p);
    return v;
}
// Each allowed start is an edge between its p and q coordinates.
// Zero on a spanning tree forces an additive array to vanish.
bool spans(const Mask& good,int p,int q){
    int step=N/(p*q);
    for(int t=0;t<step;t++){
        int label[22];
        for(int i=0;i<p+q;i++)label[i]=i;
        int left=p+q-1;
        for(int j=t;j<N;j+=step)if(good[j]){
            int a=label[j%p],b=label[p+j%q];
            if(a==b)continue;
            if(!--left)break;
            for(int i=0;i<p+q;i++)if(label[i]==a)label[i]=b;
        }
        if(left)return false;
    }
    return true;
}
bool check(int p,int q,int r,int s){
    array<int,4> primes={p,q,r,s};
    vector<vector<Mask>> ok(4,vector<Mask>(N));
    for(int k=0;k<4;k++)for(int i=0;i<N;i++)for(int j=0;j<N;j++)
        if(Chord(i,primes[k]).fits(Chord(j,r)))ok[k][i].set(j);
    auto A=family(0,p,q);
    long long bad=0,all=0;
    for(int b=1;b<N/p;b+=2){
        auto B=family(b,q,p);
        vector<pair<Chord,Chord>> pairs;
        vector<Mask> avail;
        for(auto x:A)for(auto y:B)if(x.fits(y)){
            pairs.emplace_back(x,y);
            auto starts=[](Chord z,int l){return z.b-z.a==N/l?z.a:z.b;};
            avail.push_back(ok[0][starts(x,p)]&ok[1][starts(y,q)]);
        }
        Mask possible;
        for(int i=0;i<N;i++){
            Chord z(i,s);
            Mask good;
            for(size_t j=0;j<pairs.size();j++){
                auto [x,y]=pairs[j];
                if(z.fits(x)&&z.fits(y))good|=avail[j];
            }
            if(spans(good&ok[3][i],p,q))possible.set(i);
            else bad++;
            all++;
        }
        if(!spans(possible,p,q)){
            cout<<"failed "<<p<<" "<<q<<" "<<r<<" "<<s<<" b="<<b<<endl;
            return false;
        }
    }
    cout<<p<<" "<<q<<" "<<r<<" "<<s<<" exceptions "<<bad<<" of "<<all<<endl;
    return true;
}
int main(){
    array<int,4> a={3,5,7,11};
    int failures=0;
    do{
        auto [p,q,r,s]=a;
        if(p>q&&r>s&&!(p==5 ? check(p,q,s,r) : check(p,q,r,s)))failures++;
    }while(next_permutation(a.begin(),a.end()));
    return failures;
}
