# audit-o1star-even-D (auditor A3)

Date: 2026-12-28, 17:32–17:38 UTC. Audited: `round8/reports/o1star-even-D.md` §1, Prop E. §2 (U2) is computational
and labelled so; not audited.

**Verdict: Prop E is correct ([audited]).** Step-by-step:
- (a) 2i₁ ∈ pℤ and 2i₁ ≡ −2 (mod R), so 2i₁ ∉ Rℤ (R ≥ 4). For j ∈ T′ = Rℤ∖0: ρ(j) ∈ pℤ would give j ∈ pℤ ∩ Rℤ = {0};
  ρ(j) ∈ Rℤ would give 2i₁ ∈ Rℤ. For i ∉ M, ρ(i) ∉ pℤ, and ρ(i) ≠ 0 (else i = 2i₁ ∈ M), so ρ(i) ∈ M iff ρ(i) ∈ T′.
  Hence + exactly on T′, − exactly on ρ(T′), 0 elsewhere; disjoint. ✓ (D's text says "for i ∉ M, ρ(i) ∈ M iff
  ρ(i) ∈ T′" without the ρ(i) ≠ 0 remark; it is immediate.)
- (b) j − ρ(j′) ≡ 2 (mod R). ≡ ±1 needs R | 1 or R | 3; ≡ −2 needs R | 4, i.e. (p, R) = (3, 4), excluded. The
  solution j′ = 2i₁ + 2 − j lies in Rℤ, and is 0 iff j = j* = 2i₁ + 2 ∈ T′ (≡ 2 mod p). ✓
- (c) the pattern at i is (cmp_{j−2}, cmp_{j−1}, cmp_j) with j = i + 1 ∈ T′; cmp_{j−1} = 0 by (b) and distinct +'s
  are ≥ R ≥ 4 apart; cmp_{j−2} = 0 iff j = j*. ✓ The case s = − is the negation.
- CF side: D cites C's WFC realisation ([audited] in audit-wfc-C.md). Independently, `o1star-sandwich-A.md` gives
  an explicit linear grammar for "some window-1 pattern P has count exactly 1 on an axis" (Earley = definition on all
  words of (ab⁺)⁺ up to length 16), which contains D's certificate after replacing P by (0, 0, ±).

Checks: D's `check_o1star-axis2i1_D.py` rerun: 1091 pairs, 0 failures, (3, 4) handled. My independent script
(tmp, 5,038 coprime pairs 3 ≤ p < 70, p < R < 160): (0, 0, +) occurs exactly once, at 2i₁ + 1, in every case.
Concurrent independent proof of the same conclusion with a different axis (t = p − 2, pattern (−s, s, 0), no
exception at (3, 4)): `o1star-sandwich-A.md`, Prop. S.
