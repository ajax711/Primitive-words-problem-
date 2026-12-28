# Audit of infinite-ambiguity/round6/reports/full30.md and reflected-columns.md (Q ∩ (a(ab⁺)⁺)^30 is CF)

Date: 2026-12-28 (UTC). Auditor: D2 (not an author; their files are not edited).
Scripts (new): `round8/scripts/check_audit_full30_D2.py` (brute-force cover test on real words),
`round8/scripts/check_audit_full30_clauses_D2.py` (validates the solver clauses on real tuples; needs z3-solver).

## Verdict

**[audited] correct, as a computer-assisted proof.** The claim Q ∩ D^30 CF (D = a(ab⁺)⁺, arbitrary section lengths)
holds: every test is a sound CFL inside Q, the hand-written reductions are correct, the three solver queries encode
only necessary conditions (checked clause family by clause family on real tuples), and the queries are unsat in two
z3 versions and in cvc5 (see §4). No minimal unsat certificate is checked by hand, so the coverage step remains
solver-dependent; I found nothing that makes it doubtful. Scope: this is a barrier (the first three-prime marked
slice is not a witness), not progress toward closing the conjecture. It answers the m = 30 case of `sd3-D.md`; general
three-prime m remains open.

## 1. The tests (soundness and context-freeness)

Directions: spacings 15, 10, 6 (primes 2, 3, 5). A word of D^30 is primitive iff each direction has an unequal pair.
- **Column/axis test** (reflected-columns §1, included in test 1 via §2): v_j = w[c − B_j]. If w = u^p then p | 30 and
  translation by n/p maps B_j to B_{j+30/p}, so v is a p-th power: sound for T = primitive 30-bit words. CF: cut the
  circle at the axis, read pairs (w[c+k], w[c−k]) outward with a linear grammar, send the opposite letter at each
  tagged start; right-arc tags arrive in forward order and left-arc tags in reverse, so the pair (τ_R appended,
  τ_L prepended) of transformations gives the transformation of a rotation of v; T is rotation-closed; then cyclic
  closure, tag check, intersection with D^30. Correct. It subsumes the §5 single-replacement tests.
- **C0** (length tuple invariant under none of 15, 10, 6): all-counts [audited] via the `aa`-marking map. Correct.
- **Disjoint triple, shared + third pair** (test 2): the condition lcp(u,p) + lcs(u,q) < L_u is exactly
  "∃ t ∈ StartMis(z_u, z_p), s ∈ EndMis(z_u, z_q), t ≤ s" including the special (partner ends early) values: min StartMis
  = lcp when lcp < L_u, max EndMis = L_u − 1 − lcs when lcs < L_u, and both sets are empty otherwise. Start- and
  end-aligned comparisons need only equal lengths of the compared pieces (one unary stack arc each) plus finitely many
  tagged letters, so the length-difference witnesses are implementable. With the cut before u the arcs are
  prefix(u)…prefix(p) (outer) and suffix(u)…suffix(q) (inner); a third pair inside one of the arcs (u,q), (q,p), (p,u)
  is nested or sequential. Correct.
- **Test 3**: (a,b) ∈ {(10,15), (15,20)}, q = u+a, p = u+b. Option A adds prefix(q−6)…prefix(q), which lies between
  suffix(u) and suffix(q) (q − 6 = u+4 or u+9), with prefix(q) before suffix(q) in q (lcp(q,q−6) + lcs(u,q) < L_q,
  common bit allowed): nested. Option B adds suffix(p)…suffix(p+6) after prefix(p) (p+6 = u+21 or u+26): sequential.
  Each succeeding instance exhibits unequal pairs in all three directions: sound. Correct.

## 2. The hand-written steps

- *No single vertex* (used in both full30 queries): if all unequal pairs of a direction d meet vertex i, the other
  members of i's d-orbit are equal and every other orbit is constant, so replacing z_i gives a d-invariant y differing
  in one section. Same length: an axis with c − B_{i+1} at the first changed bit has the reflected gap L_i after it, so
  the sample sees exactly one changed bit of a d-periodic sample; a one-letter change of a proper power is primitive
  (brute force: all binary words ≤ 18, 0 exceptions), so the axis test fires. Different length: ℓ(z) differs from a
  periodic vector in one coordinate, so it is primitive, and C0 fires. Correct.
- *Reduction to six*: after query 1 the background is 5-periodic, hence invariant under 15 and 10, so the six sections
  at multiples of 5 form a primitive 6-tuple (neither 3- nor 2-shift invariant). The +6 orbits of ℤ₃₀ each contain one
  active index and the four background residues, so 6-invariance of ℓ would make the active lengths constant; hence a
  primitive active length tuple would give C0. So r6cover-D Theorem 1 [audited] applies; N(S,+2) and N(S,−2) at
  S = u/5 are exactly the test-3 shared comparisons with (a,b) = (10,15) and (15,20). The open arc of 15 steps
  (p→u, resp. u→q) contains the background points at offsets j and j+6 (residues j, j+1 mod 5) for j ∈ {1,2,3}; two
  consecutive distinct background residues give a direction-6 third pair, so test 2 fires. Hence the background is
  constant. Correct.
- *Equal lengths* (reflected-columns §3): with no primitive column each column is invariant under some d; grouping the
  columns by d gives exactly v_i = v_j ⟺ ∀d y_{d, i mod d} = y_{d, j mod d}. With equal lengths the first mismatch with q
  is also end-aligned, so a missed shared pattern needs r_up > r_uq. Ultrametric identities correct. Correct.

## 3. The solver encodings are necessary conditions

Read against §1–§2: disjoint clauses (`compatible` = non-crossing with four distinct endpoints, on sorted pairs),
shared cases (q strictly before p clockwise, third pair non-crossing both chords, both orderings of directions),
bounds 0 ≤ r, t ≤ min L, equal ⇒ r = t = L, equal length and unequal ⇒ r + t < L, ultrametric lcp/lcs identities on
triples inside one residue class (a subset of valid identities), lengths non-constant and invariant in some direction
(else C0), test-3 failure written with q − 6 and p + 6 background (residues 4 and 1 mod 5). All are valid.
*Computational validation.* `check_audit_full30_clauses_D2.py` rebuilds the clause families of check_full30.py verbatim
and evaluates them on real primitive and non-primitive tuples of D^30 (z_0 ≠ z_15): the identity families ('general',
'trans', 'trans2', 'bgeq') hold on every tuple, and 'triple', 'shared', 't3fail', 'nosingle' hold exactly when the
corresponding brute-force test of §1 fails. Result: see §4.

## 4. Reruns and independent checks [computational]

- `check_full30.py`: 1620 disjoint clauses, 1680 shared cases, **unsat, unsat** with z3 5.5.0 (8 s) and z3 4.13.0 (10 s).
  `check_reflected_columns.py`: **unsat** with z3 5.5.0 and 4.13.0. cvc5 1.5.0 on the SMT-LIB export of the same three
  queries: **unsat, unsat, unsat** (q1 and q2 of full30, q3 of reflected-columns; about 3 min in all). So two
  unrelated solvers agree.
- Clause validation (`check_audit_full30_clauses_D2.py 200 7`): 200 tuples, 0 family mismatches; instances with each
  expected value: triple 68 succeed / 132 fail, shared 137 / 63, nosingle 74 / 126, t3fail (constant background) 19 / 37,
  identity families true on all 200 (bgeq on the 56 constant-background tuples). Also `300 2`: 0 mismatches.
- Brute-force cover test (independent of the solver): `check_audit_full30_D2.py 2000 1`: 1739 primitive random
  structured tuples, 0 misses, 0 soundness violations. Exhaustive structured family (the proof's critical shape: four
  background residues from two words in two patterns, six active sections from every 3-subset of the 7 D-words of
  length ≤ 6): 779 520 primitive tuples, 0 misses, 0 unsound (by test: shared 600 480, C0 178 536, axis 180, test-3
  324). Tests were tried in the order 2, 3, C0, axis, so the axis test is needed on 180 tuples where all others fail,
  and test 3 fires on 324 tuples where test 2 fails.
