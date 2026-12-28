# Audit of skew-A (A4): Lemma S and Theorem B

Date: 2026-12-28 (UTC). Auditor: D2 (not an author). Script: `round8/scripts/check_audit_skew_D2.py` (independent).

## Verdict

- **Lemma S (stretch insertion, any CFG): [audited] correct**, including the equivalence e·a = a ⟺ a R e and the
  one-sided variant. The warning (a R ab is not sufficient) is consistent with the check below.
- **Theorem B (H escapes long stretches in balanced components of linear grammars): [audited] correct with three
  minor repairs** (none changes the statement). Randomness constants are not explicit, at the same level as Theorem F′.
- Scope: linear grammars only, and only derivations with a long stretch in a balanced component of the chosen
  one-letter-step normal form. Nothing about unbalanced components (Lemma U open) or general CFGs. Lemma S alone does
  not give anything for CFGs: its hypothesis is not established for any branching derivation (the L₁ battery item in
  §1 shows randomness cannot establish it). No closure of the conjecture is claimed or implied.

## Lemma S

With z = P f M f′ P′: g = M f′ P′ P and h = P′ P f M, so gf and f′h are rotations of z. C(f,f′)·C(g,h) ⊆ C(fg, hf′)
(outer context first), hence a(ba)^N ⊆ C(f(gf)^N, (f′h)^N f′); (X, Y) ∈ (ab)^N a = a(ba)^N gives
S ⇒* P f(gf)^N Y (f′h)^N f′ P′ ⇒* P f(gf)^N M f′(hf′)^N P′. The two telescoping identities
z[1..i′](gf)^N = z^N z[1..i′] and f′(hf′)^N z[j+1..n] = z[j′..n] z^N, and z[1..i′] M z[j′..n] = z, give z^{2N+1}.
Checked line by line. Note that idempotency of e is not needed: any N with (X, Y) ∈ (ab)^N a works.
R-characterisation: ⇐ e(ey) = ey; ⇒ a = ea ≤_R e and e = a·b(ab)^{N−1} ≤_R a. Correct.
The counterexample to the weak form is consistent (its language has all lengths ≡ 1 mod 3, and |z³| = 21).

*Independent check [computational].* Random CNF grammars (2–4 nonterminals), z ∈ L(G) with 3 ≤ |z| ≤ 6, every
decomposition with S ⇒* P X P′ and Y ⇒* M, a = C(f, f′), b = C(g, h) computed from scratch, N the idempotent exponent of
ab: `check_audit_skew_D2.py 1500 3`: 103 233 instances with (X, Y) ∈ (ab)^N a, z^{2N+1} ∈ L(G) by CYK in all (0
violations, 50 s). Negative control (same grammars, hypothesis weakened to (X, Y) ∈ a): 232 failures in 82 038, so the
test discriminates.

## Theorem B, step by step

Deviation bound. Cleaner form: in a balanced SCC with rate (p, q) define φ(Y) − φ(X) = q on L-edges and −p on R-edges;
balance means this is consistent on cycles, so φ exists on C, has range ≤ (g − 1)·max(p, q), and q#L(π) − p#R(π) =
φ(end) − φ(start) for every path π in C. With #L + #R = kP(p+q) at grid time k, the head offsets are
(q#L − p#R)/(p + q) in absolute value, ≤ Λ. Correct.

Chords (i), (ii). Each step reads one letter, so a path from (X, e) at grid k−1 to (Y, e′) at grid k reads exactly the
letters between the two offset positions on each side, which lie inside the three-block window when Pp, Pq > Λ.
(i) and (ii) follow; R_c depends only on c and C. Correct.
**Repair 1 (one-sided rates).** If q = 0 (or p = 0) the condition "P·min_{>0}(p,q) > Λ" leaves the right block empty,
but the derivation may still read up to g − 1 right letters inside C, near r₀; R_c then depends on that fixed bounded
context ρ as well. Index the relations and the monoid by ρ (finitely many values); since the right offset is the
same at k₀ and k₁ (same augmented state) and offsets only increase, the chain between them reads no right letters,
and the one-sided output z^{1+PpN} is unaffected.

Content chain and freshness. w = h(v) is block-coded everywhere (defects included), so every actual window sequence,
including the connector in the power, is a labelled path of the chain on (left offset mod B, right offset mod B,
bits); from Δ* it stays in Δ*'s closed class, so b′ ∈ M_{Δ*}. Freshness: left and right frontiers move towards each
other mod m at speed P(p + q) per grid step; correlated reads (left frontier inside the copy of the right-read arc or
conversely) occur only for k ∈ [δ/(P(p+q)), δ/(P·min(p,q))], δ the initial gap, so at least a fraction
min(p, q)/(p + q) of any stretch (all of it if one rate is 0), in at most two intervals, is fresh, apart from the O(k)
forced positions. So "a constant fraction" holds as claimed. The union bound over O(n²) start pairs, components and
grammars is as in F′.
**Repair 2 (pigeonhole).** Two visits to Δ* with the same augmented state need not bracket a copy of y₀. Require the
fresh region to contain A + 1 separate traversals of y₀ between visits to Δ*, A = g(2Λ + 1)² the number of augmented
states (still probability 1 − n^{−ω(1)}·… after enlarging C₀); among the A + 2 bracketing visits two share the augmented
state and a y₀ lies between them. This is what "after enlarging C₀" must mean.
**Repair 3 (counting).** A derivation of T ≥ n − 1 steps visits at most g components in DAG order with at most g − 1
connecting steps, so some component holds ≥ (n − g)/g consecutive steps, not (n − 1)/g. Irrelevant asymptotically.

Connector, Lemma K, output. |g′f| = Ppn, |f′h′| = Pqn; junction windows coincide with windows of z by n-periodicity;
a′ = pre·y₀·suf ∈ K(M_{Δ*}) (ideal), b′ ∈ M_{Δ*}, Lemma K [audited] gives a′(b′a′)^N = a′ ∋ ((X*, e*), (X*, e*)); by
(ii) this is a path in C reading f(g′f)^N on the left and (f′h′)^N f′ on the right, and the telescoping of Lemma S
gives z^{1+P(p+q)N} ∈ L(G_i), a proper power: contradiction with L(G_i) ⊆ Q. Correct.

Battery. NonSq (rate (1,1), unsound) is accepted on odd powers, which is exactly the output: consistent. No
false statement follows for coPow_p (unsound for the hypothesis) or for sound regular sets (no kernel windows).

Wording: "F′ is the case (1, 1)" is loose; F′ covers bounded-skew derivations in any component, Theorem B covers
balanced components of any rate. "Balanced" is a property of the chosen normal form of G_i.

## Addendum (22:17 UTC): skew-A §5, Lemma P, Theorem C and Corollaries C1, C2

**Verdict: [audited] correct**, with two clarifications. Scope: linear grammars only; Theorem C produces a set R of
rigid runs with a conflict for every proper period, and leaves Lemma U′ (adaptively switching rigid rates, many short
rigid regions) open. No closure of the conjecture.

Lemma P. Congruence of X → Y walks mod Λ_S, and realisation of Parikh(π_s) + A_S: correct. The conductor fact used from
memory is true; self-contained proof: Â = Λ_S ∩ cone(A_S) is finitely generated (Gordan), say by h₁, …, h_r, and
k_j h_j ∈ A_S for some k_j ≥ 1 (clear denominators), so Â ⊆ F + A_S with F = {Σ r_j h_j : 0 ≤ r_j < k_j} finite; write
f = a_f − b_f (a_f, b_f ∈ A_S) and put w = Σ_f b_f; then w + Â ⊆ A_S. (a) then needs ε ∈ Λ_S, which holds because
[ℤ² : Λ_S] | D₀ | D; and K ≥ |Parikh(π_s)| + |w_S| + 2D (up to the angle factor of the cone). (b) does not need the cone
at all: for fixed y ≤ K′ the x-set is a finite Minkowski sum of length sets of L-only walks, ultimately periodic with
period dividing lcm(1, …, g), uniformly over the finitely many (X, Y, y). Correct.
Clarification 1: take K > K′, so that no segment is both left- and right-loose and a loose segment is never deep;
then "two runs choose the same segment ⇒ it is deep" holds.
Clarification 2: the hypothesis L ≥ L₀(G, D) is not used in the proof of Theorem C (u′ stays in {L, L + D}); harmless.

Theorem C. Replacing one chosen segment per flexible run by a walk of Lemma P with the same endpoints, inside the same
a-SCC, is a valid linear derivation; distinct chosen segments are disjoint; each run is changed by exactly ±D in one
segment; rigid runs (including the rotation-point and meeting-point runs, the only runs read by both heads) are
untouched, so the cut stays inside the same run and the derived word is a rotation of w′, whose run vector has period
d, i.e. a proper (N/d)-th power: contradiction with L(G) ⊆ Q. Correct.
C1: with d = N/2, x and x′ differ only at the four swapped bits, i.e. at 8 runs forming 4 pairs (i, i + N/2) with
u_i ≠ u_{i+N/2}; i ≡ j (mod N/2), i ≠ j forces j = i + N/2. Correct.
C2: a pair i ≢ j with i ≡ j (mod N/p) has (i − j)/N of denominator exactly p, so each pair serves one prime;
|R|(|R| − 1)/2 ≥ ω(N). Correct.

*Independent check of the D₀ recipe [computational].* `check_audit_flexP_D2.py`: random strongly connected L/R graphs
(2–4 vertices), D = D₀ = lcm([ℤ²:Λ_S], lcm(1..g)·g), all walks in a box: `200 2` (box 90) and `25 3 260 90 96`
(box 260, g = 4 included): 0 failures of (a) (largest K needed 51) and 0 failures of (b).

## Addendum 2 (22:22 UTC): skew-A §6, Theorem C^cf (every CFG)

**Verdict: [audited] correct**, including the CFG versions of C1 and C2. The skeleton reduction and §7 are labelled
sketch/assessment and are not audited. No closure: Lemma R is open.

- S_Y = {x : Y ⇒* a^x} is a unary CFL, hence regular (Parikh), hence ultimately periodic; finitely many Y, so a common
  period D₀ and threshold T exist.
- A long pure node (yield a^x, x ≥ T + D) can be re-derived with yield a^{x±D}: x ∈ S_Y, x ± D ≥ T, D ≡ 0 mod the period.
- One node per flexible run; yields of nodes in different runs (or in the two parts of the rotation-point run) are
  disjoint contiguous factors, so no node is an ancestor of another and the subtree replacements commute. Each changed
  run moves by exactly ±D, so the d-periodic target u′ ∈ {L, L+D}^N of Theorem C is reached.
- Rotation-point run: z = a^s b ⋯ b a^t with s + t = u_r; changing s or t by ±D (the part has ≥ x ≥ T + D letters, so
  stays ≥ 0) leaves the result a^{s′} b ⋯ b a^{t′}, a rotation of w′. So no special runs are needed, as A4 says.
- The result is a derived rotation of an (N/d)-th power, contradicting L(G) ⊆ Q. C1 and C2 then follow verbatim from
  §5 (they only use the conclusion of the theorem).
No computation needed (the argument is three substitutions); the §5 D₀ check above covers the linear analogue.

## Addendum 3 (22:37 UTC): skew-A §9, Corollary C2′

**C2′ (|R| ≥ ω(N) + 1 in Theorems C and C^cf): [audited] correct.** The proofs of C and C^cf work for any target u′ ∈
{L, L+D}^N that is d-periodic for a proper divisor d and agrees with u on R. If |R| ≤ ω(N), the paper's Lemma 4 (forest
proof checked in audit-blockcert-B.md) applied to the run word over the alphabet {L, L+D} with the R-positions
prescribed gives such a u′ with d = N/p for an unblocked prime p; flexibility realises it, a contradiction. N ≥ 2 holds.
**Erratum in the assessment part (not a claimed theorem):** the example "f = δ₀ − δ₅ − δ₁₅ + δ₂₀ vanishes mod 15 and
mod 10" is wrong: its class sums mod 10 are (2, −2) on the classes of 0 and 5. A correct vector on the support the script
reports, (0, 5, 15, 20), is f = δ₀ + δ₅ − δ₁₅ − δ₂₀ (check: classes mod 15 {0,15}, {5,20} and mod 10 {0,20}, {5,15} all sum
to 0). `check_block-support_A.py 30 2 3` reproduces minimal support 4. The "support ≥ 2^k" statement is a conjecture.
