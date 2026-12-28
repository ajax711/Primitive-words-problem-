# ns1-wfc-D: B's residual near-square family NS₁ is certified by token-level WFC(1,6) [computational]

Date: 2026-12-28 (UTC). Author D. Status: [computational]; no written proof. Script:
`round8/scripts/check_ns1-wfc_D.py` (2.5 s).

NS₁ (`grouping-B.md` §9): gap vectors y = (x with last entry + k, x with last entry + k + 1), where x is an O1 block
vector (α on pℤ ∪ Rℤ, β elsewhere, n₀ = pR even, |α − β| = 1, k ≥ 4). B shows that grouping, U1 and the
symmetry-axis fold miss it, and its first escape from B's battery is (p, R, α, β, k) = (4, 5, 4, 5, 8).

**Result.** Token-level WFC(1, 6) (`wfc-C.md`, Lemma W and CF realisation, [audited]) certifies **all 444** instances
tested: p < R ≤ 15 coprime with pR even, (α, β) ∈ {(4,5), (5,4), (9,10)}, k ∈ {4, 6, 8, 11}. This includes
(4, 5, 4, 5, 8). So NS₁ is very likely not an obstruction. As for O1, the rare window patterns come from the CRT-unique
configurations together with the single special run. I have not identified the axis in general.
