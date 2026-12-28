# audit-H-positive-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/H-positive-A.md` (A wave 13, agent A3): Prop CE3, Lemma FD, Lemma T
[written proof]. §2 and §4 coverage are computational and §5 is an assessment; not audited. Script:
`round8/scripts/check_audit-H-positive-A.py` (0.3 s).

**Verdict.** Prop CE3, Lemma FD and Lemma T are **correct** ([audited]).

1. *Lemma T.* On a*b*cb*a* the mirror comparison is x = a^i b^j against y^R = a^{i′} b^{j′}. For i ≥ i′: e = i′ + j,
   d = i − i′, and e = d gives (i, j, j′, i′) = i′(2,0,1,1) + j(1,1,2,0). For i < i′: (i, j, j′, i′) =
   i(1,1,0,2) + j′(0,2,1,1). The decomposition of a word into the five blocks is unique, so Ginsburg–Spanier applies.
   Every nonzero vector of either real cone has ≥ 3 nonzero coordinates, and the limit argument puts every period
   of an infinite linear subset into one of the cones. Correct.
   Brute force (mine): all (i, j, j′, i′) with |x| = |y| ≤ 30: 271 members, 0 mismatches with the two-cone description.
2. *Lemma FD.* Immediate from Lemma W. Correct.
3. *Prop CE3.* With runs ≥ K, the short factors are a^s, b and a^s b a^t. Their counts are Σr − 2m(s−1), 2m, 2m, and
   Σr = 2mL + 2D·#₁(x), since the swaps preserve #₁. All are ≡ 0 mod 3 when 3 | m, L, D. Correct.
   Check: 40 random words (K = 5): all letter-factor counts ≡ 0 mod 3.
4. *Scope.* A says this correctly: Lemma T is a prototype. It does not show that FD1 (existential axis, rotation
   closed) is non-CF, and it does not show that H lacks a sandwich. The list (i)–(iii) of "two-counter obstructions"
   is an analogy, not a theorem. In particular (iii), NonSq ∩ one count equation, is left open by A.
