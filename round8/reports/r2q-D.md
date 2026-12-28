# r2q-D: Q ∩ (a(ab⁺)⁺)^{2q} is context-free for every odd prime q

Date: 2026-12-28 (UTC). Author: D. Status: **[written proof, awaiting audit]** (auditor must not be D).
Builds on `r6cover-D.md` ([audited] by C), which is the case q = 3. Scripts: `round8/scripts/check_r2q_random_D.c`,
`round8/scripts/check_r2q_exhaustive_D.c`.

**Theorem.** For every odd prime q, Q ∩ R_{2q} is context-free, where R_{2q} = (a(ab⁺)⁺)^{2q}.

So the barrier of R6 extends to the infinite family of two-prime marked slices with 2q segments. (Evidence that the
same holds for m = pq with p, q odd and for m = 12: `rm-chords-D.md`.)

## 1. Setting

m = 2q. For w = z₀⋯z_{m−1} ∈ R_{2q} (segments located by the cyclic `aa`, exactly m of them), w is a k-th power only
for k | m, k ∈ {2, q, 2q}, and the power shift permutes segment starts. Hence (as Theorem B1 of `r8_slice.md`)
w ∈ Q ⟺ the tuple is neither *square-type* (z_S = z_{S+q} ∀S) nor *q-type* (z_S = z_{S+2} ∀S).

Patterns (StartMis, EndMis as in `r6cover-D.md` §1):
- N(S,+2): ∃ t ∈ StartMis(z_S, z_{S+q}), s ∈ EndMis(z_S, z_{S+2}), t ≤ s;
- N(S,−2): ∃ s ∈ StartMis(z_S, z_{S−2}), t ∈ EndMis(z_S, z_{S+q}), s ≤ t.
Each implies z_S ≠ z_{S+q} and z_S ≠ z_{S±2}, hence primitivity. In the segment rotation starting at z_{S+q}
(resp. z_{S−2}) the start-aligned partner comes before z_S and the end-aligned partner after it (q ≥ 3), so the two
arcs are sequential and each pattern language is CF exactly as in `r6cover-D.md` §4.

Lemma 0 of `r6cover-D.md` holds verbatim with S+3 replaced by S+q and S+5 by S+q+2 (its proof uses only the
definitions).

## 2. Cover Theorem

**Theorem 1′.** Every primitive tuple of nonempty binary words z₀, …, z_{2q−1} whose length vector ℓ satisfies
ℓ_S = ℓ_{S+q} ∀S (case A) or ℓ_S = ℓ_{S+2} ∀S (case B) satisfies some N(S, ±2).

**Case A** (|z_S| = |z_{S+q}|). Assume no pattern holds. The proof of `r6cover-D.md` Case A goes through with these
replacements:
- Step 1: I = {S : z_S ≠ z_{S+q}} satisfies I + q = I, and I + 2 ⊆ I by the same suffix argument (if z_{S+2} = z_{S+q+2},
  then z_S[m_S..) and z_{S+q}[m_S..) are equal suffixes of the same word). Since 2 and q generate ℤ_{2q}, I = ℤ_{2q}.
- Step 2: z_S[m_S] = z_{S+2}[L_{S+2} − e_S] and z_{S+q}[m_S] = z_{S+q+2}[L_{S+q+2} − e_S], L_{S+q+2} = L_{S+2}; so the
  square pair (S+2, S+q+2) differs at L_{S+2} − e_S and e_{S+2} ≥ e_S. Around the q-cycle S, S+2, … equality; with
  e_{S+q} = e_S, e is constant.
- Step 3: the prefix copies go into the square pair (S−2, S+q−2), so M_{S−2} ≥ M_S and M is constant.
- Step 4: the classes X (even indices) and Y (odd indices) are the orbits of +2; q is odd, so every square pair has
  one word in each class. All words of X share the prefix P of length M+1, all of Y the prefix P′; every square pair of
  length L has its first mismatch at L − e ≤ M, which is then the first mismatch of P and P′; so all lengths are equal.
- Step 5: z_S and z_{S+2} agree on [L − e, L) and on [0, M], which cover [0, L): the tuple is q-type. Contradiction.

**Case B** (|z_S| = |z_{S+2}|, and not case A, so the even and odd lengths p_X ≠ p_Y). Put x_i = z_{2i},
y_i = z_{2i+q} (i ∈ ℤ_q), δ = p_X − p_Y. Square pairs are (x_i, y_i), q-pairs are (x_i, x_{i+1}) and (y_i, y_{i+1}).
Lemma 0(b) gives, exactly as in `r6cover-D.md` Case B, conditions (i), (ii), (i′), (ii′) (indices: at S = 2i,
z_{S+q} = y_i, z_{S+2} = x_{i+1}, z_{S+q+2} = y_{i+1}; at S = 2i+q, z_{S+q} = z_{2i+2q} = x_i, z_{S+2} = y_{i+1},
z_{S+q+2} = z_{2i+2} = x_{i+1}).

For a cyclic sequence of words of equal length, all consecutive pairs with lcp ≥ c imply that all words agree on [0, c)
(lcp is an ultrametric). Unlike q = 3, two words of the cycle need not be consecutive, so Steps 1–2 use a column
argument, which needs the binary alphabet:

*Step 1 (from (i)).* Let X be non-constant, c the least first-mismatch position over the unequal consecutive pairs of
X. All x_i agree on [0, c), and column c, (x_i[c])_i, is not constant. Let J = {i : x_i[c] ≠ x_{i+1}[c]}; it has at least
two elements (a binary cyclic sequence changes value an even, nonzero number of times). Let i ∈ J and i′ the next
element of J after i. Then x_{i+1}[c] = ⋯ = x_{i′}[c] ≠ x_i[c]. Both pairs i, i′ are unequal with last mismatch ≥ c, so
by (i), y_i ≡ x_i and y_{i′} ≡ x_{i′} on [0..c]. Hence y_i, y_{i′} agree on [0, c) and differ at c; along the cycle
from y_i to y_{i′} some consecutive pair has first mismatch ≤ c. So Y is non-constant and **s ≤ c**, where s is the least
first mismatch over the unequal consecutive pairs of Y.

*Step 2 (from (ii′)).* Let Y be non-constant, s as above, J_Y = {k : y_k[s] ≠ y_{k+1}[s]}, k ∈ J_Y and k′ the next
element. Then y_{k+1}[s] = y_{k′}[s] ≠ y_{k′+1}[s]. The pairs k, k′ are unequal with first mismatch exactly s (all y agree
on [0, s)), so (ii′) gives y_{k+1}[s] = x_{k+1}[s + δ] and y_{k′+1}[s] = x_{k′+1}[s + δ]. So x_{k+1}, x_{k′+1} differ at s + δ,
X is non-constant and **c ≤ s + δ**.

The tuple is not q-type, so X or Y is non-constant; by Steps 1–2 both are and δ ≥ 0. The shift of indices by q
exchanges x and y and maps the pattern family to itself, so the same argument gives −δ ≥ 0. Hence p_X = p_Y, a
contradiction. ∎

## 3. The theorem

Q ∩ R_{2q} = (R_{2q} ∩ τ⁻¹(Q ∩ (ab*)^{2q})) ∪ ⋃_{S,±} A_{S,±}, as in `r6cover-D.md` §4, with τ the `aa`-marking
transduction: if ℓ is neither q-shift nor 2-shift invariant, the length piece certifies primitivity (equal segments
have equal lengths); otherwise Theorem 1′ applies. Q ∩ (ab*)^{2q} is CF (`all-counts.md` [audited]; also
`OA/finite_stratified_run_slices.md`). Every piece is CF. ∎

## 4. Evidence [computational]

- `check_r2q_exhaustive_D.c 10 2`: all tuples for m = 10 with segments of length ≤ 2: 60 458 370 primitive, 0 without a
  pattern or the length certificate (1.4 s). `6 3`: 7 526 610, 0.
- `check_r2q_random_D.c` (structured random tuples, patterns N(S,±2) only): m = 6, 10, 14, 22, 26, between 0.7 and
  1.5 million primitive tuples each, 0 uncovered.

## 5. Least-trusted steps

The column argument in Case B (the "next element of J" choice and the use of the binary alphabet), and the
index bookkeeping of (i′), (ii′) for S = 2i + q (z_{S+q} = z_{2i+2q} = x_i).
