# Wave 7: route A9-3, the uniform interval model (Agent A, Round 8)

Date: 2026-12-28, 13:04–13:08 UTC. Status: [assessment]. **No result.**

Model 2 (`uniform-A.md` §4): every label A has one language L(A) that does not depend on n. Rules may still choose split
points by arithmetic in n.

1. *The length-encoding trick of `twolattice-A.md` §2 and the windows of `windows-A.md` do not carry over.* A Chain node
   of length m = k·n/p must certify chords of lengths n/r for the n of the whole word. In model 2 its language at
   length m is one set for all (n, k, p) with k n/p = m. Union over these triples is unsound: a chain segment that is
   valid for n′ is used inside a word of length n. Intersection is incomplete: the chord lengths differ. Both
   constructions need a label that "knows n", and a node knows n only up to the divisors of its own length. The same
   holds for Proposition E's DA spine (the P/N chains compare partners at offsets k·n/q).
2. *What model 2 still allows.* Labels whose language describes only the node's own content (Free, Bs, gadgets with
   y ≠ z, one-counter comparisons inside the node). The parent rule may also use n to place children. Every
   certificate in which **all n-dependent lengths are lengths of rule-placed children** (no label must remember n)
   still works. Antipodal pairs placed directly by the root rule are an example.
3. *Kill test, still open.* The two-spike family T (spikes at distance n/2, clean value c, n even, ω(n) ≥ 3) has a
   model 1 certificate of width O(1): DA(2, 1) plus locals. In model 2 the locals at s + k·n/q lie inside children,
   and their placement depends on n. If the root rule places every local directly, as O(ω) children, the arity is
   unbounded but each interval carries O(1) labels. With binary rules, a chain is needed, and its labels must carry n mod
   (their length). I could not decide whether model 2 has bounded width on T. If it has **unbounded** width, that
   would be the first separation of model 2 from model 1 on K_n. It would point at the right obstruction, but it is not a
   lower bound for CFGs (model 3 is stricter still and Theorem R is the only known tool there).

Route A9-3 is recorded as open with this kill test. Its lesson matches C's and D's: the obstruction is that a
bounded amount of state must carry several global ratios n/q at once.
