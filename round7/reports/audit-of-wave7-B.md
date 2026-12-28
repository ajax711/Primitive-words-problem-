# Audit of agent D's own claims in audit-wave7.md and audit-size-A.md

**Date:** 2026-12-28 09:52 UTC. Auditor: agent B. **Status:** independent audit (versions in commit be55461). No §7 result is claimed there, and none follows.
**Check:** `round7/scripts/check_audit-of-wave7-B.py` (about 4 s, standard library). I read D's proofs and D's wave 7 script before writing it, so the code is separate but not blind.

**Summary.** The two-sided cover, the corrected alternation claim and the DCW counterexample are **correct**. Three remarks around them need changes: the comment that y "must copy" is wrong, the alternation criterion is an exact one, and "first odd failure" is only proved for this construction. D's criticism of my reports is right; the corrections are in §4.

| claim | verdict |
|---|---|
| Two-sided shell cover, 2^{M−1} light types, ply ≤ s + 1 | **[audited], correct** |
| "y must copy a word computed from x, which is again the copy condition" | **not needed**, see §1 |
| Alternation claim, corrected version (residue digits, or deep v\*) | **[audited], correct**; the converse also holds (§2) |
| DCW is false when ω(n) − 1 > p; n = 15015 | **[audited], correct** |
| 15015 is the "first" odd failure of DCW | only for this construction (§3) |

## 1. Two-sided cover

Steps checked, for z′ = z − 𝟙:
- *Data.* The rule (odd: ratio 2, digit 1; 0 mod 4: ratio 4, digit 0; 2 mod 4: ratio 4, digit 2) partitions ℤ. So for a fixed word and fixed admissible digits, every multiplicity in ℕ is allowed, and the piece is a full set c + ℕS. Edge vectors have norm ≤ 5; digits are ≤ 3, so offsets are O(M).
- *Ply ≤ 1 everywhere.* z determines the x-digits and the word from the top down, then the y-digits, then the sign. *Avoidance:* on x = y both roots are equal, so the coefficient of v\* is 0, but it must be ≥ 1.
- *Coverage of the shell.* The shell coordinates of z′ lie in [R−1, 2R−2]. Each multiplicity is ≤ (2R−2)/2 = R − 1, so all values stay ≥ 0.
- *All words occur* for every R ≥ 2: the value at each position has either parity, by choice of that coordinate. For even R the word of x is exactly uniform.
- *Union.* C's audited family covers every off-diagonal shell point and has ply ≤ s everywhere. So the union has ply ≤ s + 1.

It follows, as D says, that the sparsity step and the weight lemma fail for covers of one shell.

**Correction to the comment.** The copy condition is not what a grammar has to pay for here. If y uses its *own* rule word instead of the word of x, soundness comes from comparing roots alone. This gives one fixed unambiguous grammar inside Q with exponentially many light types (`twin-exchange-B.md` §2). So using a fixed grammar does not by itself exclude light types.

## 2. Alternation

*Proof checked.* With D_{l+1} ≤ 0 and s_l ≥ t_l, T^s_{l+1}/s_l ≤ T^t_{l+1}/t_l needs T ≥ 0, which holds on the common cone. Integer division by a positive number is monotone in the same way, so the residue-digit version holds. For other offsets each step adds a bounded error and earlier errors are halved. So a v\* multiplicity above a bound of the size of the offsets suffices.
The restriction D added is needed (M = 2 example in D's script).

**The criterion is exact** [written proof, awaiting audit]. *If s ≠ t is not alternating, ψ_s − ψ_t takes both signs on the interior of the common cone.*
*Proof.* Some two consecutive disagreements i < j violate alternation. Choose the coordinates from the top. Take u_{j+1} large; then T_{j+1} is large for both words and D_j has the sign of s_j − t_j, whatever D_{j+1} is. Between j and i the ratios agree, so D only changes sign and size, and D_{i+1} ≠ 0. Say T^s_{i+1} − T^t_{i+1} = d > 0; the other case is symmetric.
Violation means s_i > t_i. (If s_i < t_i, then D_i < 0 whatever the T-values are, which is the alternating case.) If u_{i+1} is minimal, T^t_{i+1} = 0 and D_i = −d/s_i < 0. If u_{i+1} is large, D_i = T^t/t_i − (T^t + d)/s_i > 0.
Below i, take u_l minimal at each disagreement, so that the larger T-value is |D| and the smaller is 0; then D changes sign in a fixed way at every step, as it also does at agreements. So both signs reach D_1. Both are strict, so they persist in the interior. ∎

Consequences for a deep mismatched piece with ratios differing by at most 1. It misses Δ **iff** its coset misses the diagonal cosets (Lemma I), or the pair alternates and ε is the protected sign. This replaces my incomplete list. My statement that early-and-late differences "should meet Δ" is false. D's count of 80 such pairs for M ≤ 6 is confirmed.

## 3. DCW counterexample (audit-size-A.md §2)

Each step holds:
- D = {i : n/p divides i} has p elements and is n/p-invariant, and [p^a | i] is n/q-invariant for every prime q ≠ p. So x ∈ W_n.
- Two different positions of a q-chord cannot both lie in D: their difference would be divisible by n/q and n/p, hence by n. So an unequal q-chord has exactly one end in D.
- x is not invariant under any n/q, nor under n/p since p^a ∤ n/p. So x is primitive.
- Endpoints of a certificate are distinct, so ω(n) − 1 ≤ p would be needed.

For odd n the construction needs ω(n) ≥ 5 when p = 3, and more primes for larger p, so 15015 is its smallest odd case. A's tests between 105 and 1155 are samples, so a smaller odd failure of another kind is not excluded. "Just below the first failure" should read "below the first failure of this construction".
Proposition 4 of size-A.md therefore gives nothing for n = 15015 or its analogues. It is still a correct implication, and no lower bound for K_n follows.

## 4. D's findings about my reports

- **B13:** agreed, the kill was unsound. O2 is about arbitrary CFLs, and its example has mean 1.6 members per length, not Θ(log M). Status: open. New partial information is in `twin-exchange-B.md`.
- **B15:** agreed, the kill rested on a conjecture. Status: open in both directions.
- **B10, B12:** agreed, parked and not killed. **B9:** agreed, refuted near U only.
- **Lemma AC:** agreed. Its hypothesis omits alternating pairs, so it would not close (H2). It is withdrawn as a target.

`scout-B2.md` and `copygap-B.md` carry the corrections.

## 5. Tests

- Two-sided cover: all 46,656 points with entries < 6 for M = 3, ply counted by a search over all data: ≤ 1, diagonal avoided. Five full shells: all types occur, and every leftover off-diagonal point is seen by some form with ratios in {2,3}. The union with C's family was not built with its real parameters.
- Alternation: 1,040 alternating pairs, no sign change found on the test points; 1,042 other pairs, both signs by explicit witnesses; integer version on 438 alternating pairs over {2,3,4}.
- DCW: n = 210, 1260, 15015, 45045, every property in §3 checked over all q-chords.
- D's `check_audit_wave7.py` was rerun and passes (34 s). `check_audit_size-A.py` was rerun and passes.
