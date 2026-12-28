# Audit of `round8/reports/nested-anchor-B.md` (B, waves 2–3)

Date: 2026-12-28 (UTC). Auditor: D. Script: `round8/scripts/check_audit-nested-anchor-B.py` (independent code, 3 s).

## Verdict

- **Lemma GP: [audited], correct** (one line: periodicity transports both endpoints).
- **Proposition N (i)–(iii): [audited], correct**, for every prime p | n (odd p included).
- **Proposition N (iv) (grammar, p = 2): [audited], correct**, in the position-indexed model.
- **Corollary L4: [audited], correct** in the position-indexed model, per prime p.
- B states the model restriction correctly (§4). All of this is "not a handle in the position-indexed model";
  nothing is said about the shift-invariant target (same scope as R1 of `audit-diffanchor-A.md`).

## Checks

- **(i)** Anchor {s, s+d}, partner {s + 1·n/q, s + d − 1·n/q}: Lemma GP with k₁ = 1, k₂ = −1, signs oriented
  consistently (x at the first point minus x at the second). Exhaustive independent check over {0,1,2}ⁿ, n = 6, 10, 12,
  every p, both signs: 1 172 128 accepted (x, p), 0 non-primitive.
- **(ii)** Pairs {n/q, d − n/q} are symmetric about d/2 (inner group) or about (n + d)/2 (outer group, after reduction
  mod n), so each group is a chain and the anchor separates the groups. Distinctness: (q − p)(q′ − p) = p² has no
  solution with q, q′ primes ≠ p (only p = 2, q = 3, q′ = 6); a wrapped coincidence would need 1/q + 1/q′ = 1/p + 1,
  impossible; 2n/q = d would need q = 2p. Independent check of distinct endpoints for all n ≤ 5000, ω ≥ 2, every p:
  0 failures.
- **(iii)** Types: n/q has p-adic valuation a and is not in dℤ (type 3); d − n/q (also after adding n) has valuation
  a − 1, so it is neither type 1, 2 (not in dℤ since n/q ∉ dℤ) nor 3: type 4. Hence N_σ(p) at s ⟺ u₁ ≠ u₂ with sign σ
  and sign(u₃ − u₄) ≠ σ. Independent check on F(n,p) for n ∈ {30, 42, 60, 66, 70, 210}, every p, all primitive
  u ∈ {0..3}⁴, three rotations: 12 996 cases, 0 disagreements with this predicate.
- **(iv)** Restriction s < n/2 loses nothing: the pattern at s + n/2 has anchor sign sign(u₂ − u₁) and partner sign
  sign(u₄ − u₃) (offsets n/2 + n/q and −n/q have types 4 and 3), the same condition. All partners lie inside the
  anchor arc for p = 2, so no wrap rule is needed. Label count 9 matches the listed labels; B's Earley test of the
  literal grammar (n = 12, 30) is the right test.
- **Corollary L4.** Uses the type claims of `round7/reports/audit-labels-A.md` §4 (they do not use oddness: n/q + p^a
  ∈ dℤ would need R | p(R/q + 1), impossible) and B's arc inequalities: for even n and odd p the smallest other prime
  is 2 and R ⊇ {2, two odd primes}, so 1/p + 2/R < 1/2 holds (p = 3: R ≥ 70; p = 5: R ≥ 42; p ≥ 7: R ≥ 30); for
  p = 2, R odd with ≥ 3 primes, R ≥ 105 > 12. Partner starts differ by p^a·(R/(qq′))·|q′ − q| ≥ 2p^a because R/(qq′)
  contains a third prime, so the closed arcs of length β = p^a are disjoint, and n/q ≥ 6p^a separates them from the
  anchor. Case split (u₁ ≠ u₃ ∧ u₃ ≠ u₄ / u₁ = u₃ ∧ u₃ ≠ u₄, where primitivity gives u₂ ≠ u₄ / u₃ = u₄) is exhaustive
  for primitive vectors. B's `check_L4-B.py 3000`: 618 pairs, 0 failures (re-run).

## Remark

Width is per prime p (cf. R2 in `audit-diffanchor-A.md`); B says so. Odd n with ω ≥ 4 is already Prop. L′.
