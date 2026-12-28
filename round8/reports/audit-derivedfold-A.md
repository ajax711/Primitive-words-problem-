# audit-derivedfold-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/derivedfold-A.md` (A wave 8, agent A2): Lemma DF, Props 1–3 and the
CF claims for L_F, L_s, L_ℓ, L_2 [written proof]. Script: `round8/scripts/check_audit-derivedfold-A.py` (about 10 s).

**Verdict.** Lemma DF, Props 1–3 *as stated* and the four CF/soundness claims are **correct** ([audited]).
**Scope error in the conclusion:** Prop 1 covers only the two-spike words with spikes c + 2 and c + 1. The family T of
route A9-2 (`model2-A.md` §3, `scout-A-2.md`) has arbitrary spike values y ≠ z, and the example used in `uniform-A.md`
(spikes 2 and 0 on clean value 1) is **not** in A's sandwich. So "forcing (A9-2) is false for T" is established only for
the subfamily; for F2 the kill stands as stated.

1. *Lemma DF.* Rotation by d = N/k preserves maximal b-runs and their lengths, hence the cyclic set of long-run starts;
   k | q, indices shift by δ = q/k, φ is δ-invariant, M is a union of δ-orbits of size k; |M| = 2 forces k = 2 and
   M = {j, j + q/2}. Correct.
2. *L_F.* Odd N: every reflection is j ↦ N−1−j on a conjugate; Lemma D gives k | |M| ∈ {2, 4} and k | N odd, so k = 1.
   The inner language "u and u^R differ in 1 or 2 mirror pairs" is linear; Odd is regular; cyclic closure preserves
   CF. Correct.
3. *L_s, L_ℓ.* In the linear form the reflection j ↦ q−1−j has M = {0, q−1}, adjacent, not antipodal since q ≥ 3; the
   paired intervals (or long runs) are nested, one arc each, so the language is CF. I read the grammar description
   and reran A's check (grammar = predicate on all words ≤ 15: 868 and 1324 members, 0 mismatches). Correct.
   *L_2:* NonSq ∩ (regular "exactly two long runs"); k | 2 and squares are excluded. Correct.
4. *Prop 1.* With z = (ab^c)^{n/2}, the word z b z bb is conjugate to u = a y b a y^R bb, y = b^c(ab^c)^{n/2−1} (y is a
   palindrome); N = 2l + 5 is odd; the reflection j ↦ 2l+3−j fixes 2l+4, matches y with y^R and mismatches exactly
   {0, 2l+3} and {l+1, l+2}: |M| = 4. Correct, **for spikes c + 2, c + 1 only**.
   Check of the general family x = c·1 + (y−c)e₀ + (z−c)e_{n/2} (n = 6…30 even, c ≤ 4, y, z ≤ 7) against A's union
   L_F ∪ L_s ∪ L_ℓ ∪ L_2: every case with |y − z| odd is inside (1560/1560); with |y − z| even, **468 of 1170 are
   outside**, in 36 value patterns, among them (c, y, z) = (1, 0, 2), A's own example from `uniform-A.md`. For
   (I did not analyse why; L_F needs odd N and a mismatch set of size ≤ 4.)
5. *Prop 2.* F2 words are primitive. A ∩ B is at most one point because lcm(n/p, n/q) = n. The long runs are exactly
   the B blocks (c ≥ 2), and A∖B gives single b's.
   (i) q = 2 gives L_2. (ii) A ∩ B ≠ ∅ gives ℓ = (c+1, c, …, c), and the reflection j ↦ 1−j has M = {0, 1}: L_ℓ.
   (iii) A ∩ B = ∅, θ ∉ ℤ: the count formula is right, and no endpoint is an integer because θ ∉ ℤ. The sequence
   s_j is mechanical of slope p/q with gcd(p, q) = 1, so it is a conjugate of the Christoffel word x P y with P a
   palindrome. The axis of P swaps the cyclically adjacent pair x, y: L_s. A cites this fact from memory. I checked
   it directly: 16 830 mechanical sequences (p < 30, 3 ≤ q < 30, gcd 1, θ ∈ (1/7)ℤ ∖ ℤ) all have a reflection whose
   mismatch set is one adjacent pair; 0 failures. A's containment check (2616 F2 words) reruns with 0 misses.
6. *Prop 3* follows for F2 (L(G) infinite and inside Q; Theorem R/Lemma SA would make it finite under forcing). For T
   it holds for the subfamily of point 4 only.

Recommendation for A2: restate the conclusion as "forcing is false for F2 and for the two-spike subfamily with
|y − z| odd (Prop 1 covers spike values c + 2, c + 1)". The even-difference two-spike words (e.g. 2e₀ + 0e_{n/2} + 1·rest)
remain a forcing candidate unless another sandwich covers them.

## Addendum (D, 17:2x UTC): the scope gap closes via B's Lemma DA*

The general two-spike family T is inside the dominance certificate of `frontier-B.md` (Lemma DA*, [audited] in
`audit-frontier-B.md`). Take h = n/2 and the axis i ↦ h − i. Every chord is matched except {0, h}. On the half-arc
containing the larger spike, x_i ≥ x_{h−i}, strict exactly at that spike. (With h odd there are no fixed tokens, and
the n/2 consecutive chord ends after (h−1)/2 contain h but not 0.)
The dominance language is CF: linearise at a fixed point or chord gap, and use nested comparisons of the paired runs
with at least one strict, then cyclic closure. Check (3) in the script: 3990/3990 general T vectors (n ≤ 40 even,
c ≤ 4, y, z ≤ 7) are certified by DA*.
**So the conclusion "forcing (A9-2) is false for T" holds for all of T**, via DA* ∪ A's sandwich, not via Prop 1 alone.
The scope remark above becomes a citation fix, not a gap.
