"""Two necessary-condition checks for full30.md. Requires z3-solver."""
from itertools import product,combinations
import z3 as z
n=30
v=z.Ints(' '.join(f'x{i}' for i in range(n)))
pairs=[[(i,j) for i,j in combinations(range(n),2) if (j-i)%d==0] for d in (15,10,6)]
def compatible(a,b,c,d):
 return (a<c<b)==(a<d<b) and len({a,b,c,d})==4
s=z.Solver()
s.add(v[0]==0,v[15]==1)
for l in pairs:s.add(z.Or([v[i]!=v[j] for i,j in l]))
num=0
for xyz in product(*pairs):
 if all(compatible(*x,*y) for x,y in combinations(xyz,2)):
  s.add(z.Or([v[i]==v[j] for i,j in xyz]))
  num+=1
print(num,flush=True)

from itertools import permutations
def shared(s,allow):
 cases=set()
 for a,b,c in permutations(pairs):
  for (x,y),(k,l) in product(a,b):
   if len({x,y,k,l})!=3:continue
   u=next(iter({x,y}&{k,l}))
   v1,w=next(iter({x,y}-{u})),next(iter({k,l}-{u}))
   if (v1-u)%n < (w-u)%n:continue
   for i,j in c:
    if len({u,v1,w,i,j})<5:continue
    if not all(compatible(min(u,t),max(u,t),i,j) for t in (v1,w)):continue
    cases.add((u,v1,w,i,j))
 for u,p,q,i,j in cases:
  s.add(z.Or(v[u]==v[p],v[u]==v[q],v[i]==v[j],z.Not(allow(u,p,q))))
 print('cases',len(cases),flush=True)

L=[z.Int('l'+str(i)) for i in range(n)]
r=[[z.Int(f'r{min(i,j)}_{max(i,j)}') for i in range(30)] for j in range(30)]
t=[[z.Int(f't{min(i,j)}_{max(i,j)}') for i in range(30)] for j in range(30)]
s.add(z.Or([L[i]!=L[0] for i in range(30)]))
s.add(z.Or([z.And([L[i]==L[j] for i,j in l]) for l in pairs]))
for i,j in combinations(range(n),2):
 s.add(z.Implies(v[i]==v[j],L[i]==L[j]))
 for a in [r,t]:
  s.add(a[i][j]>=0,a[i][j]<=L[i],a[i][j]<=L[j],z.Implies(v[i]==v[j],a[i][j]==L[i]))
 s.add(z.Implies(z.And(L[i]==L[j],v[i]!=v[j]),r[i][j]+t[i][j]<L[i]))
shared(s,lambda u,p,q:r[u][p]+t[u][q]<L[u])

# First exclude dispersal outside multiples of five.
s.push()

for l in pairs:
 for i in range(30):s.add(z.Or([v[a]!=v[b] for a,b in l if a!=i and b!=i]))
def trans():
 for i,j,k in permutations(range(30),3):
  if not (i%2==j%2==k%2 or i%3==j%3==k%3 or i%5==j%5==k%5):continue
  for a in [r,t]:
   s.add(z.Implies(a[i][j]<a[i][k],a[j][k]==a[i][j]))

s.add(z.Or([v[i]!=v[(i+5)%30] for i in range(30) if i%5]))
trans()

result=s.check()
print(result,flush=True)
if result!=z.unsat:raise RuntimeError(result)
s.pop()
# Then handle a constant background using the R6 cover lemma.

for i in range(30):
 if i%5:s.add(v[i]==v[1])
for l in pairs:
 for i in range(30):s.add(z.Or([v[a]!=v[b] for a,b in l if a!=i and b!=i]))
for i,j,k in permutations([0,5,10,15,20,25,1],3):
 for a in [r,t]:
  s.add(z.Implies(a[i][j]<a[i][k],a[j][k]==a[i][j]),z.Implies(v[i]==v[j],a[i][k]==a[j][k]))
for i in range(30):
 if i%5:
  for a in [r,t]:
   for k in range(0,30,5):s.add(a[i][k]==a[1][k])
for u in range(0,30,5):
 for a,b in [(10,15),(15,20)]:
  q,p=(u+a)%30,(u+b)%30
  s.add(z.Implies(r[u][p]+t[u][q]<L[u],z.And(r[q][1]+t[u][q]>=L[q],r[u][p]+t[p][1]>=L[p])))
s.add(z.Or([r[u][(u+b)%30]+t[u][(u+a)%30]<L[u] for u in range(0,30,5) for a,b in [(10,15),(15,20)]]))

result=s.check()
print(result,flush=True)
if result!=z.unsat:raise RuntimeError(result)
