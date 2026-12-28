# Audit of `diffanchor-A.md` (A, round 8 wave 2)

Date: 2026-12-28 (UTC). Auditor: D. Checklist: `infinite-ambiguity/round6/infiniteambiguityprompt.md` (quantifiers,
constants, hidden assumptions, computations re-run independently).
Script: `round8/scripts/check_audit-diffanchor-A.py` (independent code, about 1 min).

## Verdict

- **Lemma Δ: [audited], correct.**
- **Lemma DA (soundness): [audited], correct.**
- **Proposition E (i), (ii), (iii): [audited], correct.**
- **Spine Lemma⁺: [audited], correct as a statement about the position-indexed model of round 7**, with the
  wording correction R1 below.
- **Corollary: [audited] with corrections R1, R2.** The family S(n,p), for each single prime p, is covered by one
  flat difference-anchor pattern whose position-indexed grammar has label width ≤ c₀. This is a "not a handle"
  statement **in the position-indexed model only**; it is not a statement about the shift-invariant target of the
  round-8 prompt §2.
- No result in the sense of prompt §1 is claimed by A, and none follows.

## 1. Line-by-line

**Lemma Δ.** (1 − σ^β) commutes with σ^{n/p}. Converse: z = (1 − σ^{n/p})x satisfies (1 − σ^β)z = (1 − σ^{n/p})Δ_β x = 0,
so z is β-periodic, constant since gcd(β,n) = 1; the sum over a σ^{n/p}-orbit telescopes to 0, so z = 0. Correct
(over ℤ). Checked on 9 000 random vectors, n ∈ {12, 30, 60}, all β < 8 coprime to n: 0 violations.

**Lemma DA.** D inherits every shift invariance of x. V_r: D(s+d) = D(s). V_q, q ≠ r: D(s) = D(s + k n/q) = 0 and
D(s+d) = D(s+d+k′n/q) = 0. Correct, and indeed independent of the offsets. Primitivity of a K_n word is exactly
x ∉ ∪_{p|n} V_p (a root starts at a marker), so the conclusion is the right one. Independent exhaustive check
(n = 6, 10, 12; entries < 3; every r, β ∈ {1,2,3}, every choice of (k_q, k′_q)): 5 663 576 satisfying
(vector, pattern) pairs, 0 non-primitive.

**Prop. E (i).** n/q ∉ (n/p)ℤ for q ≠ p, so s + n/q and s + d + n/q are off the coset; correct.
**(ii).** I re-derived every distance class: (0,d), (0,kn/q), (d,d+k′n/q) are multiples of n/p or n/q; (0, d+k′n/q),
(d, kn/q), (kn/q, d+k″n/q) are nonzero multiples of n/(pq) (numerators ≡ ±q or −q mod p); (kn/q, k′n/q′) and the
second-local analogue are nonzero multiples of n/(qq′); the cross pair has L = pqq′. With ω(n) ≥ 3 all n/L ≥ 2
except L = n = pqq′, which the proof repairs by re-choosing one local; the repair does not create a new close pair.
Correct. Independent search (my own backtracking, not A's recipe): flat offsets exist for all 3 630 pairs (n,p),
30 ≤ n ≤ 3000, ω(n) ≥ 3.
**(iii).** D(s) = u₁ − c, D(s+d) = u₂ − c because s+1, s+d+1 are off the coset (d ≥ 2). Locals: o and o+1 avoid
dℤ because o and dℤ are multiples of n/(pq) ≥ 2. Correct. Evaluated on random members of S(n,p), n ≤ 420: 0 failures;
E(i) (primitive ⇔ u₁ ≠ u₂) by direct shift test: 0 failures.

**Spine Lemma⁺.** G⋄ = {b^{y₀} a b^{y₁} ⋄ a b^{z₀} a b^{z₁} : y₀ − y₁ ≠ z₀ − z₁} is CF (signed one-counter), and ⋄ is
replaced by a CF language by substitution, so the middle stretch with its local equalities E[i,i+2] = a b^y a b^y sits
above the counter. Labels: P is tied to its right endpoint (= s), N and M to their left endpoint (s determined),
H to endpoint pairs within {s,s+1,s+2} × {s+d,…,s+d+2}: O(1) labels per interval per pattern. The local pairs do not
meet the clusters or each other by flatness (distance ≥ 2 between all points, including 0 and d). The wrap cases
(b), (c) are routine: in (c) the cyclic 4-point form is again a signed one-counter condition across the cut, with
the middle stretches substituted. I found no error.

## 2. Corrections

**R1 (overstatement, must be fixed in the summary and Corollary).** The round-8 prompt §2 states the target with
*shift-invariant* label languages: a label (i, A, j) of a grammar derived from one G generates L(A) ∩ (ab*)^{j−i},
independent of n. The DA grammars are not of this kind: P, M, N test positions at offsets k n/q and d + k′n/q, so
the language of a label on an interval of given length depends on n (A says so in §6). Hence Prop. E and the Spine
Lemma⁺ kill S(n,p) as a handle **only in the position-indexed model**, in which n-dependent rules are allowed. In the
shift-invariant model the family is not killed by this report. Correct wording: "S(n,p) is not a handle for the
position-indexed labels target of round 7"; the shift-invariant target (route A8-3) remains open for this family.

**R2 (scope of the width bound).** The bound c₀ is per prime: L(DA_p) for one p. The union over p | n of the families
S(n,p) is covered with width ≤ c₀·ω(n), which is unbounded along n with ω(n) → ∞. So the union family
∪_p S(n,p) is not killed by this report, even in the position-indexed model. (I do not claim it is a handle: a single
pattern covering several p may exist. It is simply not covered by the stated argument.) A should state the
Corollary for each fixed p and record the union bound.

**R3 (minor).** §2's "Check: exhaustive for n ∈ {6,10,12}" and §5 are [computational]; §5 is explicitly coverage
only, and the six (30,5) vectors are correctly flagged. Fine as labelled.

## 3. Attempt to make the argument prove something false

The construction would prove something false if it produced, in the shift-invariant model, O(1) labels for a family
that genuinely requires growth, or if DA were unsound. Soundness is exhaustively confirmed and has a two-line proof.
Applied to decoys: DA patterns certify primitivity, so they cannot accept a power; applied to coPow_p-slices they
give nothing stronger than one chord. No false consequence found. The only overreach is the model (R1) and the union
(R2).
