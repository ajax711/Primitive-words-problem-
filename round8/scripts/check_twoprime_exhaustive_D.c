/* twoprime-D.md: exhaustive test of the compatible-pair model, m = P*Q, segments <= LMAX. usage: P Q LMAX */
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
int main(int argc,char**argv){ P=atoi(argv[1]);Q=atoi(argv[2]); int LM=atoi(argv[3]); m=P*Q;u=m/P;v=m/Q;
 unsigned ws[64]; int ls[64]; int nw=0; for(int L=1;L<=LM;L++) for(unsigned w=0;w<(1u<<L);w++){ws[nw]=w;ls[nw]=L;nw++;}
 long tot=0,unc=0; int idx[MM]={0};
 while(1){ for(int i=0;i<m;i++){W[i]=ws[idx[i]];Ln[i]=ls[idx[i]];}
   if(!inv(u,0)&&!inv(v,0)){ tot++; if(!covered()) unc++; }
   int j=0; while(j<m){ idx[j]++; if(idx[j]<nw) break; idx[j]=0; j++; } if(j==m) break; }
 printf("exhaustive gcm p=%d q=%d seglen<=%d primitive %ld uncovered %ld\n",P,Q,LM,tot,unc); }
