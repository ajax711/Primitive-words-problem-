// C (hfamily-C.md 4.5): every binary primitive cyclic 30-vector has a stratified certificate inside E_30:
// (a) three pairwise disjoint, non-crossing unequal chords (one per prime 2,3,5, chord inside a class), or
// (b) a block-rainbow perfect matching (blocks 2,6,10,30, any rotation) with equal/strict sign constraints that are
// infeasible on the class quotient for p = 2, 3, 5.  gcc -O2 -o f30 check_f30-binary-C.c && ./f30   (about 15 s)
// For the m=30 binary necklaces without a disjoint non-crossing (2,3,5) triple, test the rigid adjacent-pair
// matching certificate: chords (2k+s, 2k+1+s), offsets x_j - x_i; prime p (d = 30/p classes) refuted iff the
// offset system y_class(j) - y_class(i) = offset on these chords is inconsistent with V_p.
#include <stdio.h>
#include <string.h>
#define M 30
int a[M+1], z[M]; long tot=0, bad=0, adjok=0;
typedef struct {int i,j;} P;
static int cross(int a1,int b1,int a2,int b2){ int x1=a1<b1?a1:b1, y1=a1<b1?b1:a1; int in2=(a2>x1&&a2<y1), in3=(b2>x1&&b2<y1); return in2!=in3; }
int tri(){ P p2[15],p3[30],p5[60]; int n2=0,n3=0,n5=0;
  for(int i=0;i<15;i++) if(z[i]!=z[i+15]) p2[n2++]=(P){i,i+15};
  for(int i=0;i<M;i++) for(int k=10;k<=20;k+=10){int j=i+k; if(j<M&&z[i]!=z[j]) p3[n3++]=(P){i,j};}
  for(int i=0;i<M;i++) for(int k=6;k<=24;k+=6){int j=i+k; if(j<M&&z[i]!=z[j]) p5[n5++]=(P){i,j};}
  for(int x=0;x<n2;x++) for(int y=0;y<n3;y++){ P A=p2[x],B=p3[y];
     if(A.i==B.i||A.i==B.j||A.j==B.i||A.j==B.j||cross(A.i,A.j,B.i,B.j)) continue;
     for(int t=0;t<n5;t++){ P C=p5[t];
       if(C.i==A.i||C.i==A.j||C.j==A.i||C.j==A.j||C.i==B.i||C.i==B.j||C.j==B.i||C.j==B.j) continue;
       if(cross(A.i,A.j,C.i,C.j)||cross(B.i,B.j,C.i,C.j)) continue; return 1; } }
  return 0; }
// consistency of y_c over classes with edges (ci,cj,off): union-find with potentials
int par[M], pot[M];
int fnd(int x){ while(par[x]!=x) x=par[x]; return x; }
int BL=2;
int eu[16],ev[16],ne; int adjm[M][M], col[M];
int dfs(int u,int d){ col[u]=1; for(int v=0;v<d;v++) if(adjm[u][v]){ if(col[v]==1) return 1; if(col[v]==0&&dfs(v,d)) return 1;} col[u]=2; return 0; }
int inconsistent(int d,int s){ for(int c=0;c<d;c++){par[c]=c;pot[c]=0;}
  int si[16],sj[16],ns=0;
  for(int k=0;k<15;k++){ int blk=(2*k)/BL, o=(2*k)%BL/2; int i=(blk*BL+o+s)%M, j=(blk*BL+BL-1-o+s)%M;
     int ci=i%d, cj=j%d, off=z[j]-z[i];
     if(off==0){ int ri=fnd(ci), rj=fnd(cj); if(ri!=rj) par[rj]=ri; }
     else { if(off>0){si[ns]=ci;sj[ns]=cj;} else {si[ns]=cj;sj[ns]=ci;} ns++; } }
  memset(adjm,0,sizeof adjm); memset(col,0,sizeof col);
  for(int t=0;t<ns;t++){ int a1=fnd(si[t]), b1=fnd(sj[t]); if(a1==b1) return 1; adjm[a1][b1]=1; }
  for(int c=0;c<d;c++) if(col[c]==0 && fnd(c)==c && dfs(c,d)) return 1;
  return 0; }
void visit(){ for(int i=0;i<M;i++) z[i]=a[i+1]; tot++; if(tri()) return; bad++;
  int bls[4]={2,6,10,30};
  for(int b=0;b<4;b++){ BL=bls[b]; for(int s=0;s<BL;s++) if(inconsistent(15,s)&&inconsistent(10,s)&&inconsistent(6,s)){adjok++; return;} }
  if(bad-adjok<=10){ for(int i=0;i<M;i++) putchar('0'+z[i]); puts(" no adj cert"); } }
void gen(int t,int p){ if(t>M){ if(p==M) visit(); return;} a[t]=a[t-p]; gen(t+1,p); for(int j=a[t-p]+1;j<2;j++){a[t]=j; gen(t+1,t);} }
int main(){ a[0]=0; gen(1,1); printf("necklaces %ld; no triple %ld; of these covered by a block-rainbow sign matching %ld\n",tot,bad,adjok); }
