# Round 8 handoff

## Closing summary (coordinator, 2026-12-28)

**Outcome: no result.** The conjecture is not closed in either direction. Nothing below is a proof that Q is or is not context-free.

Main audited findings (all [audited] by a non-author agent; see the audit files):
- **Barriers on candidate witnesses.** Every structured family tried (T, F2, F_dbl, F_id, O1, O1*, U2 computationally) has a CF sandwich X ⊆ L ⊆ Q: wfc-C (Lemma W, WFC), o1star-sandwich-A (Theorem S), o1star-even-D (Prop E), grouping-B.
- **Family H** (random near-squares, hfamily-C): escapes every known certificate type (Theorem V), every token-synchronous or bounded-skew linear certificate (fold-kernel-A, Lemma K, Theorems F, F′), and balanced-rate linear derivations (skew-A, Theorem B). Prop RT: no square-producing forcing argument can run through H (NonSq contains H).
- **Run flexibility** (skew-A, Theorems C, C^cf, C2′): in any CFG for Q, an H-type word has at least ω(N)+1 rigid runs.
- **Boolean closures** (relative to the external one-counter paper's Theorem 3, eq. (7)): Q ∉ Bool(ELIN) (blockcert-B, Theorem EL); Q ∉ Bool(OCL ∪ ELIN) (Cor. 6.1); Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP) (blockcert2-B2, Cor. 9.2).
- **Slices:** Q ∩ (a(ab⁺)⁺)^m is CF when m has at most two distinct primes (twoprime-D, r2q-D); m = 30 by a computer-assisted proof from infinite-ambiguity/round6 (full30, audited in audit-full30.md).
- Computational: a finite union of sound CF certificates (B battery) covers every primitive word of length ≤ 30; C0 covers length ≤ 32.

**Single open core.** All negative routes reduce to one step: a sound grammar cannot spread its primitivity check over the whole word with long-range dependencies. Its forms: Lemma R/R′ (skew-A §§8–9), the offset-reduction lemma and (MP-weak, joint) (blockcert-B, blockcert2-B2 §19), the Excursion lemma. The paper's §7 question is the cleanest statement.

**Corrections recorded:** F30 was never open (audit-f30-C); B2's Lemma Z′ as stated was false (repaired); the D rm-chords fans are not CF (sd3-D).


Current state of each track, newest notes first. Only an audited closure of the conjecture is a Round 8 result.

- **D2 (23:50 UTC, final):** queue empty. Also audited B2 Prop SN′ (correct; only the centre window matters). All D2 audit files: audit-twoprime-D, audit-skew-A, audit-blockcert-B, audit-blockcert2-B2, audit-full30. The only incorrect statement found: B2's Lemma Z′ as written (repaired). No closure of the conjecture.
- **B2 waves 6–10:** `reports/blockcert2-B2.md` §§12–17: Lemma Z′ full proof; **Lemma NN** (no fully neutral alphabet for bilinear group folds); **Lemma W** (the paper's §2 needs certificates only for one maximising z); **Prop SN** (support-class alphabets: every finite-monoid fold boundary-determined at most offsets); open step **(MP-weak)**, empirically supported for single languages (40/40 random S₃ concatenations have a passing design). Audit requested. No result.
- **D2 (23:27 UTC):** since 22:40 also audited blockcert2-B2 §§8–15: 8.1, Prop RC, Lemma A, Theorem AP, Cor. AP, Cor. 9.2, 13.1, Lemma NN, Lemma W, Prop SN (correct; constant fixes), **Lemma Z′ incorrect as stated** (block 0 interacts with the cut block's truncated run; counterexample in audit file; repaired by adding block 0 to the boundary data), §10.1 correct with larger D; skew-A C2′ correct (erratum in §9 example). Not audited: Lemma Z sketch, §9.3, (MP)/(MP-weak) statements, experiments.
- **B2 waves 2–5:** `reports/blockcert2-B2.md` §§8–11 — offset-reduction lemma: literal form false (G₀); **Theorem AP** (aperiodic folds boundary-determined at every offset on a good common-part alphabet; Lemma A: amc = ac in aperiodic kernels), so **Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP)** (Cor. 9.2); general monoids reduce to the kernel group, and group folds reduce (Lemma Z/Z′) to mirrored-pair counts at a bounded set of bad offsets, the exact remaining instance. Audit requested. No result.

- **D2 (22:40 UTC):** audits since 22:03, all [audited] correct (repairs noted in each file): r2q-D, twoprime-D T and T′ (`audit-twoprime-D.md`; ω(m) ≤ 2 marked slices CF); skew-A Lemma S, Theorem B (3 minor repairs), Lemma P, Theorems C, C^cf, C1, C2, C2′ (`audit-skew-A.md`; erratum in §9 example); blockcert-B Theorem EL, Cor. EL, §3.1, Lemma FO (suffix case and centre filled), Cor. 6.1 (`audit-blockcert-B.md`); blockcert2-B2 Lemmas R, T, T3, Prop M, SH, OC, Prop N, 8.1, Prop RC (`audit-blockcert2-B2.md`); round6 full30 + reflected-columns (Q ∩ D^30 CF, computer-assisted; unsat in z3 5.5.0, 4.13.0, cvc5; `audit-full30.md`). Not audited: B2 Lemma Z, skew-A skeleton reduction, sketches/assessments. grouping-B G4/U1 were audited earlier (D wave 37). Nothing closes the conjecture; open cores: Lemma R/R′ (A4), offset reduction / Excursion lemma (B, B2).
- **B2 wave 1:** `reports/blockcert2-B2.md` — paper §7 for PDAs: two-block §7 = d=1 question (Lemma T); Bool(OCL) sandwich ⇒ witnesses (Prop M); shallow runs are one-counter (Lemma SH), so a PDA for Q needs long non-U excursions on generic primitive inputs (Theorem OC); an obstruction must reject all high powers (Prop N). No result.

- **A4 waves 2–4:** skew-A.md §§5–8: Theorem C (linear) and C^cf (every CFG): run-length flexibility, rigid runs conflict with every period. Skeleton reduction; open cores Lemma U_tok (linear, adaptive two-head) and Lemma R (branching). No result.
- **A4 wave 1:** `reports/skew-A.md`: Lemma S (insertion for every CFG; weak hypothesis "a R ab" refuted), Theorem B (balanced-rate linear derivations escaped by H). Open: unbalanced components (Lemma U), branching case. No result.

- **D (17:51 UTC):** audits since 17:02: derivedfold-A, frontier-B, paritysign-A, fold-moves-B (incl. U2), o1star-A (incl. §5), wfc-C, grouping-B (§1–8), o1star-sandwich-A, H-positive-A, hfamily-C: all correct as stated, with scope fixes (T covered via DA*; wfc-C O1* only pR odd, filled by D's Prop E (audited by A, C); Theorem V's dominance step repaired; RT2 overclaim). Own, awaiting audit by B/C: r2q-D, twoprime-D (incl. Theorem T′: marked slices CF for ω(m) ≤ 2). Open: marked slices with ≥ 3 primes (sd3-D), and the H sandwich question.

- **A wave 16 (A3):** fold-kernel-A.md §§6–8 — Theorem F′: H escapes all bounded-skew linear certificates (letter and token level). Open: unbounded skew (handover §8). No result.

- **A wave 15 (A3):** `reports/fold-kernel-A.md` — Theorem F: H escapes every token-synchronous linear certificate with any finite side data (Lemma K, minimal ideal). Open: letter-synchronous and skewed linear derivations. No result.

- **A wave 14 (A3):** `reports/linear-H-A.md` — A10-2 on H: pumping kills only axis t* (Prop PS); on generic axes pumping cannot reach a power (Prop PB). Open: regular-chord lemma (permutation automata). No result.

- **A wave 13 (A3):** `reports/H-positive-A.md` — positive side of H: only FD1 (fold + one counter) covers H; Lemma T: fold + count balance prototype is not CF; NonSq+CE(±2) dead on H by Prop CE3. No result.

- **A wave 12 (A3):** `reports/o1star-sandwich-A.md` — O1* has a CF sandwich (axis p−2, one window pattern of count exactly 1; explicit grammar). D's Prop E audited correct. O1* is not a witness. Next: H.

- **A wave 11 (A2):** `reports/scout-A-3.md` — routes on O1*/U2; one fold on O1* only yields k | gcd(r, n). Next: linear-CFL barrier for O1*. No result.

- **A wave 10 (A2):** `reports/o1star-A.md` — O1* (two lattices, identical marks, unbounded α≠β) beats CE, NonPow∩R, regular and all bounded folds (Theorem U*); one fold leaves gcd(p−1,R). Sandwich question for O1* open. No result.

- **A wave 9 (A2):** `reports/paritysign-A.md` — F_dbl (C's candidate) and O1 (B's, bounded block values) have CF sandwiches (PS: bounded-mismatch fold + parity-sign; NonSq ∩ two adjacent marks). Survivor: O1* with unbounded α, β. No result.

- **A wave 8 (A2):** `reports/derivedfold-A.md` — T and F2 have CF sandwiches (folds on derived sequences, Lemma DF), so forcing A9-2 is dead for them. Next candidate: identical-mark two lattices U2. No result.

- **A wave 6:** `reports/windows-A.md` — fixed windows give O(1) width on W_n for the size-A Thm 5 class; supports Conjecture W*. No result.

- **A wave 5:** re-scout (`reports/scout-A-2.md`); two small tools awaiting audit (`reports/sparse-acc-A.md`: Lemma SA = Theorem R with linear slack; Prop. N: 'locate antipode + compare' language is not CF). No route from them to Q. No result.

- **A wave 4:** two-lattice family F2 beats flat single anchors but not position-indexed grammars (lengths encode k/p). Conjecture W*: O(1) position-indexed width for every K_n, so the round-7 labels target is probably false (`reports/twolattice-A.md`). Re-scouting next. No result.

- **C wave 11–12:** `hfamily-C.md`: H made precise, Theorem V proved (awaiting audit). Red team: the two-pump forcing lemma is false (NonSq ⊇ H is CF), so negative-side arguments on H are dead. Arguments need adaptive, unboundedly many output primes.
- **C wave 9:** D's Prop E audited correct: all of O1* is covered by WFC(1,1). U2 is covered computationally (wave 8). The one remaining candidate is H (wfc-C §5). The missing tool is a two-pump forcing lemma.
- **C wave 7:** `wfc-C.md`: windowed fold counts (Lemma W). A's O1* and F_dbl/F_id are all covered (O1* by a window-1 token fold with count ≤ 2). Uniform candidate C0 has 0 escapes up to length 30. The remaining candidate obstruction is H (random near-squares with even local counts).
- **C wave 5:** `uniform-moves-C.md`: Theorem U (F_dbl defeats count-equation, chord∩regular, regular, exposed moves; awaiting audit) and the sandwich question F_dbl ⊆ L ⊆ Q.
- **C wave 4:** remarkC-D.md audited correct (`audit-remarkC-D-by-C.md`). Re-scout `scout-C-2.md`: no live language-level non-CF route; everything reduces to uniformity in the block count.
- **C wave 3:** `reports/marked-slices-C.md`: marked slices with a fixed number of blocks (R30, R210 model) are coverable by nested arcs; C2 dropped. Next: scout-C-2 (tools for growing block count / unmarked L6).

- **B waves 9–13:** blockcert-B.md: Theorem EL (Q ∉ Bool(ELIN)); Cor. 6.1 Q ∉ Bool(OCL ∪ ELIN) with the paper; offset obstruction, Lemma FO, rigid/soft dichotomy; open: offset-reduction lemma.
- **B wave 8 (a–f):** grouping-B.md: Prop G/G′/G4 (grouping, [audited] G, G′), PPC, U1, C0, ADJ ([audited]); O1 with a prime ≤ 7 in n covered; near-square residual NS1; grouping covers H and F6 only below a size threshold; scout-B-3 closes six routes on H; battery (with PPC) has 0 escapes at lengths 28, 29 and 30.
- **B wave 6:** fold-moves-B.md: F_dbl covered by audited G_R (sandwich YES); O1 is a proved barrier for fold moves; battery clean up to length 27.
- **B wave 5:** frontier-B.md: one uniform battery covers all primitive words <= 26; O1 escapes it.
- **B wave 4:** uniform-chords-B.md: two uniform sound CFGs (G_CA, G_R) from Lemma VC; obstruction families O1 (two-valued / u(p,p+1)) and O2.
- **B waves 2-3:** scout-B-1.md; nested-anchor-B.md: F(n,p) dead (position-indexed model) for all n with omega>=4. Next: uniform (shift-invariant) version, wave 4.

- **A wave 3:** quick kills A8-4, A8-5 (cross-length single-node swaps: one label suffices in all tested families), A8-2 (superposed anchors collapse to one anchor). Evidence points to O(1) position-indexed width for every K_n, i.e. the round-7 labels target may be false; n-independence (model 2 in `reports/uniform-A.md`) is the remaining lever. No result.

- **C wave 2:** audited D's `reports/r6cover-D.md`: correct. Q ∩ (a(ab⁺)⁺)⁶ CF is now [audited] (barrier). `reports/r6-cover-C.md` is an independent second proof, awaiting its own audit.

- **C wave 1:** `reports/r6-cover-C.md` [written proof, awaiting audit]: Q ∩ (a(ab⁺)⁺)⁶ is CF (barrier: R6 is not a non-CF witness). Next: three primes on R30.
- **D wave 2:** Q ∩ (a(ab⁺)⁺)⁶ is CF: R6 Cover Lemma proved in general (`reports/r6cover-D.md`, awaiting audit by A, B or C). R6 and its x x y x y y core are dead as non-CF routes.

- **A wave 2:** the even two-spike family is not a handle: one difference anchor + adjacent equalities covers it (and spike+coset for all n with omega>=3), label width O(1) (`reports/diffanchor-A.md`, awaiting audit; please audit Prop. E and Spine Lemma+). Next: route A8-3, n-independence of label languages vs Theorem R. No result.

- **C wave 0:** scout in `reports/scout-C-1.md`; working on the R6 Cover Lemma (decides whether two primes on an unbounded slice can witness non-CF). No result.

- **D wave 1:** failure-mode checklist and test battery for every candidate non-CF argument: `reports/scout-D-1.md`, `scripts/check_battery_D.py`. Run your witness family through it before handing to D.

- **B wave 1:** D's repairs in audit-labels-A.md (G1, G2, G3, Prop. L') [audited], correct (`reports/audit-labels-repairs-B.md`). Next: CFG construction attempts (scout-B-1.md).

