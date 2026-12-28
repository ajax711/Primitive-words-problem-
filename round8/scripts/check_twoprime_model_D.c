/* twoprime-D.md: random test of the compatible-pair model on R_m, m = p^a q^b. usage: P Q LMAX N seed nmut m ; gcc -O2 */
/* General compatible-pair model for m = p*q (two primes).
   covered iff (C0) length vector not u- and not v-invariant, or there are an unequal p-pair {i,j} (same column,
   i-j multiple of u=m/p... i.e. j-i multiple of u) and an unequal q-pair {k,l} such that
   (a) endpoints distinct and the chords do not cross on the circle, or
   (b) they share one endpoint x, partners J (p-type or q-type) and K, where going forward from x the partner K
       is met before J, and some t in StartMis(z_x,z_J) <= s in EndMis(z_x,z_K).
   usage: gcm p q LMAX N seed [nmut] */
#include <stdio.h>
#include <stdlib.h>
#define MM 80
int m,P,Q,u,v,LMAX; unsigned W[MM]; int Ln[MM];
static int bit(unsigned w,int t){return (w>>t)&1;}
static int smin(int S,int X){ int a=Ln[S],b=Ln[X],mn=a<b?a:b; for(int t=0;t<mn;t++) if(bit(W[S],t)!=bit(W[X],t)) return t; if(b<a) return b; return -1;}
static int emax(int S,int X){ int d=Ln[X]-Ln[S],best=-1; for(int t=0;t<Ln[S];t++){int uu=t+d; if(uu>=0&&uu<Ln[X]&&bit(W[S],t)!=bit(W[X],uu)) best=t;} if(Ln[X]<Ln[S]){int vv=Ln[S]-Ln[X]-1; if(vv>best)best=vv;} return best;}
static int eq(int i,int j){return Ln[i]==Ln[j]&&W[i]==W[j];}
static int inv(int d,int lenonly){ for(int i=0;i<m;i++){ int j=(i+d)%m; if(Ln[i]!=Ln[j]) return 0; if(!lenonly&&W[i]!=W[j]) return 0;} return 1;}
static int fwd(int x,int y){ return ((y-x)%m+m)%m; }
static int cross(int a,int b,int c,int d){ /* chords {a,b},{c,d} distinct endpoints */
  int B=fwd(a,b), C=fwd(a,c), D=fwd(a,d); int cin=C<B, din=D<B; return cin!=din; }
int covered(){ if(!inv(u,1)&&!inv(v,1)) return 1;
  int pc[MM*MM][2],np=0,qc[MM*MM][2],nq=0;
  for(int i=0;i<m;i++) for(int j=i+1;j<m;j++){ if(eq(i,j)) continue; int d=j-i; if(d%u==0){pc[np][0]=i;pc[np][1]=j;np++;} else if(d%v==0){qc[nq][0]=i;qc[nq][1]=j;nq++;} }
  for(int a=0;a<np;a++) for(int b=0;b<nq;b++){
    int i=pc[a][0],j=pc[a][1],k=qc[b][0],l=qc[b][1];
    int x=-1,J=-1,K=-1; /* shared endpoint */
    if(i==k){x=i;J=j;K=l;} else if(i==l){x=i;J=j;K=k;} else if(j==k){x=j;J=i;K=l;} else if(j==l){x=j;J=i;K=k;}
    if(x<0){ if(!cross(i,j,k,l)) return 2; continue; }
    /* roles: the partner met first going forward from x is the end partner */
    int E,S_; if(fwd(x,J)<fwd(x,K)){E=J;S_=K;} else {E=K;S_=J;}
    int t=smin(x,S_), s=emax(x,E); if(t>=0&&s>=0&&t<=s) return 3;
  } return 0; }
int main(int argc,char**argv){ P=atoi(argv[1]);Q=atoi(argv[2]);LMAX=atoi(argv[3]); long N=atol(argv[4]); srand(atoi(argv[5])); int NM=argc>6?atoi(argv[6]):3;
 m=argc>7?atoi(argv[7]):P*Q; u=m/P; v=m/Q; long prim=0,unc=0;
 for(long it=0;it<N;it++){
   int nb=1+rand()%3; unsigned bw[3]; int bl[3]; for(int j=0;j<nb;j++){bl[j]=1+rand()%LMAX; bw[j]=rand()&((1u<<bl[j])-1);}
   int md=rand()%4;
   for(int i=0;i<m;i++){ int a=i%P,b=i%Q,c; if(md==0) c=0; else if(md==1) c=a%nb; else if(md==2) c=b%nb; else c=rand()%nb; W[i]=bw[c]; Ln[i]=bl[c]; }
   int nm=1+rand()%NM; for(int j=0;j<nm;j++){ int i=rand()%m; int op=rand()%4; if(op<2){ W[i]^=1u<<(rand()%Ln[i]); } else if(op==2){ int nl=1+rand()%LMAX; Ln[i]=nl; W[i]=rand()&((1u<<nl)-1);} else { int k=rand()%m; W[i]=W[k]; Ln[i]=Ln[k]; W[i]^=(rand()%2)<<(rand()%Ln[i]); } }
   if(rand()%2){ int d=rand()%2?u:v; for(int i=0;i<m;i++){ int j=i%d; if(Ln[i]!=Ln[j]){ int nl=Ln[j]; if(nl>Ln[i]) W[i]|=(rand()&((1u<<nl)-1))&~((1u<<Ln[i])-1); Ln[i]=nl; W[i]&=(1u<<nl)-1; } } }
   if(inv(u,0)||inv(v,0)) continue; prim++;
   if(!covered()){ unc++; if(unc<=5){ for(int i=0;i<m;i++){ for(int t=0;t<Ln[i];t++) putchar('0'+bit(W[i],t)); putchar(i<m-1?',':'\n'); } } }
 }
 printf("gcm p=%d q=%d primitive %ld uncovered %ld\n",P,Q,prim,unc); }
