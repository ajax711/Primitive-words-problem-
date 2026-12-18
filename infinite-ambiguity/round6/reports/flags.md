# Which scales can obstruct a bounded slice?

[written proof] Two results. First, an exact criterion for a non-context-free Kászonyi–Katsura slice using a single flag of at most n real directions. Second, **the proposed obstruction in R4/reports/kk.md §4 cannot occur**, even with arbitrarily many leading directions and zero coordinates. It checks only the primes surviving all leading directions. The exact criterion must also prevent periods from reappearing under positive changes of scale.

Here R4 is `../../claude_round4-5_2026-11-18`. Fix n ≥ 2. Put
$V_p=\{x:x_i=x_{i+n/p}\}$ for each prime p dividing n (all indices cyclic, equality for all i), and
$E_n=\mathbb N^n\setminus\bigcup_p V_p$, with zero allowed in the natural numbers.
By the bounded-language theorem [published] as applied in `../../../context-free/reports/bounded.md` L1–L2, the regular slice $Q\cap(ab^*)^n$ is CF exactly when $E_n$ is a finite union of stratified linear sets. The block count is fixed and every root starts at an a, so no fractional block shift enters this test.

## 1. Exact criterion [written proof]

Call a list P of nonzero natural columns admissible if it is linearly independent and stratified (each column has support size ≤ 2 and no pair of support chords cross in cyclic order). Write
$$
 C^+(P)=\{P u:u_j>0\text{ for every }j\}.
$$
All coefficients here are real. Call P safe if $C^+(P)\cap V_p=\varnothing$ for every p. Boundary faces with missing columns need not be safe.

A flag X consists of k rows $x^1,\ldots,x^k\in\mathbb R^n$, $1\le k\le n$. Regard each coordinate as a k-tuple in lexicographic order. Require all coordinates nonnegative in this order and for each p at least one pair of coordinates at distance n/p unequal as tuples. Say X fits P if $x^r=P u^r$ for all r and each coefficient tuple $(u^1_j,\ldots,u^k_j)$ is lexicographically **strictly** positive.

**Theorem.** The slice is non-CF iff some such flag fits no safe admissible P. The quantifier over P allows unbounded integer entries.

**Homogenization.** First suppose $E_n$ is a finite union of stratified linear sets. Make each set's periods independent. Discard zero columns and, given a dependence, write it as $P a=P b$ with a,b disjointly supported nonzero natural vectors. In any representation replace a by b as long as possible (the sum on the support of a decreases). Some coefficient j is then less than $a_j$ with $a_j>0$. For each such j and each possible bounded value absorb its term into the base and omit column j. The finite union is exact, and recursion terminates.

For fixed $x\in E_n$, infinitely many factorial multiples $Lx$ lie in one resulting piece $c+P\mathbb N^s$. Taking differences gives $x=P a$, then $c=P b$, with a,b rational by independence. The coefficients $L a-b$ are nonnegative integers for these L. Thus $a\ge0$, and b is integral by taking L divisible by all denominators of a. Put $J=\{j:a_j>0\}$. If $C^+(P_J)$ met some $V_p$, the homogeneous rational equations and strict inequalities would give a positive rational solution, hence a positive integer solution v after scaling. Extend v by zeros. Then $t v-b$ is nonnegative integral for large integer t (off J use $-b\ge0$). This puts $t P v$ in the piece and in $V_p$, impossible. Thus x lies in a safe positive cone. Only finitely many sublists occur over the finite cover.

Conversely every safe positive cone has stratified integer points. For $x=P u$ integral with $u>0$, subtract nonnegative integer multiples of each column to reduce each coefficient into $(0,1]$. The resulting integral remainders belong to a bounded set. Each remainder plus all nonnegative integer column sums stays in the cone. This proves equivalence to a finite safe cone cover of the integer points.

**Passage to flags.** For independent P, membership in $C^+(P)$ is a finite list of homogeneous rational linear equalities and strict inequalities by a rational left inverse and the span equations. Interpreting the same tests lexicographically is exactly fitting P. Any finite list of rational forms evaluated at a flag has the same signs at an ordinary rational vector. Indeed use $x^1+\epsilon x^2+\cdots+\epsilon^{k-1}x^k$ for small positive ε, and approximate within the rational subspace of all required zero forms. Scaling to integers preserves the signs. Include the coordinate and prime-shift difference forms in this list. Thus any flag missed by a finite collection gives a point of $E_n$ missed by that collection.

If there is no finite cover, enumerate the countably many safe P and choose a sequence in $E_n$ escaping each successive finite prefix (repeat a finite list if necessary). Pass to a diagonal subsequence on which the sign of each rational linear form eventually stabilizes. These eventual signs are realized by a flag of length at most n. For completeness, start with the full space W of rational forms, identified with coefficient vectors. If every form in W eventually vanishes, finish. Otherwise project the sequence orthogonally to the real span of W. Projections are eventually nonzero since some form in W is eventually nonzero. Normalize to unit length and pass to a subsequence converging to a unit vector h. Append row h. Every form in W nonzero on h has the prescribed eventual sign. Restrict W to its rational elements vanishing on h and repeat. Rational dimension strictly decreases since h belongs to the real span of W and is nonzero. The flag satisfies the required inequalities and prime tests by eventual signs, and escapes every cone by its finite test list. This proves the theorem.

**Equivalent safety test.** For each p, require a rational linear functional f vanishing on $V_p$, with $f(P_j)\ge0$ for every j and strict for at least one j. Indeed in the quotient by $V_p$, a strictly positive dependence summing to zero exists exactly when zero belongs to the relative interior of the convex hull of all projected columns (normalize coefficients and, conversely, average representations giving each column positive weight). Otherwise strict separation from the hull or a supporting hyperplane at its relative boundary gives the desired functional. Rationality follows by solving rational equations and strict inequalities for the same pattern of zeros and signs.

## 2. Why simultaneous leading directions do not suffice [written proof]

Let H be any finite list of real rows, lexicographically nonnegative in each coordinate as before. Let A be the set of primes p dividing n for which **every** row of H lies in $V_p$. Let δ be any real row outside $V_p$ for each p in A. Then there is a stratified finite set P of natural columns and a representation of H by these columns with lexicographically positive coefficient tuples such that
$$
 \delta\notin \operatorname{span}_{\mathbb R}(P)+V_p\qquad(p\in A).
$$
We can take P independent. This is precisely the escape needed to defeat the proposed test of R4 §4. In the two-row case, the columns with positive first coefficient represent h with all coefficients positive, and the remaining columns represent g with positive coefficients modulo the span of the first group. Adding a sufficiently large multiple of h to g makes all coefficients positive if desired.

**Proof.** If A is empty use active singleton coordinates. Otherwise put $m=\prod_{p\in A}p$ and $d=n/m$. Each leading row repeats m consecutive copies of a block of length d since $\gcd_{p\in A}(n/p)=d$. Collapse consecutive blocks by
$$
 (Bx)_j=\sum_{a=0}^{d-1}t^a x_{dj+a},\quad 0\le j<m.
$$
Choose an integer $1\le t\le 1+|A|(d-1)$ so that $B\delta$ has no period m/p for p in A. Such t exists by the weighted projection argument [written proof] in the OpenAI campaign's `nov17_context_free_searches/closure_search_20261117.md` §1. For each p one unequal block pair gives a nonzero polynomial of degree at most d−1, ruling out at most d−1 choices. B sends each corresponding $V_p$ into the period m/p subspace $V'_p$.

Use the reflection theorem [audited report] of R4 `reports/kk.md` Theorem A in dimension m. Its proof uses only real linear equalities and CRT, so applies to real rows. It gives a reflection $j\mapsto c-j$ with fixed subspace S such that $B\delta\notin S+V'_p$ simultaneously for every p in A. It remains to realize H by stratified columns mapping into S.

For a fixed block of the reflection use singleton columns for its nonzero coordinates. For two blocks exchanged by the reflection, give position a its lexicographic mass $t^a H_{dj+a}$, where H with a coordinate subscript denotes the entire tuple. The paired totals coincide. Read the first block forward and the second backward, skipping zero masses. Match the lexicographically smaller remaining mass against the larger and subtract from both, advancing each exhausted position. At least one position disappears per step, and equality of totals ensures both lists finish together. For a match of mass u at positions a,b in the two blocks use the column with entries $t^{-a},t^{-b}$ there, clearing denominators and rescaling coefficient u inversely. Its projection is a multiple of the corresponding symmetric pair. All coefficients are lexicographically positive. Opposite read orders ensure no crossing inside this pair, and different pairs cannot cross because reflection chords in the block circle do not cross. The columns are independent as the first edge used has an endpoint absent from all later edges, and this holds recursively. Thus $B\operatorname{span}(P)\subseteq S$, proving the claim.

## 3. Remaining gap [assessment]

Theorem 2 protects the final *offset* δ against changes in earlier coefficients only for the surviving primes. Theorem 1 requires strictly positive columns for **all** levels with simultaneous safety for **every** prime. Enlarging P to represent δ can erase separation. Even at n=2, H=(1,1) and δ=(1,−1), the symmetric column (1,1) escapes δ modulo the period space, but adjoining both unit columns allows (2,2) with every coefficient positive. Choosing only the first unit column instead works there. In larger dimensions several primes can demand different choices.

The exact open test here is whether some n and some lexicographically nonnegative primitive flag as in §1 admit no safe admissible P. A yes gives a non-CF regular slice and thus implies Q is not CF. The reverse implication is unknown. A no would settle the fixed-count conjecture positively and leave the unbounded count question. No counterexample to the fixed-count conjecture is claimed.
