// C (hfamily-C.md): letter-level WFC(W,R) on one cyclic word read from a file; prints whether a certificate exists and the
// minimum nonzero window-pattern count over all axes.  gcc -O2 -o hf check_hfamily-C.c && ./hf word.txt W R
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static char w[200000]; static signed char cmp[200000]; int n;
int gcdi(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"r"); n=fread(w,1,200000,f); while(n&&(w[n-1]=='\n'))n--; int W=atoi(argv[2]),R=atoi(argv[3]);
 int np=1; for(int u=0;u<2*W+1;u++) np*=3; int *pc=malloc(sizeof(int)*np); int found=0; long minsmall=1L<<40;
 for(int t=0;t<n&&!found;t++){ int any=0; for(int i=0;i<n;i++){int j=((t-i)%n+n)%n; cmp[i]=(w[i]>w[j])-(w[i]<w[j]); if(cmp[i])any=1;} if(!any)continue;
   memset(pc,0,sizeof(int)*np);
   for(int i=0;i<n;i++){int code=0,nz=0; for(int u=-W;u<=W;u++){int c=cmp[((i+u)%n+n)%n]; code=code*3+c+1; if(c)nz=1;} if(nz) pc[code]++;}
   int g=0; for(int c=0;c<np;c++){ if(pc[c]>0&&pc[c]<minsmall) minsmall=pc[c]; if(pc[c]>0&&pc[c]<=R) g=gcdi(g,pc[c]);} if(g&&gcdi(g,n)==1){found=1; printf("certificate axis %d\n",t);} }
 printf("n=%d W=%d R=%d found=%d min nonzero pattern count over axes=%ld\n",n,W,R,found,minsmall);}
