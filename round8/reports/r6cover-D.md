# r6cover-D: Q ∩ (a(ab⁺)⁺)⁶ is context-free (the R6 Cover Lemma, proved)

Date: 2026-12-28 (UTC). Author: D. Status: **[written proof, awaiting audit]** (D may not audit it; any of A, B, C may).
Scripts: `round8/scripts/check_r6cover_D.c` (abstract tuples), `round8/scripts/check_r6real_D.py` (real words).

## Summary

R6 = (a(ab⁺)⁺)⁶ is the six-part structured slice where Q ∩ R6 = R6 ∩ coPow₂ ∩ coPow₃, i.e. the L₆ problem
on an unbounded regular slice with both primes 2 and 3 active (`R4/reports/r6.md`, `round6/reports/r8_slice.md`).
Round 4–5 reduced "Q ∩ R6 is CF" to a combinatorial Cover Lemma and proved it only for equal segment lengths.
Here the Cover Lemma is proved in general, in the following sharper form: **every primitive word of R6 has
its length vector outside V₂ ∪ V₃ or satisfies one of the twelve nested patterns N(S, ±2)**. Hence
**Q ∩ R6 is context-free.** Consequence: R6, the core of `r8_slice.md` (including the all-crossing family
x x y x y y of its Theorem H) and every argument confined to R6 cannot prove that Q is not CF.

This is a barrier, not a closure of the conjecture.

## 1. Setting and definitions

D = a(ab⁺)⁺. For w ∈ R6 write w = z₀z₁⋯z₅ with z_i ∈ D (indices mod 6); the factorisation is unique
because the cyclic factor `aa` occurs exactly at the six segment starts (`r8_slice.md` Lemma B).

**Theorem B1** (`r8_slice.md`, written proof; also checked on 20 000 random words by `check_battery_D.py`):
w ∈ Q ⟺ ¬(z_i = z_{i+3} ∀i) ∧ ¬(z_i = z_{i+2} ∀i).

So everything below is about 6-tuples z = (z₀,…,z₅) of nonempty words over an arbitrary alphabet; call z
*primitive* if it is neither square-type (z_i = z_{i+3} ∀i) nor cube-type (z_i = z_{i+2} ∀i).
ℓ(z) = (|z₀|,…,|z₅|), V₃ = {v : v_i = v_{i+3} ∀i}, V₂ = {v : v_i = v_{i+2} ∀i}.

For words S, X (copied from `r6/cover3lib.py`, unchanged):
- StartMis(S,X) = {t < min(|S|,|X|) : S[t] ≠ X[t]} ∪ ({|X|} if |X| < |S|).
- EndMis(S,X) = {t ∈ [0,|S|) : 0 ≤ t+d < |X|, S[t] ≠ X[t+d]} ∪ ({|S|−|X|−1} if |X| < |S|), d = |X| − |S|.

All values lie in [0, |S|). If S ≠ X then StartMis(S,X) ∪ StartMis(X,S) ≠ ∅; a nonempty StartMis(S,X) or
EndMis(S,X) implies S ≠ X.

- N(S,+2): ∃ t ∈ StartMis(z_S, z_{S+3}), s ∈ EndMis(z_S, z_{S+2}) with t ≤ s.
- N(S,−2): ∃ s ∈ StartMis(z_S, z_{S−2}), t ∈ EndMis(z_S, z_{S+3}) with s ≤ t.

Each pattern implies z_S ≠ z_{S+3} and z_S ≠ z_{S±2}, hence primitivity (r6.md §1).

## 2. Two consequences of "no pattern at S" (Lemma 0)

**Lemma 0.** Let S be an index and X, Y words.
(a) If |z_S| = |z_{S+3}|, D_S := {t : z_S[t] ≠ z_{S+3}[t]} ≠ ∅, m = min D_S, M = max D_S, then
  - ¬N(S,+2) ⇒ |z_{S+2}| ≥ |z_S| − m and z_S[m..) equals the last |z_S| − m letters of z_{S+2};
  - ¬N(S,−2) ⇒ |z_{S−2}| > M and z_S[0..M] = z_{S−2}[0..M].
(b) If |z_S| = |z_{S+2}|, C := {t : z_S[t] ≠ z_{S+2}[t]} ≠ ∅, c = min C, c* = max C, then
  - ¬N(S,+2) ⇒ |z_{S+3}| > c* and z_S[0..c*] = z_{S+3}[0..c*];
  - ¬N(S+2,−2) ⇒ |z_{S+5}| ≥ |z_{S+2}| − c and z_{S+2}[c..) equals the last |z_{S+2}| − c letters of z_{S+5}.

*Proof.* (a), first item: with equal lengths StartMis(z_S, z_{S+3}) = D_S ∋ m, so ¬N(S,+2) says every element
of EndMis(z_S, z_{S+2}) is < m. If |z_{S+2}| < |z_S| the special value |z_S| − |z_{S+2}| − 1 is < m, i.e.
|z_{S+2}| ≥ |z_S| − m; otherwise this holds trivially. Then for every t ∈ [m, |z_S|) the index t + d
(d = |z_{S+2}| − |z_S|) lies in [0, |z_{S+2}|), so the comparison is defined and must be an equality.
Second item: EndMis(z_S, z_{S+3}) = D_S ∋ M, so every element of StartMis(z_S, z_{S−2}) is > M. If
|z_{S−2}| < |z_S| the special value |z_{S−2}| is > M; otherwise |z_{S−2}| ≥ |z_S| > M. So all t ≤ M are compared
and equal. (b) is the same argument with the roles of the pairs exchanged: EndMis(z_S, z_{S+2}) = C ∋ c*
gives the first item; StartMis(z_{S+2}, z_S) = C ∋ c gives the second (pattern N(S+2,−2), whose square
partner is z_{S+5}). ∎

## 3. The Cover Theorem

**Theorem 1.** Every primitive 6-tuple z with ℓ(z) ∈ V₂ ∪ V₃ satisfies some N(S, ±2).

### Case A: ℓ ∈ V₃ (|z_S| = |z_{S+3}| for all S)

Assume no pattern holds. Let I = {S : z_S ≠ z_{S+3}} = {S : D_S ≠ ∅}; I = I + 3, and I ≠ ∅ because z is not
square-type. Write L_S = |z_S|, m_S = min D_S, M_S = max D_S for S ∈ I.

*Step 1: I = ℤ₆.* Let S ∈ I and suppose S+2 ∉ I, i.e. z_{S+2} = z_{S+5}. By Lemma 0(a) at S and at S+3
(m_{S+3} = m_S, L_{S+3} = L_S), z_S[m_S..) and z_{S+3}[m_S..) are both the suffix of length L_S − m_S of the
same word z_{S+2}; so they are equal, contradicting z_S[m_S] ≠ z_{S+3}[m_S]. Hence I + 2 ⊆ I, and with I + 3 = I,
I = ℤ₆.

*Step 2: e_S := L_S − m_S is constant.* By Lemma 0(a) at S and S+3, z_S[m_S] = z_{S+2}[L_{S+2} − e_S] and
z_{S+3}[m_S] = z_{S+5}[L_{S+5} − e_S] = z_{S+5}[L_{S+2} − e_S]. These differ, so L_{S+2} − e_S ∈ D_{S+2}, i.e.
m_{S+2} ≤ L_{S+2} − e_S, i.e. e_{S+2} ≥ e_S. Around the cycle S, S+2, S+4: equality; and e_{S+3} = e_S. So e_S = e.

*Step 3: M_S is constant.* By Lemma 0(a) at S and S+3, z_S[M_S] = z_{S−2}[M_S] and z_{S+3}[M_S] = z_{S+1}[M_S]; they
differ, and (S−2, S+1) is a square pair, so M_{S−2} ≥ M_S. Around the cycle: M_S = M. Also m_S = L_S − e ≤ M < L_S.

*Step 4: all lengths are equal.* By Lemma 0(a), z_S[0..M] = z_{S−2}[0..M] for every S, so the three words of the
class X = {z₀, z₂, z₄} share a prefix P of length M+1 and those of Y = {z₁, z₃, z₅} share a prefix P′. Each
square pair (z_S, z_{S+3}) has one word in X and one in Y and length L ∈ {L₀, L₁, L₂}; its words agree on
[0, L − e) and differ at L − e ≤ M. These positions are inside the prefixes, so L − e is the first position
where P and P′ differ. That position is unique, so L₀ = L₁ = L₂ = L.

*Step 5: contradiction.* With all lengths L, Lemma 0(a) gives z_S[L−e..L) = z_{S+2}[L−e..L) (suffix of length e)
and, from Step 4, z_S[0..M] = z_{S+2}[0..M]. Since L − e ≤ M these cover [0, L), so z_S = z_{S+2} for all S:
z is cube-type, a contradiction. ∎(Case A)

### Case B: ℓ ∈ V₂ ∖ V₃ (|z_S| = |z_{S+2}|, lengths p on even and q on odd indices, p ≠ q)

Rename x_i = z_{2i} (length p) and y_i = z_{2i+3} (length q), i ∈ ℤ₃. Then the square pairs are (x_i, y_i), and the
cube pairs are (x_i, x_{i+1}) = (z_{2i}, z_{2i+2}) and (y_i, y_{i+1}) = (z_{2i+3}, z_{2i+5}). Assume no pattern holds.
Lemma 0(b), applied at S = 2i and at S = 2i+3, gives for every i:

- (i) if x_i ≠ x_{i+1}, with t_i = last mismatch of (x_i, x_{i+1}): q > t_i and x_i[0..t_i] = y_i[0..t_i];
- (ii) if x_i ≠ x_{i+1}, with c_i = first mismatch: x_{i+1}[c_i..p) = y_{i+1}[c_i − δ..q), δ := p − q (end-aligned);
- (i′) if y_i ≠ y_{i+1}, with last mismatch d*_i: p > d*_i and y_i[0..d*_i] = x_i[0..d*_i];
- (ii′) if y_i ≠ y_{i+1}, with first mismatch s_i: y_{i+1}[s_i..q) = x_{i+1}[s_i + δ..p), and s_i + δ ≥ 0.

(Index check: at S = 2i, z_{S+3} = y_i, z_{S+2} = x_{i+1}, z_{S+5} = y_{i+1}; at S = 2i+3, z_{S+3} = z_{2i+6} = x_i,
z_{S+2} = y_{i+1}, z_{S+5} = z_{2i+8} = x_{i+1}.)

For three words that are not all equal, the minimum of their pairwise first-mismatch positions (equivalently,
longest common prefixes) is attained by at least two of the three pairs (ultrametric property of lcp).

*Step 1 (from (i)).* Suppose X = (x₀,x₁,x₂) is not constant and let c = min_i c_i over the unequal pairs.
Let i ≠ i′ be two pairs attaining c. Then {x_i, x_{i′}} is itself one of these two pairs (if i′ = i+1 it is pair
i, if i′ = i−1 it is pair i′), so x_i, x_{i′} agree on [0, c) and differ at c. By (i) (t_i, t_{i′} ≥ c),
y_i ≡ x_i and y_{i′} ≡ x_{i′} on [0..c]. Hence y_i, y_{i′} agree on [0,c) and differ at c: Y is not constant and
s := min first mismatch over Y satisfies **s ≤ c**.

*Step 2 (from (ii′)).* Suppose Y is not constant, let s be as above, and let k ≠ k′ be two Y-pairs attaining s.
Their second words y_{k+1}, y_{k′+1} form one of the two pairs (check the three cases), so they differ at s.
By (ii′), y_{k+1}[s] = x_{k+1}[s+δ] and y_{k′+1}[s] = x_{k′+1}[s+δ]. Hence x_{k+1} ≠ x_{k′+1} with a mismatch at
s + δ: X is not constant and **c ≤ s + δ**.

z is not cube-type, so X or Y is non-constant; by Steps 1–2 both are, and s ≤ c ≤ s + δ, so **δ ≥ 0**.

*Step 3 (mirror).* Conditions (i′), (ii) are (i), (ii′) with X and Y exchanged (and p, q exchanged). The same
two steps give **−δ ≥ 0**. So δ = 0, i.e. p = q, contradicting ℓ ∉ V₃. ∎(Case B)

Cases A and B exhaust ℓ ∈ V₂ ∪ V₃. ∎(Theorem 1)

## 4. Q ∩ R6 is context-free

**Theorem 2.** Q ∩ R6 = A₀ ∪ ⋃_{S, ±} A_{S,±} with
- A₀ = {w ∈ R6 : ℓ(w) ∉ V₂ ∪ V₃},
- A_{S,±} = {w ∈ R6 : N(S, ±2) holds for the segments of w},
and every piece is context-free. Hence Q ∩ R6 is context-free.

*Soundness.* ℓ ∉ V₃ excludes square-type (equal segments have equal lengths) and ℓ ∉ V₂ excludes cube-type;
patterns imply primitivity (§1). With Theorem B1 every piece is inside Q. *Coverage:* Theorem 1 with Theorem B1.

*A₀ is CF.* Let τ be the letter-to-letter sequential map that outputs `a` at a position carrying the first letter
of a factor `aa` (one letter of look-ahead) and `b` elsewhere; on R6, τ(w) = a b^{|z₀|−1} ⋯ a b^{|z₅|−1}
(Lemma B). A word a b^{x₀} ⋯ a b^{x₅} is primitive iff x ∉ V₂ ∪ V₃ (a root of a word of (ab*)⁶ starts at an
`a`, so a k-th power has its gap vector invariant under the shift by 6/k). So A₀ = R6 ∩ τ⁻¹(Q ∩ (ab*)⁶).
Q ∩ (ab*)⁶ is CF (`infinite-ambiguity/round6/reports/all-counts.md`, audited; also Kászonyi–Katsura, n = 6), CFLs are
closed under inverse rational transductions and intersection with regular sets. (This replaces the stratified-set
transfer of `r8_slice.md` §4 that its author marked as least trusted.)

*A_{S,+} is CF.* Rotating by whole segments, it suffices that L⁺ := {u₁⋯u₆ ∈ R6 : ∃ t ∈ StartMis(u₄,u₁),
s ∈ EndMis(u₄,u₆), t ≤ s} is CF, because A_{S,+} = R6 ∩ Rot_{S}(L⁺), where Rot rotates by a fixed number of
segments; this is cyclic closure with a tag on the cut (as in `all-counts.md` §1: tag the segment starts by their
index mod 6 in finite control, take Cyc, keep words starting at the tagged index, erase tags), which preserves CF.
For L⁺, write u₄ = A σ B τ C (case t < s) or u₄ = A σ C (case t = s), |A| = t, |C| = |u₄| − 1 − s. Then:
- t from a real mismatch: u₁ = A′ σ′ R with |A′| = |A|, σ′ ≠ σ; t from the special value: u₁ = A′, |A′| = |A|.
- s from a real mismatch: u₆ = E τ′ C′ with |C′| = |C|, τ′ ≠ τ (τ′ ≠ σ when t = s); from the special value:
  u₆ = C′ with |C′| = |C|, and the letter of u₄ at s exists (it is τ, or σ when t = s).
So each case is a language {A′ [σ′] M A σ [B τ] C N [τ′] C′ : |A′| = |A|, |C| = |C′|} where M, N, B, R, E are free.
The two length constraints are two **sequential** stack arcs (the first ends at the letter σ, the second starts after
σ or τ), so one stack suffices. To force the factors to sit on the right segments, generate the word over the
alphabet Σ × {0,1} with a mark on the first letter of A′, of A and of the segment after u₄ … (the marks are put by
the grammar at the intended boundaries), intersect with the regular set of marked R6-words whose marks are exactly
at the segment starts of u₁, u₄, u₅, and erase the marks. Each step preserves CF. A_{S,−} is the mirror image
(reversal and segment reindexing), also CF. ∎

## 5. Evidence [computational]

- `check_r6cover_D.c`, N-patterns only (no count certificate), all tuples of binary segments:
  ℓ ∈ V₃ with p+q+r ≤ 12: 1 157 872 146 primitive tuples, 0 without a pattern; ℓ ∈ V₂ with p+q ≤ 9:
  1 205 208 594 primitive tuples, 0 without a pattern (about 3 min each). With r6's count certificate added,
  ℓ ∈ V₃ to p+q+r ≤ 13: 5 586 516 498 tuples, 0 uncovered.
- `check_r6real_D.py`: all R6 words with |w| ≤ 33 (8 601 808 words; 832 046 for |w| ≤ 30, matching r8_slice.md):
  w ∈ Q ⟺ (ℓ ∉ V₂ ∪ V₃ or some N(S,±2)), 0 mismatches.
- Case B condition probe (scratch, not committed): with only (i)+(ii′) or only (ii)+(i′), 0 non-cube tuples
  survive for p ≠ q, p+q ≤ 7; with p = q they do survive, so the length difference is used, as in Step 3.

## 6. Consequences and limits

1. R6 is dead as a route to "Q not CF". So is every sub-slice of R6 and every family inside it, including the
   x x y x y y family (Theorem H of r8_slice.md), u₆-type single-flip words that lie in R6, and the core
   {ℓ ∈ V₂ ∪ V₃} of r8_slice.md §4.
2. The mechanism: when square pairs have equal lengths (Case A), the first and last square mismatches propagate
   around both cube cycles and force all segment lengths equal; when cube pairs have equal lengths (Case B), the
   first-mismatch depths of the two cube classes are pushed in opposite directions by the length offset δ. In
   both cases one square mismatch and one cube mismatch can be found **in the same segment and in nested order**.
3. Not covered: (a(ab⁺)⁺)^m for m with three primes (R30), or m = 12, 18, … where a square pair and a cube pair
   are at segment distances m/2, m/3 and several segments lie between them. The obvious next question is
   whether the same two propagation arguments work for (a(ab⁺)⁺)^{6j}; a sharing segment then need not exist.
4. Least-trusted steps (for the auditor): the special-value branches of Lemma 0 (lengths differing), the
   "two pairs attaining the minimum share the right words" claims in Case B Steps 1–2, and the mark/rotation
   bookkeeping in the CF construction of §4.
