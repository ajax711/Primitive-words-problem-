# audit-linear-H-A (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/linear-H-A.md` (A wave 14, agent A3): Prop PS and Prop PB [written
proof]. §1 (standard facts), §2–3 checks and §4 (regular-chord lemma, an assessment) are not audited. Script:
`round8/scripts/check_audit-linear-H-A.py` (0.2 s).

**Verdict.** Prop PS and Prop PB are **correct** ([audited]) under A's hypothesis that the derivation is *faithful*.
That hypothesis is the whole scope. It holds for the run-comparison grammars of Rounds 7–8, but not for arbitrary
linear grammars, and A says so.

1. *Prop PS.* On t* = s₁ + s₂ + 1 the chords (s₁, s₂ + 1) and (m + s₁ + 1, m + s₂) join value-0 runs (x[s₁] = x[s₂+1]
   = 0, x′[s₁+1] = x′[s₂] = 0). Raising all four by D turns both sites of both halves into 11, so the run vector
   becomes (y, y).
   Pump existence: the spine emits the matched chord in ≥ L/c ≥ N steps, so a repeat exists, and faithfulness
   makes it symmetric (|v| = |x|, in runs A and t − A). D ≡ 0 mod (cN)! makes D/p an integer. The two repeats lie on
   disjoint spine segments and pump independently. Correct.
   Check: 12 random H vectors (m = 60…170): the two pumps give a square every time.
2. *Prop PB.* With in-run faithful pumps (exponents ≥ 1), symmetric pumps keep g_A = r_A − r_{t−A} and one-sided
   pumps on the longer run keep its sign. So sign(g′) = cmp^t, and a period of r′ is a period of cmp^t. Correct.
   Check: in the same 12 vectors the only axis with a periodic cmp^t is t* (A's script found the same on 9 words).
3. *Scope.* PS and PB say: pumping faithful fold derivations kills only the axis t*. They say nothing about skewed
   or token-spanning pumps, and nothing about A10-2 itself, which stays open. The regular-chord lemma (§4) is a sketch
   with a stated gap (permutation automata), and A labels it correctly.
