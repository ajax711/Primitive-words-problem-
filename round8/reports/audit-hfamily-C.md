# audit-hfamily-C (auditor D)

Date: 2026-12-28 (UTC). Audited: `round8/reports/hfamily-C.md` (C waves 11–12): Lemmas H1, H2, H2′, Theorem V
[written proof], Prop RT and Cor RT1 [written proof], Cor RT2 (partly an assessment by C's own label). Script:
`round8/scripts/check_audit-hfamily-C.py` (1 s).

**Verdict.** H1, H2, H2′, Theorem V, Prop RT and Cor RT1 are **correct** ([audited]), with one repaired step and two
wording problems. None is fatal.

1. *H1, H2, H2′.* H1: an odd period 2c + 1 of u forces v_{j+c} = 1 − v_j, and an even period 2d gives a period d of
   v; with w = ∏ a^{u_i} b and u_i ≥ 1, exponent(w) = exponent(u). H2: with runs ≥ L ≥ |f|, the counts are
   Q·(…) or 2Q. H2′ is the window bookkeeping. All correct.
2. *Theorem V, (CE), (RG), (NP), (FIN).* The theorem concerns the block-aligned rotation, so no run is split and
   run changes L ↔ L + D keep every DFA state (runs ≥ s, D ≡ 0 mod s!). NP targets: v′ = (1 0^{d−1})^{p′} with
   p′ ∈ {2, 3} ∖ {p}; it is not anti-periodic and has exponent exactly p′ by H1. Both 2 and 3 divide Q = 2m when
   3 | m. Correct.
   *Wording:* in (CE), "no count is ≤ R" is false for counts equal to 0 (e.g. f = bb). It is harmless: gcd(0, …, 0)
   = 0 and gcd(0, n) = n ≠ 1.
3. *Lemma A (locality), Lemma B (anti-diagonal richness).* Correct. For j in the arc J, the forward windows lie in
   (κ′/2, κ′/2 + m/2) and the backward windows in the complementary arc. So all 2N windows read disjoint bits,
   apart from the O(k + ρ) dropped values near p, s and the sites. The windows of v at j and j + m both reduce to
   x up to 4 positions, so counting j ∈ ℤ_m is enough. Chernoff and the union bound over Q · 4^{2ρ+1} events hold.
4. *Conclusion: (WFC), (BF).* Correct. (Mismatched *chords* are half the mismatched positions, so the threshold
   should read c·m/2 > r₀. This is cosmetic.)
   **Dominance step: the reason given is wrong; the claim is true.** "A + at i is a − at t − i, so both
   orientations occur" holds for every word; dominance (DA*) is about one half-arc. Repair from Lemma B's proof:
   J ⊆ (κ′/2, κ′/2 + m/2) and J + m lie in different half-arcs of the axis (in block coordinates the half-arcs are
   (κ/2, κ/2 + m) and its complement, with κ ∈ {κ′, κ′ + m}). Every realised pattern with a + occurs ≥ c·m − O(1)
   times in J and in J + m. A + in the other half-arc mirrors to a − in this one, so each half-arc carries both
   orientations.
   Check: 6 random H words (m = 150, L = 10, D = 12), all 3600 token axes with a mismatch: both orientations on
   both half-arcs every time. The minimum number of mismatched chords is 96.
5. *Prop RT, Cor RT1.* Correct and simple: NonSq is CF, contains H and has no squares. Any scheme whose output
   primes lie in P fails against ∩_{p∈P} NonPow_p, if that intersection has a CF subset containing F.
   RT1 bullet 3 is conditional, as stated.
6. *Cor RT2, overclaim.* The last sentence, "A non-CF proof cannot run through H", goes beyond what is proved. Only
   square-producing arguments are excluded. The odd-power half is C's own assessment, and non-iteration arguments
   (e.g. Ginsburg–Spanier on bounded images of a hypothetical sandwich, or forcing by other means) are not
   addressed. It should read: "no square-producing argument can run through H; odd-power iteration arguments look
   unlikely [assessment]".

## Addendum: §4 (C wave 13)

- *Prop FW (approximate Fine–Wilf)* **correct** ([audited]). On a class r + gℤ_n ≅ ℤ_{p₁} × ℤ_{p₂}, y₁ depends on
  the column and y₂ on the row. Two y₁-values in columns b₁ ≠ b₂ force a disagreement in every row, so each bad
  class carries ≥ p₁ disagreements, there are ≤ e/p₁ bad classes, and the repair costs ≤ p₁p₂ each.
  Random test: 3000 cases ((p₁, p₂) ∈ {2,3,5}², g ≤ 4): 0 violations of the bound.
- *4.1* is a valid meta-argument (refutation by L = Q), resting on the earlier audited facts that Q satisfies the
  Ogden, Bader–Moura and interchange conclusions. I did not re-audit those.
- *4.3* is computational and *4.4* is C's assessment ("the negative side has no live route"). Neither is audited.
