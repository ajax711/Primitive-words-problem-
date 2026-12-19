// g++ -O3 -std=c++17 scripts/five_orders.cpp -o /tmp/orders && /tmp/orders
#include <bitset>
#include <iostream>
#include <vector>

template<int P, int Q>
struct Orders {
    static constexpr int N = 6*P*Q, A=N/P, B=N/Q;
    using Mask = std::bitset<N>;

    static bool fits(int a,int x,int b,int y) {
        int i=(b-a+N)%N, j=(i+y)%N;
        return i && j && i!=x && j!=x && (i<x)==(j<x);
    }

    // Every residue modulo six is one grid.
    static bool spans(const Mask& good) {
        for(int i=0;i<6;i++) {
            int label[P+Q];
            for(int j=0;j<P+Q;j++) label[j]=j;
            int need=P+Q-1;
            for(int k=0;k<P*Q;k++) if(good[6*k+i]) {
                int a=label[k%P], b=label[P+k%Q];
                if(a==b) continue;
                if(!--need) break;
                for(int& v:label) if(v==a) v=b;
            }
            if(need) return false;
        }
        return true;
    }

    struct Pair {int x,y; Mask allowed;};

    static bool check(int maxR,int minS,int maxS) {
        int count=0;
        for(int b=1;b<A;b++) if(b%6)
        for(int r=1;r<6*(maxR+1);r++) if(r%6) {
            std::vector<Pair> pairs;
            for(int x=0;x<N;x+=B) for(int y=b;y<N;y+=A) {
                if(!fits(x,A,y,B)) continue;
                Mask allowed;
                for(int t=0;t<N;t++)
                    if(fits(x,A,t,r) && fits(y,B,t,r)) allowed.set(t);
                pairs.push_back({x,y,allowed});
            }
            for(int s=6*minS+1;s<6*(maxS+1);s++) if(s%6) {
                Mask marked, compatible;
                for(int t=0;t<N;t++) if(fits(0,s,t,r)) compatible.set(t);
                for(int u=0;u<N;u++) {
                    Mask possible;
                    for(const auto& z:pairs)
                        if(fits(z.x,A,u,s) && fits(z.y,B,u,s)) possible |= z.allowed;
                    if(spans(possible & compatible)) marked.set(u);
                    compatible=(compatible<<1)|(compatible>>(N-1));
                }
                if(!spans(marked)) {
                    std::cerr<<"Failure "<<P<<" "<<Q<<" "<<b<<" "<<r<<" "<<s<<"\n";
                    return false;
                }
                count++;
            }
        }
        std::cout<<P<<" "<<Q<<" "<<count<<" cases passed\n";
        return true;
    }
};

int main() {
    return !(Orders<5,3>::check(2,0,1) && Orders<7,3>::check(1,4,4)
             && Orders<7,5>::check(3,11,11)
             && Orders<11,3>::check(4,6,6) && Orders<11,5>::check(7,18,18));
}
