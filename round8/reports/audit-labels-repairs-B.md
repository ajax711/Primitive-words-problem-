# Audit of D's repairs in round7/reports/audit-labels-A.md (secs. 1, 2, 4)

Date: 2026-12-28 (UTC). Auditor: agent B (not an author of size-A.md, labels-A.md or audit-labels-A.md).
Status: audit. Script: `round8/scripts/check_audit-labels-repairs-B.py` (stdlib, about 6 s), using the Earley
recognizer `round8/scripts/cfg.py`. The script builds the **literal grammars** described in the text and parses words.
D's script only simulates the rule semantics, so this is a separate check.

## Verdict

| D's item | verdict |
|---|---|
| sec. 1, G1 repair (outside-W_n part has n^{1+o(1)} + O(n^2) rules; Theorem 5 gives n^{3+o(1)}) | **[audited], correct** |
| sec. 2, G2 repair (re-anchor at a chord) | **[audited], correct** |
| sec. 2, G3 repair (reversed sign set at the wrapping chord) | **[audited], correct** |
| Spine Lemma with G2, G3 | **[audited], correct**, with one side condition made explicit (G4 below, not an error in substance) |
| sec. 4, Proposition L' (all odd n with omega(n) >= 3, every p, 8 patterns, beta = p^a) | **[audited], correct** |
| sec. 4, even-n remarks | computational remarks only; not a claim; not audited |

No sec. 7 result follows from any of these. Their effect is negative for the lower-bound route: the shared-gap
family F(n,p) is now dead as a handle for the label target along **all odd n** with omega(n) >= 3 (audited).

## 1. G1: size of the outside-W_n part

*Claim.* x is outside W_n = sum_p V_p iff some j has <sigma^j f, x> != 0, where f = prod_{p|n}(1 - sigma^{n/p}) e_0.
*Check by reading.* The DFT of a sigma^{n/p}-invariant vector is supported on {k : p | k}, so W_n is the span of the
characters with gcd(k, rad n) > 1, and its orthogonal complement is spanned by the characters with gcd(k, n) = 1.
The DFT of f is prod_p (1 - zeta^{k n/p}), which vanishes exactly when some p divides k. So the shifts of f span
W_n^perp, and x is outside W_n iff it is not orthogonal to some shift of f. The support of f is
{sum_{p in T} n/p mod n : T subset of P}; these points are distinct (mod p the sum tells whether p is in T), so
|supp f| = 2^{omega(n)}, with coefficients (-1)^{|T|}.
*Grammar.* For fixed j the condition is a nonzero signed sum over 2^r fixed gaps, the other gaps free. A word whose
signed b-count is k >= 1 decomposes uniquely as Z_0 (+ Z_1) ... (+ Z_k) with each Z_i balanced (first passages). So with
balanced nonterminals Bal_j[t,u] over pairs of support gaps (rules Bal[t,u] -> Sep(t) Bal[t+1,u] | b Bal[t,v] b Bal[v,u]
for v with opposite sign) and tails Tail_j[t], each j costs O(8^r) = 2^{O(omega(n))} rules, and the Free stretches are
shared, O(n^2) rules. Total n^{1+o(1)} + O(n^2). With Theorem 1, n^{3+o(1)}. Correct.
*Tests.* T1: the characterisation agrees with an exact rank computation on 420 vectors (n = 4 to 30, random, W_n and
perturbed W_n vectors). T2: the literal grammar was built and parsed on every gap vector with entries < 4 (n = 4),
< 3 (n = 6), < 2 (n = 10): 2009 vectors, 0 disagreements with "x outside W_n". Sizes: n = 30: 3962 rules, n = 60: 8196
rules (linear in n at fixed omega, as claimed).

## 2. Spine Lemma, G2 and G3

*G2.* After re-anchoring at chord e (s -> s + o^1_e), the forward arc of e starts at offset 0, and by disjointness no
other closed arc contains offset 0. A non-wrapping chord other than e therefore has its linear interval inside
[0, s-1] or inside [s+1, n-1]; e itself starts at s or (if it wraps) ends at s. L(Pi) is unchanged because s ranges over
all of Z_n. Correct.
*G3.* For the wrapping chord, the linear left endpoint u = s + o^2 - n carries the second offset, so the gadget compares
y = x_{s+o^2} with z = x_{s+o^1}, and the condition sign(x_{s+o^1} - x_{s+o^2}) in c is sign(y - z) in -c. Correct.
After G2, the wrapping chord (if any) is e, with v = s; the auxiliary nonterminal of C_{pi,c}[u,v] therefore has a single
s per (u, v), so the O(1) auxiliary count per interval holds.

*G4 (side condition, made explicit here).* The spine rule N_pi[s,j] -> N_pi[s,j-1] a Bs ("gap j-1 free") and its mirror
for P_pi must be allowed **only when gap j-1 is not an endpoint of a chord of pi at s**. Otherwise a derivation can skip a
chord and the grammar is unsound. "Free" in the text means this; it is stated here because it is load-bearing. With it,
every chord endpoint is produced by its gadget, so every chord of pi at s is checked.

*Tests (T3).* The grammar was built literally (Free, gadgets G_c with the b^m ... b^m matching, spines P_pi, N_pi, start
rules, wrapping gadget) and parsed with Earley on all gap vectors with entries < 3 (n = 4, 5) or < 2 (n = 6) for 36 random
sets of random flat patterns: 4025 tests.
- As written (no re-anchor, sign c): 0 unsound, **1607 incomplete**.
- Repaired: 0 unsound, 0 incomplete.
- Targeted cases, n = 5, entries < 3 (243 vectors): arc ending at offset 0, as written 240 disagreements, repaired 0;
  arc containing 0 inside: 240 vs 0; second chord wrapping (sign error): 116 vs 0.

## 3. Proposition L'

I rechecked every inequality and type claim by hand:
- n/q and n/q + p^a have type 3 (multiples of p^a, and a multiple of p^a lies in dZ only if it is 0 mod n, since
  d = p^{a-1}R with p not dividing R; both are nonzero and below n because p^a <= n/15 and n/q <= n/3).
  d + n/q, d + n/q + p^a, d + p^a are not multiples of p^a and not in dZ, so type 4.
- Starts of partner arcs differ by p^a·(R/(qq'))·(q'-q) >= 2p^a, and n/q = p^a·(R/q) >= 3p^a, so the closed arcs of
  length p^a are disjoint.
- A+p34: i_0 = n/m + 2p^a (type 3), i_0 + d (type 4) < n iff 1/m + 1/p + 2/R < 1; 1/m + 1/p <= 1/3 + 1/5 and R >= 15.
- B+p34: i_0 <= d + n/m + 2p^a < n by the same inequality; the arc [i_0, i_0 + d] may wrap but ends before d.
- B+p12: needs 2/p + 1/m + 1/R < 1: p = 3 gives m >= 5, R >= 35 (sum < 0.9); p >= 5 gives at most 0.8.
- Spike: arcs [n/q, n/q+1] for all q, start differences >= 2·(n/(qq')) >= 6, and n/q >= 2.
- Case split: (u1 != u3, u3 != u4) A+p34; (u1 = u3, u3 != u4, hence u2 != u4 by primitivity) B+p34;
  (u3 = u4, u2 != u4, hence u1 != u2) B+p12; (u2 = u3 = u4 != u1) spike. Complete.
*Tests (T4).* Types and flatness for every odd n <= 20000 with omega(n) >= 3 and every p: 8842 pairs, all pass. Full
check, n in {105, 165, 195, 231, 255, 315, 1155}, every p, all 256 tuples u in {0..3}^4, random rotation s: a pattern
holds iff the vector is primitive (5632 cases). Correct.

## 4. Consequences for track B

The positive mechanisms now [audited] are: DC certificates (Theorem 5, density lemma), the sparse signed-sum test
for x outside W_n (n^{1+o(1)} + O(n^2)), and single-anchor flat patterns with one spine (Spine Lemma). Track B builds on
exactly these (scout-B-1.md).
