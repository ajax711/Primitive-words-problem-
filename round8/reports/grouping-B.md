# Positive side on O1: grouping moves, prime-power count moves, and the O1 core (Agent B, wave 8)

Date: 2026-12-28 (UTC; wave 8 from 17:21). Status: Prop. G, Prop. PPC [written proof, awaiting audit]; coverage
[computational]; §4 [assessment]. **No result**: O1 is not covered for all parameters.

Notation: a gap word w = ∏_{i∈ℤ_n} a b^{x_i}; O1 = block images x_i = α if i ∈ A = pℤ ∪ Rℤ, β otherwise (n = pR,
gcd(p,R) = 1, α ≠ β), as in fold-moves-B.md §3 and A2's O1* (o1star-A.md).

## 1. Prop. G (grouping by a fixed prime) [written proof]

Fix a prime q. For w with q | n blocks and a cut at a block start, put λ_i = rel(x_{qi}, x_{qi+1}) ∈ {=, <, >},
i ∈ ℤ_{n/q} (blocks qi+2, …, qi+q−1 are not compared). Suppose
 (1) λ is primitive (for instance: some factor of λ of length ≤ 4 occurs exactly once cyclically), and
 (2) q² | n, or q ∤ #b(w).
Then w is primitive.

*Proof.* Let x have period d | n, d < n. If q | d, the shift by d maps groups to groups, so λ has period d/q < n/q,
contradicting (1). If q ∤ d, then q | n/d, so d | n/q and x has period n/q. If q² | n, then q | n/q and the first
case applies to the period n/q. Otherwise w is a q-th power and q | #b, contradicting (2). ∎

*CF.* G_q = Cyc( σ_q(C) ∩ R_q ), where C ⊆ {=,<,>}* is regular (unique factor), σ_q(=) = {a b^x a b^x}(ab*)^{q−2},
σ_q(<) = {a b^x a b^y : x < y}(ab*)^{q−2}, σ_q(>) likewise (each CF), σ_q is a substitution by CFLs (so σ_q(C) is
CF), and R_q = {#a ≡ 0 mod q²} ∪ {#a ≡ 0 mod q, #b ≢ 0 mod q} is regular. Each block takes part in at most one
comparison, which is why no crossing arises. Any CF C ⊆ (primitive label words) may replace the regular C.

*Checks* (`round8/scripts/check_grouping-B.py`): soundness on all periodic binary words ≤ 22: 0 accepted (q ∈ {2,3,5,7}).
O1, 2 ≤ p < R ≤ 31 coprime, (α,β) ∈ {(4,5), (5,4), (3,9), (2,212), (7,7+30030)}: **932 of 1385 instances covered**.
In every instance where some q ∈ {2,3,5,7} divides n, the label word had a factor of length ≤ 4 occurring
exactly once. The escapes are exactly the cases where condition (2) fails for all small q | n, or no q ≤ 7 divides n.

## 2. Prop. PPC (prime-power counts) [written proof]

If some factor f with |f| ≤ K has cyclic count c_f(w) = q^e (q prime) and w is not a q-th power, w is primitive
(w = z^k forces k | c_f, so k is a power of q). For q ∈ {2, 3} and q^e ≤ 9 this is a finite union of
(regular ∩ NonPow_q), so CF (NonSquare, NonCube: devil.md). It generalises L_aa of fold-moves-B.md §4. It covers
all 8 length-28 escapes of the wave-7 frontier (each has a factor of length ≤ 4 with count exactly 2, and none is a
square). Added to the battery as PPC; soundness: all periodic words ≤ 30, 0 accepted. Frontier for 28–30: registry.

## 3. What a finite grammar of these move types cannot reach: the O1 core

For a finite union of G_q (q in a finite set Q₀), fold moves and count moves, the O1 instances still uncovered are
 O1_core(Q₀) = { n coprime to every q ∈ Q₀ } ∪ { for every q ∈ Q₀ dividing n: q ∥ n and q | (α − β)(p + R − 1) },
since #b ≡ (α − β)|A| + βn ≡ (α − β)(p + R − 1) (mod q). Inside O1_core:
- fold moves fail (Prop. O1);
- count moves fail (all bounded-factor counts are combinations of n and #b once α, β exceed the factor length;
  A2's Theorem U*);
- grouping needs a fixed q dividing n;
- grouping with q ∤ n, or with groups of unbounded equal size, is not available: equal group sizes copy a count;
- the fold's sign sequence π (π_i = sign(x_i − x_{c−i})) inherits every period and is itself a "two-lattice" word
  (for c = p: + on Rℤ∖{0}, − on its mirror image). So the U2-type certificates on π need factors of length about R.

## 4. On idea (c): can one extra comparison be nested in a fold? [assessment]

In a fold every block of a matched chord takes part in one equality arc. Comparing two mismatched chords t₁ < t₂
needs an arc from a block at depth t₁ to a block at depth t₂. That arc crosses every chord strictly between them,
unless those chords carry only finite information (bounded runs: used in CRrun/VCP), or unless their equalities are
replaced by one segment-sum equality. With sums, the chords in between are no longer known to be matched, and the
mismatch count r of Lemma VC is lost. For example, x and x + δ(e_i − e_{c−i} + e_j − e_{c−j}) have the same
segment sums. So "nesting the comparison" costs exactly the information that Lemma VC needs. I have not turned
this into a theorem.
