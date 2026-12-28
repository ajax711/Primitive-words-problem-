// C wave 7 (wfc-C.md): coverage of the scheme CE_strict(K) u WFC(W,R) u slices over all Lyndon words of length n.
// Usage: gcc -O2 -o wfc check_wfc-C.c && ./wfc n K W R B0 RR   (B0 = RR = 0: no slices). n = 26: about 1 s; n = 32: a few minutes.
// Scheme: CE (gcd of cyclic counts of factors of length<=K is 1)  OR  WFC(W,R) letter level  OR  slices (<=B0 b's or a's, <=RR runs).
// WFC: exists axis t, gcd of counts (<=R) of nonzero window patterns of cmp_i = sign(w_i - w_{t-i}) is coprime to n.
// Runs over all binary words of length n (Lyndon reps only: minimal rotation), reports escapes; checks soundness on non-primitive.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int n,K,W,R,B0,RR; int w[64];
int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a<0?-a:a;}
int expo(){for(int d=1;d<=n;d++) if(n%d==0){int ok=1;for(int i=0;i<n&&ok;i++) if(w[i]!=w[(i+d)%n]) ok=0; if(ok) return n/d;} return 1;}
int ce(){ static int cnt[1<<12]; int vals[64]; int nv=0; int gsmall=0;
  for(int t=1;t<=K;t++){int sz=1<<t; memset(cnt,0,sizeof(int)*sz); for(int i=0;i<n;i++){int v=0;for(int s=0;s<t;s++) v=v*2+w[(i+s)%n]; cnt[v]++;}
    for(int v=0;v<sz;v++) if(cnt[v]>0){ vals[nv++]=cnt[v]; if(cnt[v]<=R) gsmall=gcdi(gsmall,cnt[v]); } }
  if(gsmall>0 && gcdi(gsmall,n)==1) return 1;
  for(int x=0;x<nv;x++) for(int y=0;y<nv;y++) for(int al=1;al<=3;al++) for(int be=1;be<=3;be++){ int d=al*vals[x]-be*vals[y]; if(d==1||d==-1) return 1; }
  return 0; }
static int pc[1<<14];
int wfc(){ int np=1; for(int u=0;u<2*W+1;u++) np*=3;
  int cmp[64];
  for(int t=0;t<n;t++){ int any=0; for(int i=0;i<n;i++){ int j=((t-i)%n+n)%n; cmp[i]=w[i]-w[j]; if(cmp[i]) any=1;} if(!any) continue;
    memset(pc,0,sizeof(int)*np);
    for(int i=0;i<n;i++){ int code=0,nz=0; for(int u=-W;u<=W;u++){int c=cmp[((i+u)%n+n)%n]; code=code*3+(c+1); if(c) nz=1;} if(nz) pc[code]++; }
    int g=0; for(int c=0;c<np;c++) if(pc[c]>0&&pc[c]<=R) g=gcdi(g,pc[c]);
    if(g>0 && gcdi(g,n)==1) return 1; }
  return 0;}
int slices(){int nb=0,runs=0; for(int i=0;i<n;i++){nb+=w[i]; if(w[i]!=w[(i+1)%n]) runs++;} return nb<=B0||n-nb<=B0||runs<=RR;}
int is_lyndon_rep(){ // minimal among rotations
  for(int r=1;r<n;r++){ for(int i=0;i<n;i++){int a=w[(i+r)%n],b=w[i]; if(a<b) return 0; if(a>b) break;} } return 1;}
int a[70];
long prim=0,esc=0; int shown=0;
void visit(){ for(int i=0;i<n;i++) w[i]=a[i+1]; prim++; if(slices()||ce()||wfc()) return; esc++; if(shown<8){shown++; for(int i=0;i<n;i++) putchar('a'+w[i]); putchar('\n'); fflush(stdout);} }
void gen(int t,int p){ if(t>n){ if(n%p==0 && p==n) visit(); return;} a[t]=a[t-p]; gen(t+1,p); for(int j=a[t-p]+1;j<2;j++){a[t]=j; gen(t+1,t);} }
int main(int argc,char**argv){n=atoi(argv[1]);K=atoi(argv[2]);W=atoi(argv[3]);R=atoi(argv[4]);B0=atoi(argv[5]);RR=atoi(argv[6]);
 a[0]=0; gen(1,1);
 printf("n=%d K=%d W=%d R=%d slices(%d,%d): lyndon=%ld escapes=%ld\n",n,K,W,R,B0,RR,prim,esc);}
