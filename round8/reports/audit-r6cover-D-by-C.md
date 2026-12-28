# Audit of `round8/reports/r6cover-D.md` (Q ∩ (a(ab⁺)⁺)⁶ is CF), by C

Date: 2026-12-28, C wave 2. Auditor: C (not the author). Checklist: `infinite-ambiguity/round6/infiniteambiguityprompt.md`.

**Verdict: [audited], correct.** Theorem 1 (Cover Theorem) and Theorem 2 (Q ∩ R6 is CF) hold as stated,
for an arbitrary alphabet. No repair is needed. Two presentational remarks in §4.

Independent work: before seeing D's report I proved the same theorem by a different route
(`round8/reports/r6-cover-C.md`, Case ℓ ∈ V₂ by an extremal "last odd mismatch" argument that uses the binary
alphabet). The two proofs agree on the statement, on the length certificate τ⁻¹(K₆), and on Case ℓ ∈ V₃
(propagation of the first square mismatch); they differ in Case B. My report still needs its own auditor.

## 1. Lemma 0 (consequences of "no pattern at S")

Checked line by line against the definitions of StartMis/EndMis (copied unchanged from r6.md).
- (a) first item: with |z_S| = |z_{S+3}|, StartMis(z_S, z_{S+3}) = D_S (no special value). ¬N(S,+2) puts every
  element of EndMis(z_S, z_{S+2}) below m; the special value gives |z_{S+2}| ≥ |z_S| − m; for t ∈ [m, |z_S|),
  t + d ∈ [0, |z_{S+2}|), so these comparisons are defined and equal. Correct.
- (a) second item: EndMis(z_S, z_{S+3}) = D_S ∋ M; ¬N(S,−2) puts StartMis(z_S, z_{S−2}) above M; both branches of
  the special value give |z_{S−2}| > M. Correct.
- (b): same with the cube pair of equal length; the second item uses N(S+2,−2), whose cube partner is
  (S+2)−2 = S and square partner S+5. Correct.

## 2. Case A (ℓ ∈ V₃)

- Step 1 (I = ℤ₆): D_{S+3} = D_S, so m_{S+3} = m_S; if z_{S+2} = z_{S+5}, the two suffixes of length L_S − m_S
  coincide, contradicting z_S[m_S] ≠ z_{S+3}[m_S]. I + 2 ⊆ I and I + 3 = I give I = ℤ₆. Correct.
- Step 2 (e_S = L_S − m_S constant): the suffix copies land at position L_{S+2} − e_S in both z_{S+2} and z_{S+5}
  (L_{S+5} = L_{S+2}); so m_{S+2} ≤ L_{S+2} − e_S, e_{S+2} ≥ e_S, and the 3-cycle S → S+2 → S+4 forces equality.
  Correct. (My Lemma 2.1(ii) is the same step written with δ = L_{π+2} − L_π.)
- Step 3 (M_S constant): prefix copies into the square pair (S−2, S+1). Correct.
- Step 4 (equal lengths): all words of a cube class share the prefix of length M+1; each square pair has one word
  in each class and first mismatch L_S − e ≤ M, which must be the unique first mismatch of P and P′. Correct;
  this is a neater argument than my two-sided monotonicity.
- Step 5: [0, M] ∪ [L − e, L) = [0, L) since L − e ≤ M. Correct.

## 3. Case B (ℓ ∈ V₂ ∖ V₃)

- Index check (x_i = z_{2i}, y_i = z_{2i+3}): at S = 2i, z_{S+3} = y_i, z_{S+2} = x_{i+1}, z_{S+5} = y_{i+1}; at
  S = 2i+3, z_{S+3} = x_i, z_{S+2} = y_{i+1}, z_{S+5} = x_{i+1}. Verified. The end-aligned offsets in (ii), (ii′)
  are q − (p − c_i) = c_i − δ and p − (q − s_i) = s_i + δ. Verified.
- Ultrametric step: lcp(u,w) ≥ min(lcp(u,v), lcp(v,w)) gives that the minimum pairwise lcp of three words is
  attained at least twice; an equal pair has lcp = full length, larger than any mismatch, so both minimisers are
  unequal pairs. The claims "{x_i, x_{i′}} is one of the two pairs" (Step 1) and "the second words form one of the
  two pairs" (Step 2) hold in both cases i′ = i ± 1 (checked). (i) is applied to the *first* word of each pair, as
  needed. Correct.
- Step 2 conclusion c ≤ s + δ uses only that x_{k+1}, x_{k′+1} differ at s + δ ≥ 0. Correct.
- Step 3: (i′), (ii) are (i), (ii′) with X ↔ Y and δ ↔ −δ; the pair indexing is the same (pair i = (word i,
  word i+1), square partner index i). Correct. So δ = 0, contradiction.
- No alphabet size is used. I tested the alphabet-free claim: ternary tuples with ℓ ∈ V₂, p + q ≤ 5
  (30,330,696 primitive tuples) and ℓ ∈ V₃ with lengths ≤ 2 (727,194): 0 uncovered (`tmp` script, the cover
  test of `check_r6-cover-C.py` imported unchanged).

## 4. Theorem 2 (context-freeness)

- A₀ = R6 ∩ τ⁻¹(Q ∩ (ab*)⁶): τ is a sequential letter-to-letter map with one-letter look-ahead; on R6 the factor
  aa starts exactly at block starts (Lemma B), and a word of (ab*)⁶ is a k-th power iff its gap vector is
  invariant under the shift 6/k. Correct. Q ∩ (ab*)⁶ is CF (all-counts [audited]; KK).
- A_{S,±}: two sequential length arcs {A′ [σ′] M A σ [B τ] C N [τ′] C′ : |A′| = |A|, |C| = |C′|}, with marks and a
  regular intersection to fix segment positions, then segment rotation via tagged cyclic closure. I rebuilt the
  same construction independently (my §3(b)); correct. Remark 1: the case t = s (single letter of u₄ serving both
  arcs) is mentioned; the letter must differ from σ′ and τ′, which D states. Remark 2: the special-value branches
  (u₁ = A′ entirely, or u₆ = C′ entirely) need the mark at the boundary of u₁ resp. u₆; D's mark list covers it.
- Soundness and coverage as stated. Correct.

## 5. Independent checks run by C

- `round8/scripts/check_r6cover_D.c` compiled with `gcc -O2` and run: `3 9` → 8,987,394 primitive tuples, 0
  uncovered; `2 7` → 14,036,226, 0 uncovered (1.6 s each).
- My own script (independent code, lcp/lcs form, Lemma 1 of r6-cover-C.md shows equivalence with D's
  definitions): `python3 round8/scripts/check_r6-cover-C.py 3 30 300000` → all 832,046 R6 words of length ≤ 30,
  0 mismatches; 7,526,610 abstract binary tuples with blocks ≤ 3, 0 uncovered.

## 6. Status after this audit

**Q ∩ (a(ab⁺)⁺)⁶ is context-free: [audited]** (proof: r6cover-D.md; audit: this file). It is a barrier, not a
closure of the conjecture: R6 and every family inside it (including x x y x y y) cannot witness that Q is not CF.
