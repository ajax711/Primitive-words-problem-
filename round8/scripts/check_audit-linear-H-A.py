# Audit of linear-H-A.md. Prop PS: on axis t* = s1+s2+1, chords (s1, s2+1) and (m+s1+1, m+s2) are matched (value 0)
# and raising those four runs by D yields a square run vector. Prop PB support: axes with periodic cmp^t.
import random
def hvec(m,k,seed):
    r=random.Random(seed); x=[r.randint(0,1) for _ in range(m)]
    s1=m//5; s2=m//2+m//7
    x[s1:s1+2]=[0,1]; x[s2:s2+2]=[1,0]; x[s2-k:s2]=x[s1-k:s1]; x[s2+2:s2+2+k]=x[s1+2:s1+2+k]
    xp=x[:]; xp[s1:s1+2]=[1,0]; xp[s2:s2+2]=[0,1]
    return x+xp,s1,s2
okPS=0; per_axes=[]
for seed in range(12):
    m=60+10*seed; v,s1,s2=hvec(m,4,seed); n=2*m; L,D=7,24
    r=[L+D*b for b in v]; t=(s1+s2+1)%n
    c1=(s1,(t-s1)%n); c2=((m+s1+1)%n,(t-m-s1-1)%n)
    matched=all(r[a]==r[b]==L for a,b in (c1,c2))
    r2=r[:]
    for a,b in (c1,c2): r2[a]+=D; r2[b]+=D
    okPS+= matched and r2[:m]==r2[m:]
    for tt in range(n):
        cm=[(v[i]>v[(tt-i)%n])-(v[i]<v[(tt-i)%n]) for i in range(n)]
        if any(n%d==0 and all(cm[i]==cm[(i+d)%n] for i in range(n)) for d in range(1,n)): per_axes.append((seed,tt==t))
print('Prop PS: H vectors where the two pumps give a square:',okPS,'of 12')
print('axes with periodic cmp^t (seed, is t*):',per_axes)
