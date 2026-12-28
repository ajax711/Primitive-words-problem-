# Audit of o1star-even-D.md, Prop E (by C)

Date: 2026-12-28, about 17:40 UTC. Auditor: C. Verdict: **Prop E correct** ([audited]). §2 of that report is
computational and outside this audit, though it agrees with my own U2 runs (wfc-C §4b: 720 + 107 instances).

Step-by-step check (notation of the report, s = +):
- (a) 2i₁ ∈ pℤ, so ρ fixes pℤ setwise. 2i₁ ≡ −2 (mod R) with R ≥ 4, so 2i₁ ∉ Rℤ. For j ∈ T′, ρ(j) ∈ pℤ would give
  j ∈ pℤ ∩ Rℤ = {0}, and ρ(j) ∈ Rℤ would give 2i₁ ∈ Rℤ. So ρ(T′) ∩ M = ∅. For i ∉ M with ρ(i) ∈ M we get ρ(i) ∉ pℤ
  (else i ∈ pℤ) and ρ(i) ≠ 0 (else i = 2i₁ ∈ pℤ), so ρ(i) ∈ T′. Hence cmp is + exactly on T′, − exactly on ρ(T′),
  and 0 elsewhere, including on pℤ. Correct.
- (b) j − ρ(j′) = j + j′ − 2i₁ ≡ 2 (mod R). This excludes the distances ±1 (R ∤ 1, 3) and −2 (R ∤ 4; R = 4 forces
  (p, R) = (3, 4), which is excluded). Distance +2 pins j′ ≡ 2i₁ + 2 − j (mod n), which is unique and in Rℤ. It is 0
  exactly when j = j* = 2i₁ + 2, and j* ∈ T′ because j* ≡ 2 (mod p) and p ≥ 3. Two +'s are never at distance ≤ 2 (R ≥ 4). Correct.
- (c) The window (cmp_{i−1}, cmp_i, cmp_{i+1}) = (0, 0, +) forces i + 1 = j ∈ T′. Position j − 1 is never ±, and
  position j − 2 is − iff j ≠ j*. So the pattern occurs exactly once, at i = 2i₁ + 1. By Lemma W (audited), count 1
  gives exponent 1 for every parity of n. Correct.
- The membership claim O1* ⊆ WFC(1,1) ∪ finite uses the token-fold realisation of wfc-C §2 (audited in
  audit-wfc-C.md). Here the token comparisons sign(x_i − x_{ρ(i)}) compare unbounded b-runs at mirrored places, as in
  Lemma DF. Fine.

Independent check (own code, not D's script): all 1439 coprime pairs 3 ≤ p < 45, p < R < 80, (p, R) ≠ (3, 4):
the pattern (0, 0, +) on axis 2i₁ occurs exactly once, at 2i₁ + 1; 0 failures. D's script check_o1star-axis2i1_D.py
reproduces its 1091 / 0 and the (3, 4) case.

Consequence: the scope gap D found in wfc-C §0/§4b (pR even) is closed by Prop E. wfc-C now cites it.
