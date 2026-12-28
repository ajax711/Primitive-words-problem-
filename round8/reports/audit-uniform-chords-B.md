# audit-uniform-chords-B (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/uniform-chords-B.md` (B wave 4): Lemma VC, Corollary VC and the
soundness of the grammars G_CA, G_R [written proof]; coverage/census [computational]; O1, O2 [assessment].
Script: `round8/scripts/check_audit-uniform-chords-B.py`.

**Verdict.** Lemma VC, Corollary VC and soundness of G_CA and G_R are **correct** ([audited]). Nothing here is a
lower bound, and B claims none.

1. *Lemma VC.* D_{i+d} = x_{i+d} − x_{c−i−d} = x_i − x_{c−i} = D_i for a period d, so every V_v is a union of
   ⟨d⟩-cosets of size k = n/d. Correct.
2. *Corollary VC.* D_{c−i} = −D_i, so each mismatched chord contributes exactly one index with D > 0, and
   Σ_{v>0}|V_v| = r. (a) k | 1 is impossible for k ≥ 2. (b) Two chords with different |D| give two nonempty
   classes, each a multiple of k; k | r, r prime ⇒ k = r, so the two classes have total ≥ 2r > r. Correct.
3. *G_CA soundness* (read rule by rule): N0 = a b^y N0 a b^y (matched chords), Z = a b^t · Neq · T1 · a b^t
   with Neq = b^e a b^{e'} (e ≠ e', both ≥ 1) and T1 = b^{y₁} N1 a b^{y₁}; so the two chords (t + e | t) and
   (e' + y₁ | y₁) are the only mismatched ones, adjacent, with excesses e ≠ e' (the other three placements are
   the same up to side). With or without centre gap C and far gap F the nest is exactly the chord system of the
   reflection i ↦ c − i of ℤ_n (centre and far gap are its fixed points). Corollary VC(b) with r = 2 applies.
4. *G_R soundness.* N_{k,f}: matched chords keep k; X consumes one mismatched chord (excess b⁺ on one side);
   Z consumes the designated adjacent pair and clears the flag; N_{0,1} has no terminating rule, so for r ≥ 2 the
   designated pair is always placed. Hence exactly r ∈ {1, 2, 3, 5, 7} mismatched chords, with an unequal pair when
   r ≥ 2: Corollary VC. Correct.
5. *Reruns and an extra test.* B's scripts: G_CA ≤ 14: 6308 accepted, 0 non-primitive, coverage 11 322/11 322, Z
   60/60; G_R ≤ 12: 3532 accepted, 0 non-primitive, coverage 3988/3988. Mine: every u^k with u starting with a,
   |u| ≤ 11, k ∈ {2, 3, 5, 7}, |u^k| ≤ 44 (4412 non-primitive words, beyond B's exhaustive range): 0 accepted by
   either grammar (25 s).
6. Scope (agree with B): the CF fragment described in §4 is a fragment of certificates, and O1/O2 are families
   outside that fragment, not outside every CFG. Failure mode F11 of `scout-D-1.md` applies if anyone turns O1/O2
   into a lower bound: the step "a CFG must use value classes" is exactly what is unproved.
