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
