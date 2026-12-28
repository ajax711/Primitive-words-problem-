/* twoprime-D.md: Step-1 lemma, exhaustive over alphabet size K (z_0 = 0). usage: P Q K */
/* enumerate vectors over alphabet {0..K-1} of length m=pq, primitive, with NO disjoint non-crossing (p-chord, q-chord)
   pair of unequal chords. Print canonical (up to rotation) representatives. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int m,P,Q,K; int z[64];
int fwd(int x,int y){return ((y-x)%m+m)%m;}
int cross(int a,int b,int c,int d){int B=fwd(a,b),C=fwd(a,c),D=fwd(a,d);return (C<B)!=(D<B);}
int main(int c,char**v){P=atoi(v[1]);Q=atoi(v[2]);K=atoi(v[3]);m=P*Q;int u=Q,w=P; long tot=1; for(int i=0;i<m;i++) tot*=K;
 long cnt=0,shown=0;
 for(long x=0;x<tot;x++){ long y=x; for(int i=0;i<m;i++){z[i]=y%K;y/=K;}
   if(z[0]!=0) continue; /* symmetry: first letter 0 */
   int iu=1,iv=1; for(int i=0;i<m;i++){ if(z[i]!=z[(i+u)%m]) iu=0; if(z[i]!=z[(i+w)%m]) iv=0;} if(iu||iv) continue;
   int ok=1;
   for(int i=0;i<m&&ok;i++) for(int j=i+1;j<m&&ok;j++){ if((j-i)%u||z[i]==z[j]) continue;
     for(int k=0;k<m&&ok;k++) for(int l=k+1;l<m;l++){ if((l-k)%w||z[k]==z[l]) continue; if(k==i||k==j||l==i||l==j) continue; if(!cross(i,j,k,l)){ok=0;break;} } }
   if(!ok) continue; cnt++;
   /* print if lexicographically minimal rotation */
   int minrot=1; for(int r=1;r<m&&minrot;r++){ for(int i=0;i<m;i++){ int a=z[(i+r)%m],b=z[i]; if(a<b){minrot=0;break;} if(a>b) break; } }
   if(minrot&&shown<40){ shown++; for(int i=0;i<m;i++) printf("%d",z[i]); printf("\n"); }
 }
 printf("p=%d q=%d K=%d step1-survivors %ld\n",P,Q,K,cnt);}
