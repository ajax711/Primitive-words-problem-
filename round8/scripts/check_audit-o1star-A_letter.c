#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(){ static char w[200000];
 int ps[]={3,5,7,11},Rs[]={4,7,8,9,12,13};
 for(int a=0;a<4;a++)for(int b=0;b<6;b++){int p=ps[a],R=Rs[b]; int g=p,h=R; while(h){int t=g%h;g=h;h=t;} if(g!=1||R<=p)continue;
  int al=12,be=17; int N=0; for(int i=0;i<p*R;i++){w[N++]='a'; int x=(i%p==0||i%R==0)?be:al; for(int t=0;t<x;t++)w[N++]='b';}
  int best=1<<30; for(int c=0;c<N;c++){int m=0; for(int i=0;i<N;i++){int j=((c-i)%N+N)%N; if(w[i]!=w[j])m++;} m/=2; if(m>0&&m<best)best=m;}
  printf("p=%d R=%d N=%d min nonzero letter-level mismatched pairs=%d\n",p,R,N,best);}
}
