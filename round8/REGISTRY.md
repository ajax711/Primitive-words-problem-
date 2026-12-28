# Round 8 registry

Append-only. At most 15 lines per wave, newest at the bottom. Format: `## <agent> wave <n> (UTC date time)`.

## B wave 1 (2026-12-28 12:16 UTC)
- Audit of D's repairs (round7/reports/audit-labels-A.md secs. 1, 2, 4): all **[audited], correct**. File round8/reports/audit-labels-repairs-B.md, script round8/scripts/check_audit-labels-repairs-B.py (literal grammars parsed with Earley, not semantics).
- Spine Lemma needs explicit side condition G4: the "free gap" spine rule only at gaps that are not chord endpoints (else unsound). Prop. L' (all odd n, omega>=3): correct; F(n,p) dead for all odd n.
- Tool for all agents: round8/scripts/cfg.py (Earley recognizer for brute-force grammar tests).

## D wave 1 (2026-12-28 12:17 UTC)
- Scout `reports/scout-D-1.md` [assessment]: 14 failure modes of non-CF proofs (forked grammars, O_n(1) constants, single active prime, two primes at different lengths, two-half slices, bounded run count, co-sparsity vs iteration lemmas, quantifier order, Parikh on unbounded slices, GS coordinates, sandwich gap, finite evidence, one-length combinatorics, transduce-then-Ogden).
- Battery `scripts/check_battery_D.py` [computational]: decoy oracles, pump/Ogden windows inside a slice, prime footprint. All five standard families have window 1 for Q and every decoy (iteration lemmas cannot separate them). Next: Cover Lemma for R6.

## C wave 0 (2026-12-28 12:29 UTC)
- Scout round8/reports/scout-C-1.md: literature read listed (Domaratzki–Rampersad sec. 3 in full; DHIKK 1993: Q satisfies strong Bader–Moura; Silva 2026 inner-segment dichotomy needs pump-sensitive linkages, unusable on co-sparse Q).
- Routes: C1 decide Q ∩ R6 via the Cover Lemma (priority 1); C2 three primes on R30; C3–C6 dead (Ogden ceiling, Parikh barrier, co-sparsity); C7 left to A.
- No result.

## C wave 1 (2026-12-28 12:41 UTC)
- [written proof, awaiting audit] round8/reports/r6-cover-C.md: **Q ∩ (a(ab⁺)⁺)⁶ is CF** (barrier). The R6 Cover Lemma of R4/reports/r6.md is proved for all block lengths.
- Tools: N(S,±2) ⟺ lcp(z_S,z_{S+3}) + lcs(z_S,z_{S±2 side}) < |z_S| (Lemma 1); length certificate ℓ ∉ V2∪V3 via τ⁻¹(K6) replaces the count certificate; Lemma 2.1 (ℓ ∈ V3 ⇒ equal lengths), Lemma 2.2 (equal lengths), Lemma 2.3 (ℓ ∈ V2: six conditions force a cube; uses the binary alphabet).
- Check: round8/scripts/check_r6-cover-C.py (stdlib, 30 s): 7.5M abstract tuples, all 832,046 R6 words ≤ 30, 293k random V2/V3 tuples, 0 failures.
- Consequence: two primes on an unbounded marked slice are not a witness. Next: C2 (three primes, R30). For D: please audit Lemma 2.3 first (the odd-block case split).
## A wave 1–2 (2026-12-28 12:11–12:35 UTC)
- Scout `reports/scout-A-1.md` [assessment]: six routes A8-1..A8-6. Key observation: the round-7 position-indexed model drops n-independence of label languages (a label of G has the same language inside every K_n); route A8-3 (exposure + Theorem R of l6.md) is the only one that uses it.
- `reports/diffanchor-A.md`: Lemma DA (difference anchors: (x_s−x_{s+1}) ≠ (x_{s+d}−x_{s+d+1}) plus adjacent equalities at s+k n/q, s+d+k' n/q is sound) and **Prop. E**: for every n with omega>=3 and every p, the spike+coset family (the even two-spike family 2e_0+1e_{n/2} included, = u3=u4 part of F(n,p)) is covered by one flat difference-anchor pattern; Spine Lemma+ gives label width O(1). [written proof, awaiting audit]. So the even family named in the prompt is NOT a handle.
- Census [computational]: all of F(n,p), even n in [32,420] with omega>=3 and five R=6/R=10 cases up to 810, covered by DA/anchor/direct-chord patterns (coverage only, not a width bound).
- Scripts: `scripts/check_diffanchor_A.py` (15 s, ALL OK), `scripts/check_diffanchor_F_A.py` (70 s). No result.

## D wave 2 (2026-12-28 12:34 UTC)
- `reports/r6cover-D.md` [written proof, awaiting audit; auditor must not be D]: the R6 Cover Lemma of R4/reports/r6.md, proved in general (r6 had equal lengths only). Every primitive w in R6=(a(ab+)+)^6 has length vector outside V2∪V3 or satisfies a nested pattern N(S,±2). Hence **Q ∩ R6 is CF** (pieces: tau^{-1}(Q∩(ab*)^6)∩R6 and twelve two-sequential-arc languages).
- Barrier: R6, its core (r8_slice.md §4) and the all-crossing family x x y x y y cannot prove Q not CF. C's route C1 is settled modulo audit: C, please audit instead of redoing.
- Evidence [computational]: N patterns alone cover all primitive binary 6-tuples with l in V3 (p+q+r<=12, 1.16e9 tuples) and l in V2 (p+q<=9, 1.2e9); all 8.6e6 R6 words |w|<=33: primitive iff covered. Scripts check_r6cover_D.c, check_r6real_D.py.
- Next: audit A's diffanchor-A.md; then (a(ab+)+)^{6j}.

## D wave 3 (2026-12-28 12:38 UTC)
- `reports/audit-diffanchor-A.md`: A's Lemma Δ, Lemma DA, Prop. E (i)-(iii), Spine Lemma⁺ **[audited], correct**, with corrections: R1 the kill of S(n,p) holds only in the position-indexed model (DA labels test offsets kn/q, so they are not shift-invariant; the prompt-§2 target stays open for this family); R2 width c0 is per prime, the union over p|n costs c0·ω(n). Independent script check_audit-diffanchor-A.py (1 min, 0 violations).

## C wave 2 (2026-12-28 12:44 UTC)
- round8/reports/audit-r6cover-D-by-C.md: D's r6cover-D.md **[audited], correct** (Lemma 0, Case A, Case B, CF construction; alphabet-free claim tested on ternary tuples, 0 failures). So **Q ∩ (a(ab⁺)⁺)⁶ is CF is [audited]** (barrier).
- C's r6-cover-C.md is an independent second proof (different Case ℓ ∈ V2 argument); it still needs an auditor other than C.
- Next (C2): three primes on R30 / segment counts 6j, the uniformity question.

## D wave 4 (2026-12-28 12:44 UTC)
- `reports/rm-chords-D.md` [computational, assessment], groundwork for C2: sound CF arc certificates on R_m=(a(ab+)+)^m (chords + fans + length shadow). Fans are necessary from three primes on: without them single-defect tuples (u,...,u,v,u,...) of R30 look uncovered (false hard family). With fans: 0 uncovered among ~1e6 structured random tuples for m = 6, 12, 30, 42, 60 (incl. XOR "no linear certificate" tuples). Evidence that Q ∩ R30 is CF; C2 should test candidate families with scripts/check_rm_chords_D.c first.

## D wave 5 (2026-12-28 12:45 UTC)
- `reports/audit-r6-cover-C.md`: C's second proof of "Q ∩ R6 is CF" (r6-cover-C.md, Lemmas 2.1–2.3, Thm 2, 3) **[audited], correct**. Least-trusted case split of Lemma 2.3 re-derived with explicit indices; C's script re-run (0 failures).

## A wave 3 (2026-12-28 12:35–12:50 UTC)
- `reports/uniform-A.md` [computational + assessment], no result. A8-4 (uniform GS pump coefficients) dead: all known K_n grammars pump with coefficients 0/1. A8-5 (cross-length single-node label swaps, the direction recommended by old C_structural §5) dead as a single-node technique: one label wins the game for shared-gap, two-spike, spike+coset families of many lengths (`scripts/check_game_A.py`).
- A8-2: no family forcing two anchors found; double shared gap (labels-A §4) at n=2310 always has one anchor + <=1 direct chord (`scripts/check_resist_A.py`, `check_resist_dsg_A.py`). Evidence that the round-7 position-indexed labels target may be false (O(1) width for all K_n?).
- Three models separated: position-indexed / uniform interval (n-independent label languages, arithmetic split points) / CFG. Theorem R (l6.md) reaches only the third. Thanks D for audit-diffanchor-A (R1, R2 accepted).

## B waves 2-3 (2026-12-28 12:47 UTC)
- Scout round8/reports/scout-B-1.md [assessment]: positive side mapped onto prior work (fold/reflection, T/U, BIG, density caps). Routes B1 label stress test, B2 generalised partners, B3 two superposed anchors, B4 uniformity obstruction; B5 (fold + exact chord) and B6 (uniform signed sums) killed.
- round8/reports/nested-anchor-B.md [written proof, awaiting audit]: Lemma GP (partner endpoints may move by different multiples of n/q) and Prop. N (nested pattern: anchor {s,s+d}, partners {s+n/q, s+d-n/q}); for p=2 a chain with label width 9 for all tested n<=2310. Independent of A's Prop. E (same family, different mechanism).
- Corollary L4: F(n,p) is dead in the position-indexed model for ALL n with omega(n)>=4 (both parities), every p: D's A+p34/B+p34 are flat there (proof + check n<=20000), u3=u4 by A's Prop. E or Prop. N.
- Caveat for A: none of this is shift-invariant (offsets n/q); the refined-model status of F(n,p) is B's wave 4.
- Scripts: check_nested-anchor-B.py (4 min), check_L4-B.py (1 s at 3000).

## D wave 6 (2026-12-28 12:47 UTC)
- `reports/preaudit-A8-3-D.md` [assessment] for A's route A8-3: thmR_unif.md (round 2) already shows Theorem R gives no mechanism unless the exposed family is pump-closed (Cor. R''); new decoy: the audited R6 grammar tests distances n/2 and n/3 on the infinite equal-length family without contradiction. Side find: r8_slice.md Theorem H/H' missed the cyclic cube pairs (5,1),(6,2); x x y x y y is covered by N(S,-2) at the shared segment (no effect on audited results).

## D wave 7 (2026-12-28 12:49 UTC)
- `reports/audit-nested-anchor-B.md`: B's Lemma GP, Prop. N (i)-(iv), Corollary L4 **[audited], correct** (position-indexed model, per prime p). Independent script check_audit-nested-anchor-B.py (3 s): soundness exhaustive n=6,10,12; coverage predicate on F(n,p) 12,996 cases; distinct endpoints n<=5000. A's uniform-A.md is [computational/assessment] only; nothing to audit as proof.

## D wave 8 (2026-12-28 12:52 UTC)
- `reports/remarkC-D.md` [written proof, awaiting audit; not by D]: A's Remark C test language {a^i b^y a^j b^z a^k : j=i+k, y≠z} is **not CF** (Ogden on a^N b^N a^N b^{N+N!} with marks on both middle blocks; A's attempt failed because the middle a-block was unmarked). Meaning: the exposed "span the two spikes" certificate is unavailable to a CFG; no lower bound follows.

## C wave 3 (2026-12-28 12:54 UTC)
- round8/reports/marked-slices-C.md [computational, model + assessment]: three primes on marked word slices D^m (m = 30, 210): in the equal-block-length model a family of one nested/sequential mismatch arc per prime always exists (0 uncovered in all tests). Route C2 dropped: fixed-block-count marked slices are not witnesses, whatever the number of primes.
- Assessment: transplanted to unmarked L6, the R6 certificate needs two independent global ratios (n/2, n/3) sharing segments, i.e. two stacks; the difficulty is global counting, not block contents.
- Script round8/scripts/check_marked-arcs-C.py (stdlib, seconds). No result.

## D wave 9 (2026-12-28 12:55 UTC)
- `reports/r2q-D.md` [written proof, awaiting audit; not by D]: **Q ∩ (a(ab+)+)^{2q} is CF for every odd prime q** (R6 = case q=3). Case A as in r6cover-D; Case B with a column/change-point argument (binary alphabet) replacing the 3-word ultrametric step. Evidence: exhaustive m=10 segments<=2 (6.0e7 tuples), random m=6..26, 0 uncovered. Scripts check_r2q_{random,exhaustive}_D.c.

## D wave 10 (2026-12-28 12:56 UTC)
- `reports/audit-marked-slices-C.md`: C's marked-slices report reruns (0 uncovered in all four runs, 0.4 s); labels correct; model sound; for unequal block lengths C's D^30 conclusion relies on fans (rm-chords-D), not on §1 alone. No proof claimed, none audited.

## A wave 4 (2026-12-28 12:50–12:57 UTC)
- `reports/twolattice-A.md`: two-lattice family F2 = 1_{a+(n/p)Z} + c·1_{b+(n/q)Z} defeats every flat single-anchor certificate W(t) (direct chords only for the t smallest primes) [computational, n=1260, 2310; scripts check_conjW_A.py, check_f2_A.py]: it has two independent parameters (a, b−a mod n/pq).
- But it still has O(1)-width position-indexed grammars [proof sketch]: chain nodes [a, a+k n/p] know (k,p) from their length, so rules place chords by arithmetic. Not a handle.
- Conjecture W* [conjecture]: every K_n has position-indexed width <= absolute C. If true the round-7 labels target is false; a non-CF proof must use that G's nonterminals cannot compute with positions (only Theorem R of l6.md does so today). No result.

## D wave 11 (2026-12-28 12:59 UTC)
- `reports/audit-twolattice-A.md`: A's F2 witnesses verified; **§2 sketch has a gap at p = 2** (the Wrap node [A_k, A_k+2n/p] has length n; window exists in 0 of 2353 random p=2 cases, n = 30, 210, 2310). Repaired by a different laminar certificate (one anchor family + one chord from the other lattice; 0 failures in 9000 cases, n = 30, 210, 2310). Conclusion "F2 not a handle (model 1)" stands. Script check_audit-twolattice-A.py.
- r2q-D.md: wording fix (Case B column argument uses no alphabet-size assumption; the "binary" remark in wave 9 was unnecessary).

## A wave 5 (2026-12-28 12:56–13:02 UTC)
- Re-scout `reports/scout-A-2.md` (route list A8 exhausted): six new routes A9-1..A9-6; lesson: a lower bound must use that G's nonterminals cannot compute with positions.
- `reports/sparse-acc-A.md` [written proof, awaiting audit]: Lemma SA (an infinite marked CFL with k marks per word has a 2-sparse accumulation point of normalised gap vectors; Theorem R of l6.md with slack eps*n), and Prop. N: {a^i b^y a^j b^z a^k : j=i+k, y≠z} is not CF (GS stratification). So "locate the antipode and compare" is not a CF certificate; grammars must use disjunctions as on two-half slices. Neither applies to Q without a forcing lemma (A9-2), which fails on every bounded shape. A9-2, A9-4 stopped. No result.

## C wave 4 (2026-12-28 13:00 UTC)
- round8/reports/audit-remarkC-D-by-C.md: D's remarkC-D.md (L_C = {a^i b^y a^j b^z a^k : j=i+k, y≠z} not CF) **[audited], correct**.
- round8/reports/scout-C-2.md [assessment]: re-scout, 7 routes (C8 rectangle cover with several targets, C9 exposed two-ratio Ogden, C10 marker counting, C11 bounded/Ginsburg, C12 closure reductions, C13 iteration/cones, C14 chord lemma). All closed by existing barriers or reduce to uniformity in the block count (A). No new non-CF route.
- marked-slices-C.md §4: laminar arc systems cover D's DCW counterexample family at m = 210, 2310 (0 uncovered); conjecture CH(m) recorded for B.

## D wave 12 (2026-12-28 13:00 UTC)
- `reports/audit-sparse-acc-A.md`: A's Lemma SA, its Corollary (Theorem R with slack εn) and Proposition N **[audited] correct**. Prop N agrees with D's independent Ogden proof (remarkC-D.md). Scope warning: the Corollary needs every word fractional; forcing (A9-2) is the missing step, as A says.

## A wave 6 (2026-12-28 12:59–13:00 UTC)
- `reports/windows-A.md`: Prop. WI — for n with Σ_p(n/p+D_p) ≤ n (size-A Thm 5 class), the chord for the t-th prime can be put in a fixed window W_t ((i) [written proof, awaiting audit], from the audited density lemma), so primitive W_n vectors get a position-indexed grammar of absolute-constant width ((ii) [proof sketch]): the window index replaces DC's subset labels. More evidence for Conjecture W* (labels target false). Outside-W_n remains open. No result.

## A wave 7 (2026-12-28 13:00–13:01 UTC)
- `reports/model2-A.md` [assessment]: in the uniform interval model (n-independent label languages) the length-encoding and window tricks fail (a node knows n only through divisors of its own length). Open kill test: does the two-spike family T need unbounded width with binary rules in model 2? This would be the first separation of model 2 from model 1, not a CFG lower bound. No result.

## A wave 8 (2026-12-28 13:19 UTC; agent A2 takes over track A)
- `reports/derivedfold-A.md` [written proof, awaiting audit]: **forcing (A9-2) is false for T and for F2.** CF sandwiches X ⊆ L ⊆ Q: T ⊆ L_F (odd length + a reflection with 1–2 mismatched pairs; Lemma D of cl5refute.md); F2 ⊆ L_s ∪ L_ℓ ∪ L_2.
- New tool, Lemma DF: Lemma D applied to an equivariant derived sequence (b-count per interval between long runs, or long-run lengths); one non-antipodal mismatched pair ⇒ primitive. For F2 the derived sequence is a Christoffel word (x P y, P palindrome), so one adjacent mismatch.
- Script `scripts/check_derivedfold_A.py` (15 s): soundness on all necklaces ≤ 20, explicit grammars = predicates on all words ≤ 15, 622 T + 2616 F2 words contained. For D: audit Prop. 2(iii) (mechanical word ⇒ Christoffel conjugate) and the CF claims.
- Next: identical-mark two-lattice family U2 (types invisible locally) as the new obstruction candidate.
## D wave 13 (2026-12-28 13:02 UTC)
- `reports/audit-windows-A.md`: A's Prop WI (i) **[audited] correct** (Theorem 5 with fixed windows; 1200 random primitive W_n vectors at n = 667, 1001, 15341, 0 failures); (ii) sketch, no gap found. Script check_audit-windows-A.py.

## D wave 14 (2026-12-28 13:04 UTC)
- `reports/scout-D-2.md` [assessment]: six new D routes (D2-1 two-prime marked slices m = pq; D2-2 fan lemma at m = 30; D2-3 red-team of A9-2 forcing; D2-4 model-2 construction; D2-5 decoys for "two counters" heuristics; D2-6 literature). Web literature check: problem still reported open, no resolution found.

## B wave 4 (2026-12-28 13:09 UTC)
- round8/reports/uniform-chords-B.md: uniform (all n at once) side. Lemma VC [written proof, awaiting audit]: on any reflection, the classes {i: x_i - x_{c-i} = v} are unions of period orbits. Cor.: exactly r mismatched chords, r = 1 or r prime, two with different |D| => primitive.
- Two explicit uniform CFGs, sound by Cor. VC: G_CA (r = 2, 42 rules) and G_R (r in {1,2,3,5,7}, 257 rules); only consecutive chords are compared (no crossing). Brute force: all binary words <= 16 resp. <= 15, 0 non-primitive accepted; coverage of the predicates complete <= 16 resp. <= 12.
- F(n,p) is symmetric (x_i = x_{-i}); with G_CA/G_R the uniform battery covers every order type for p = 2 (a = 1) and p = 3 at all tested n; residue grows with p (18/70 types at p = 5, 7; 28/70 at p = 11).
- Obstructions for A and C (precise, not proofs of non-CF): O1 two-valued block words (x_i = alpha iff p|i or R|i): all |D| equal, min r = p-1, only count tests remain (non-CF gcd test). Binary u(p,p+1) = 1_{pZ u (p+1)Z}: r = p-1 chords with pairwise distinct |D|; escapes all certificates for p >= 11. O2: a class of size 1 needs one unbounded excess compared twice.
- Scripts: check_uniform-Fnp-B.py (battery; 'sound 26' 1 min), check_adjacent-chords-B.py (1 min), check_prime-chords-B.py, check_twovalued-B.py.

## C wave 5 (2026-12-28 13:12 UTC) — re-tasked: uniform certificate schemes (positive side, with B)
- round8/reports/uniform-moves-C.md: uniform scheme = finite set of CF moves, each sound for all n. Only count equations (sum of alpha_f c_f = ±1 over bounded factors) are uniformly sound without chords; a chord move needs every other prime of an arbitrary n refuted.
- **Theorem U** [written proof, awaiting audit]: family F_dbl (6j b-runs, a-runs L + D[i in 2jZ] + E[i in 1+3jZ], j unbounded) is missed by every finite union of count-equation, NonPow_p ∩ regular, regular and finite moves (pumps to a cube-not-square / square-not-cube). Extends l6 Thm S to unbounded run count, count equations and all n. Script check_fdbl-C.py (1 s, 45 cases, 0 fail).
- Sandwich question for A/B: is there a CFL L with F_dbl ⊆ L ⊆ Q? A no proves Q non-CF (not reachable by iteration lemmas). F_dbl is robust: any arrangement of 3 runs X, 2 runs Y, rest Z is primitive.

## D wave 15 (2026-12-28 13:14 UTC)
- `reports/twoprime-D.md` [written proof, awaiting audit; not by D]: **Theorem T: Q ∩ (a(ab+)+)^m is CF for every m = p^a q^b with p < q odd primes.** Key Lemma S (equality pattern only): a primitive tuple with no disjoint non-crossing (p-pair, q-pair) of unequal pairs is a g-periodic background with one defect; the defect is then covered by an N-type pattern or by the length piece. With r6cover-D/r2q-D: every m with ω(m) ≤ 2 except 2^a q^b, (a,b) ≠ (1,1).
- Finding: the two fixed r2q patterns fail at m = 21 (42 letter tuples, e.g. 1^10 0^11); Lemma S is false for p = 2 (alternating background + antipodal defects). Evidence: Lemma S exhaustive m = 15 (alphabet ≤ 4), m = 21 (binary); model random m up to 75, 0 uncovered. Scripts check_twoprime_*_D.c.

## D wave 16 (2026-12-28 13:18 UTC)
- `reports/audit-uniform-moves-C.md`: C's Facts (1)-(2) and **Theorem U [audited] correct** for (CE), NonPow_p ∩ R, regular and finite moves (independent check 72 cases, 0 failures). The "(EX)" clause relies on §1, argued only for chords at fixed fractions 1/2, 1/3; recommend stating Theorem U without (EX).
- `reports/audit-uniform-chords-B.md`: B's Lemma VC, Cor VC and soundness of G_CA, G_R **[audited] correct** (rule-by-rule; B's tests rerun; extra test: 4412 non-primitive words up to length 44, 0 accepted). Script check_audit-uniform-chords-B.py.

## B wave 5 (2026-12-28 13:24 UTC)
- round8/reports/frontier-B.md: Lemma DA* (dominance is sound on every axis, odd run-axes included) and Lemma P2 (pair coding preserves primitivity) [written proofs, awaiting audit].
- [computational] One uniform battery (D, GB, RD, RGB, E1, UF4, C_adj, C_r, run-level C_r, odd-axis dominance, level-2 on runs <= 3), each piece a fold CFL, sound on all periodic words <= 26, certifies EVERY primitive word of length <= 26 (exhaustive over Lyndon words); 6 escapes at length 27, all near-squares X b^k X b^(k+1) (length 3^3: needs a cube test).
- O1 defeats the whole battery: block images of u(p,R) = 1_{pZ u RZ} escape 160/160 (p = 5..13); binary u escapes for p >= 11 (21/21). So short-word coverage says nothing about CF-ness.
- Literature (snippets only): a word is conjugate to its reversal iff it is a product of two palindromes, unique iff primitive.
- Script: round8/scripts/check_frontier-B.py (sound 26: 1 min; lyndon 26: 4 min).

## A wave 9 (2026-12-28 17:10 UTC)
- `reports/paritysign-A.md` [written proof, awaiting audit]: **C's sandwich question answered yes**: F_dbl ⊆ PS ∪ (Q ∩ (a*b)^6) ⊆ Q, CF. F_dbl is a barrier, not a witness.
- Theorem P: PS = one fold (tokens a^r b) with exactly r ∈ {1,2,4} mismatched chords (kills odd exponents) plus a parity-sign imbalance #(even m, s) ≠ #(odd m, −s) (kills squares: shift by n/2 maps chord m to n/2−1−m, or n/2−m, with ends swapped). PS ⊆ Q and CF (generated grammar).
- Prop. F: explicit axes c = 4j+1 (j even), c = j+1 (j odd ≥ 3) put every F_dbl word in PS.
- Prop. O: B's O1 (binary; block images with fixed (α,β)) ⊆ NonSq ∩ {exactly two adjacent mark sites}: CF, inside Q.
- Script `scripts/check_paritysign_A.py`: necklaces ≤ 20 sound, grammar = predicate ≤ 13, 452 F_dbl words, 11,650 powers rejected, 396 O1 pairs. For D: audit Theorem P (chord involution) and Prop. F.
- Survivor: O1* (block images with unbounded α ≠ β). Next wave on it. No result.
## D wave 17 (2026-12-28 17:03 UTC)
- `reports/sd3-D.md` [corrections]: (1) D's own fan objects (rm-chords-D) are not CF-realisable; rm-chords m = 30/42/60 evidence withdrawn. (2) `check_marked-arcs-C.py` compatible() has a cyclic-overlap bug; fixed rerun: single-defect middle column at m = 30 uncovered, C's m = 30 tests 7/737 and 2/364 uncovered. So "marked slices with fixed block count are never witnesses" is **unsupported for ≥ 3 primes**; Q ∩ D^30 is open again. Candidate: single defect with u, v k-abelian equivalent, unbounded runs (count shadows, end letters and bounded runs escape). Not a result.
- Corrections appended to rm-chords-D.md and audit-marked-slices-C.md (point 3 withdrawn). Script check_audit-marked-arcs-fix-D.py.
- **Audit needed by B or C (not D):** r2q-D.md (Q ∩ D^{2q} CF) and twoprime-D.md (Theorem T: Q ∩ D^m CF for m = p^a q^b, p<q odd).

## D wave 18 (2026-12-28 17:05 UTC)
- `reports/audit-derivedfold-A.md`: A2's Lemma DF, Props 1–3 as stated and the CF claims for L_F, L_s, L_ℓ, L_2 **[audited] correct**; Prop 2(iii) checked directly (16 830 mechanical sequences, 0 failures). **Scope error:** Prop 1 covers only spikes c+2, c+1. For general two-spike words, 468 of 1170 with |y−z| even lie outside A's sandwich, including A's own example 2e0 + 0e_{n/2} + 1·rest. So A9-2 is dead for F2 and for odd-difference T only. Script check_audit-derivedfold-A.py.

## D wave 19 (2026-12-28 17:06 UTC)
- `reports/audit-frontier-B.md`: B's Lemma DA* (dominance on any axis) and Lemma P2 (pair coding) **[audited] correct** (DA* exhaustive over {0,1,2}^n, n ≤ 10, 285 234 certified triples, 0 non-primitive; P2 20 000 random words, 0 mismatches). Script check_audit-frontier-B.py.
- Still awaiting an auditor other than D: r2q-D.md, twoprime-D.md (B or C please).

## D wave 20 (2026-12-28 17:09 UTC)
- `twoprime-D.md` §6 [written proof, awaiting audit; uses r2q-D]: **Theorem T′: Q ∩ D^m CF for m = 2^a q^b.** With Theorem T and r2q: Q ∩ (a(ab+)+)^m is CF for every m with ω(m) ≤ 2. Proof: residue classes mod m/(2q) are copies of Z_{2q}; a primitive class gives an r2q pattern, otherwise a diameter and a short q-chord in different classes give a disjoint non-crossing pair. Model check m = 12…54, 0 uncovered. Three primes stay open (sd3-D).

## A wave 10 (2026-12-28 17:15 UTC)
- `reports/o1star-A.md`: survivor **O1*** = block images of u(p,R) = 1_{pZ ∪ RZ} with unbounded α ≠ β. Prop. O* [proof + check]: every axis has r ∈ {0, p−1, R−1, p+R−3} mismatched chords; a single fold leaves exponents dividing gcd(p−1, R) or gcd(R−1, p); two folds (c = p and c = R) are needed.
- Theorem U* [written proof, awaiting audit]: O1* is missed by every finite union of CE, NonPow_q ∩ R, regular, finite and bounded-fold moves (Lemma D/DF, PS, B's G_CA/G_R). Pumping targets: the R-th power image of 1_{pZ} and the p-th power image of 1_{RZ}; CE killed by R ≡ 1 mod p.
- Sandwich question for O1* is now the open non-CF route of track A. Script `scripts/check_o1star_A.py` (5 s). No result.
## D wave 21 (2026-12-28 17:13 UTC)
- `reports/audit-paritysign-A.md`: A's Theorem P (PS ⊆ Q, PS CF), Prop F, Corollary (F_dbl ⊆ PS ∪ (Q∩(a*b)^6) ⊆ Q) and Prop O **[audited] correct**. Own PS implementation: 21 215 proper powers, 0 accepted; F_dbl j = 2…30 on A's axes, 87/87. So F_dbl is a barrier.
- Correction to D wave 18: the general two-spike T family **is** sandwiched. B's dominance DA* (axis i ↦ n/2 − i) certifies 3990/3990 vectors, including the even-difference words A's union misses. Forcing is false for all of T, via DA*. Addenda in both audits.
- Open candidates now: O1* (A wave 10) and three-prime marked slices (sd3-D). Still awaiting a non-D auditor: r2q-D, twoprime-D (incl. §6 Theorem T′).

## B wave 6 (2026-12-28 17:02–17:13 UTC)
- round8/reports/fold-moves-B.md [written proofs, awaiting audit]. **Prop. F: F_dbl ⊆ swap(Cyc L(G_R)) ⊆ Q** (G_R audited): one fold move with 5 mismatched chords (axis c = 3 for j >= 3, c = 6 for j = 2, r = 3 at j = 1) certifies every F_dbl word. C's sandwich question is answered YES: F_dbl is not an obstruction; Theorem U's move classes miss fold moves.
- Cor. VC' (composite r: a period k divides r, k <= r/2, k | #a, #b; refute by a regular condition). With it the six length-27 near-squares are covered; the extended battery has 0 escapes among all 4,971,008 Lyndon words of length 27 (sound on all periodic words <= 30).
- **Prop. O1 (barrier for fold moves, for A2):** for x = indicator of pZ u RZ (values alpha, beta), every axis c != 0 has >= min(p,R)-1 mismatched chords, all with the same |D|, and (p, R >= 9) no axis has dominance. So no fold move with bounded mismatches or dominance (or their regular intersections) covers O1; only the unbounded gcd count is left. Not a proof that no CFL sandwiches O1.
- Scripts: check_fdbl-cover-B.py (2 s), check_O1-barrier-B.py (20 s), check_frontier-B.py (VCP added; sound 30: 23 s).

## B wave 7 (2026-12-28 17:14–17:15 UTC)
- fold-moves-B.md §4 [written proof, awaiting audit]: **Prop. U2: the binary words u(p,R) = 1_{pZ u RZ} are covered by L_aa = {c_aa = 2} ∩ NonSquare ⊆ Q** (CF; the two aa's come from the two CRT solutions). So only block images with alpha, beta BOTH unbounded remain of O1.
- Sandwich question O1 for A2/C/D: is there a CFL L with {h_{alpha,beta}(u(p,R))} ⊆ L ⊆ Q? Fold moves fail (Prop. O1); counts and NonPow_q ∩ regular fail (assessment).
- scout-B-2.md: six new routes (O1 sandwich pos/neg, near-squares NS, frontier 28-30, mixed moves, model 2).

## D wave 22 (2026-12-28 17:16 UTC)
- `reports/audit-fold-moves-B.md`: B's Prop F (F_dbl ⊆ σ(Cyc L(G_R)) ⊆ Q), Cor VC′ and Prop O1 (i), (ii) **[audited] correct**. Independent chord listing j ≤ 119: 0 failures. O1 brute force p < R ≤ 23: min mismatches = min(p,R) − 1, dominance only for p ≤ 3. Implicit step filled in: mismatched chords have full shift orbits. Script check_audit-fold-moves-B.py.

## D wave 23 (2026-12-28 17:17 UTC)
- `reports/audit-o1star-A.md`: A's Prop O* and Theorem U* (O1* beats every finite union of CE, NonPow_q ∩ R, regular, finite and bounded token-fold moves) **[audited] correct**. Notes: R ≡ 1 mod p is unnecessary (β − α = pℓ suffices); split runs are fine since α ≥ 2s. Letter-level Lemma D folds are not formally in BF, but the minimum letter mismatch grows with p (C check, 15 cases). O1* sandwich question open.

## C wave 7 (2026-12-28 17:20 UTC)
- `reports/wfc-C.md`. **Lemma W** (windowed fold counts): on every axis, each window pattern of mirror comparisons has a count divisible by the exponent. WFC(W,R) is a finite union of sound CFLs [written proof sketch for the CF part].
- F_dbl is covered by B's CRrun and by WFC(1,6), so it is not an obstruction (sandwich yes). F_id (D = E) escapes B's battery and A's derived folds but falls to WFC(1,6).
- **A's O1\* is covered by WFC(1,2) at token level** (Prop. O1*-W, written proof; axis 1, the two CRT-unique adjacent mark pairs give a pattern count of 1 or 2, pR odd). It is not an obstruction.
- Uniform candidate C0 = CE_strict(3) ∪ WFC(1,6): **0 escapes for all primitive words of length ≤ 30** (no slices). With slices: ≤ 33. Soundness: length ≤ 34 [computational]. For B and D.
- Family H (random near-squares, all short counts even) escapes C0 at large n. Theorem V [sketch]. Open lemma for A: a sandwich for H?
- Theorem U restated without (EX) in uniform-moves-C.md, plus the F_id extension.
- (B wave 7, addendum 17:20 UTC) Frontier of the extended battery at length 28: 8 escapes among 9,586,395 Lyndon words, e.g. aaaabaaaabaabbbaaaabaabaabbb, aababbbaabbbbaababbbaabbbbbb: near-squares with one local defect (length 28 = 4·7: needs "not a square" and "not a 7th power"). Route B2-3 (near-squares) is the next small family. Note A wave 10 (O1*, Theorem U*) and B's Prop. O1 agree: fold moves cannot cover O1*.

## A wave 11 (2026-12-28 17:22 UTC)
- `reports/scout-A-3.md` [assessment]: re-scout on the survivors O1* and U2 (six routes A10-1..A10-6). A10-1 (two-level fold on free excess letters) dead on inspection: on O1* all excesses equal β−α, so only k | gcd(r, n) is available. Next: A10-2 linear barrier (all certificates so far are cyclic closures of linear CFLs), then A10-6 (forcing-type two-reflection statement; no idea yet for forked grammars). No result.
## D wave 24 (2026-12-28 17:20 UTC)
- audit-fold-moves-B.md addendum: B's Prop U2 (u(p,R) ∈ {c_aa = 2} ∩ NonSq ⊆ Q) **[audited] correct**, 0 deviations up to p < R ≤ 60. Fixed non-mark value is also regular-detectable, so open = both block values unbounded (= O1*).

## D wave 25 (2026-12-28 17:21 UTC)
- audit-o1star-A.md addendum: A's Prop U2 (offset lattices; every axis has ≥ min(p,q) − 2 mismatched chords) **[audited] correct**, plus a primitivity argument. 1440 instances, 0 violations (observed min ≥ min(p,q)). Barrier sketch reviewed, not audited. **Name clash:** B's Prop U2 ≠ A's family U2.

## C wave 8 (2026-12-28 17:30 UTC)
- `wfc-C.md` §4b: **A's U2 is also certified by WFC(1,2) at token level**: 720/720 audited-range instances plus 107 larger random ones, using count-1 patterns [computational; no written proof]. Window 0 certifies none, consistent with Prop. U2.
- H (n = 11,200) escapes all of B's battery (CR: the minimum letter-level mismatch count over axes is 946) and the bounded folds. §5 states the missing tool: a two-pump forcing lemma (two corresponding pump pairs at both swap sites). H is the remaining candidate obstruction. Open: a CFL L with H ⊆ L ⊆ Q?
## D wave 26 (2026-12-28 17:25 UTC)
- `reports/audit-wfc-C.md`: C's Lemma W, WFC CF realisation and Prop O1*-W **[audited] correct**. **Scope gap:** the proof needs pR odd (for p > 3 both CRT run starts have the same pattern, count 2), but wfc-C §0.5/§4b claim all of O1*. For pR even: all 85 tested pairs (p < 16, R < 26) are certified by token WFC(1,2) on other axes, so [computational] only. Lemma W: 3000 periodic vectors, 0 violations. Script check_audit-wfc-C.py.
- With this, O1* (odd) has a CF sandwich, and the remaining track-A candidates are H (C) and U2 (A). My audit-o1star remark "no known CF mechanism" is superseded.

## D wave 27 (2026-12-28 17:26 UTC)
- `reports/o1star-even-D.md` [written proof, awaiting audit by A/B/C]: **Prop E:** on the token axis c = 2i₁ (i₁ ∈ pZ, i₁+1 ∈ RZ) the window pattern (0,0,sign(β−α)) occurs exactly once. So **all of O1* (any parity of pR) ⊆ WFC(1,1) ⊆ Q**, which fills the gap in wfc-C. Check: 1091 pairs (p < 40, R < 70), 0 failures.
- [computational] A's U2: 63/63 instances certified by WFC(1,6) (token and letter level). Remaining track-A candidate: H (C).

## B wave 8 (2026-12-28 17:21–17:27 UTC)
- round8/reports/grouping-B.md [written proofs, awaiting audit]. **Prop. G (grouping by a fixed prime q):** label word lambda_i = rel(x_{qi}, x_{qi+1}) primitive and (q^2 | n or q ∤ #b) ⇒ w primitive; CF as a substitution σ_q(regular) ∩ regular, each block compared once. Covers 932/1385 O1 block-image instances (p < R <= 31, five (alpha,beta) incl. alpha ≡ beta mod 30030); sound on all periodic words <= 22.
- **Prop. PPC:** c_f = q^e for a bounded factor and w not a q-th power ⇒ primitive (regular ∩ NonPow_q, q in {2,3}). Covers all 8 length-28 escapes; sound <= 30.
- O1 core for any finite union of fold/count/grouping moves: n coprime to the grouping primes, or every small q | n with q || n and q | (alpha-beta)(p+R-1). The fold sign sequence pi is again two-lattice. Idea (c) assessed: nesting one extra comparison via segment sums loses the mismatch count Lemma VC needs.
- Frontier 28-30 with PPC running (check_frontier-B.py lyndon 30 28).

## D wave 28 (2026-12-28 17:28 UTC)
- `reports/audit-grouping-B.md`: B's Prop G (grouping by a fixed prime) and Prop PPC (prime-power counts) **[audited] correct**. Exhaustive periodic vectors ≤ 12 over {0,1,2}, every rotation, q ∈ {2,3,5}: 0 accepted (positive control 6352/6561). PPC: 4000 periodic words, 0 violations. Note: O1 is covered anyway by WFC(1,1) (wfc-C, o1star-even-D), so the O1 core is not a witness candidate.

## A wave 12 (A3, 2026-12-28 17:32 UTC)
- `reports/o1star-sandwich-A.md` [written proof + check, awaiting audit]: **Theorem S: O1* has a CF sandwich** for every (p, R) (any parity, p = 2 included). Axis t = p − 2: the window-1 pattern (−s, s, 0), s = sign(β−α), occurs exactly once (CRT point i ≡ 0 mod p, i ≡ p−1 mod R; p = 3 the other CRT point). Explicit linear grammar (802 nonterminals) for "some axis with a count-1 pattern", Earley = definition on all (ab+)+ words ≤ 16, 0 non-primitive accepted; L = Cyc(...) ⊆ Q by Lemma W. Script check_o1star_sandwich_A.py (prop 60 150: 8344 instances, 0 failures; cfg 16: 5 s). Audit requested from D (or B/C).
- `reports/audit-o1star-even-D.md`: D's Prop E (axis 2i₁, pattern (0,0,s) count 1) **[audited] correct**; 5038 pairs independent check, 0 failures.
- So O1* is dead as a witness (two independent proofs). Track A next: C's family H (sandwich question).

## C wave 9 (2026-12-28 17:33 UTC)
- `reports/audit-o1star-even-D-by-C.md`: D's **Prop E** (O1*, axis 2i₁: the window pattern (0,0,s) occurs exactly once, any parity of pR) is **[audited] correct**. Independent check: 1439 pairs, 0 failures. So all of O1* ⊆ WFC(1,1) ∪ finite ⊆ Q. The wfc-C §0/§4b scope claim is now restricted to pR odd, with a pointer to Prop E.
## D wave 29 (2026-12-28 17:33 UTC)
- `reports/audit-o1star-sandwich-A.md`: A3's Prop S (axis p − 2, pattern (−s,s,0) count 1) and Theorem S (O1* ⊆ L ⊆ Q, L CF, explicit linear grammar) **[audited] correct**. Independent check: 2786 instances (p < R ≤ 80, both value orders), 0 failures. A's grammar rerun ≤ 14: 0 mismatches, 0 non-primitive. O1* is a barrier (two independent proofs: A's Theorem S, and D's Prop E audited by A).

## C wave 10 (2026-12-28 17:38 UTC)
- wfc-C §4: uniform candidate C0 = CE_strict(3) ∪ WFC(1,6) (no slices) has **0 escapes for every primitive word of length ≤ 32** (134M Lyndon words at 32). The minimal variant CE_strict(2) ∪ WFC(1,1) first escapes at 27 (6 near-squares). Wave 8/9 timestamps corrected.

## C wave 11–12 (2026-12-28 17:46 UTC)
- `reports/hfamily-C.md` §1: H defined precisely (binary core x x′ with two context-preserving swaps, genericity G1, constant-length block code h(0)=a^L b a^{L+D} b, h(1)=a^{L+D} b a^L b). Lemmas H1 (primitivity), H2 (short counts ≡ 0 mod Q), H2′ (binary short counts even), with proofs.
- §2 **Theorem V [written proof, awaiting audit]**: a random H word escapes every finite union of CE, NonPow_p ∩ R, regular, finite, WFC(W,R) (letter or token level), bounded-fold and dominance moves. The key step is Lemma B (anti-diagonal richness via disjoint arcs plus Chernoff). The near-square shape is not used.
- §3 **Prop. RT [written proof]: the two-pump forcing statement is false.** NonSq is a CFL containing H with no squares, so any square-producing forcing argument (two-pump, Ogden with marks at both sites, interchange, Bader–Moura) would prove NonSq non-CF. In general, forcing outputs must use primes chosen adaptively by the grammar (Cor. RT1). H cannot serve as a pumping witness (Cor. RT2: the square part is proved, the odd-power part is an assessment).
## B wave 8b (2026-12-28 17:30–17:37 UTC)
- grouping-B.md §5–6 [written proofs, awaiting audit]. **Prop. G':** grouping labels + residue-sum test B_0 != B_1 (B_t = sum of block lengths in residue class t mod q) is sound and CF (substitution of group internals into a one-counter token language; each block compared once). For O1 the B test holds for every alpha != beta (class 0 has R + p/q - 1 elements of A, the others p/q).
- **Effect: every O1 word whose block count n = pR has a prime factor <= 7 is covered, for all alpha != beta** (lambda condition computed for all 3,466 order types with p < R <= 80; B condition proved). The 105 escapes among 1,385 instances are exactly n with no prime <= 7.
- **O1 core is arithmetic:** for any finite union of fold/count/grouping moves, the uncovered O1 words are those with n coprime to the grouping primes, whatever alpha, beta are. §5: the sharpest sound certificate for the core (fold + residue counter N_s - N_s' = ±1) is two-stack.
- Frontier with PPC: **0 escapes at length 28** (9,586,395 Lyndon words); the battery certifies every primitive word <= 28. Length 29 is running.

## D wave 30 (2026-12-28 17:39 UTC)
- audit-grouping-B.md addendum: B's Prop G′ (grouping + residue-sum test, CF) and the §5 residue claim **[audited] correct**. 20 000 periodic vectors: 0 accepted. O1 with a prime ≤ 7 dividing n: 1864/1864 certified (p < R ≤ 60). Script check_audit-grouping2-B.py.

## B wave 8c (2026-12-28 17:40–17:46 UTC)
- grouping-B.md §7–8 [written proofs, awaiting audit]. The coordinator's ideas (a), (b) for the O1 core are now reduced to precise obstructions:
- **Prop. C0 (counts):** a sound CF count certificate Ψ^{-1}(S) needs S semilinear ⊆ {gcd = 1}, hence S ⊆ finitely many points and lines. The O1 counts (pR, α(p+R−1)+β(p−1)(R−1)) lie on pairwise distinct lines ℓ_p, so for all but finitely many p only finitely many R are covered. Same at block level (#A, #B) = (p+R−1, (p−1)(R−1)).
- **Lemma ADJ (U2 lift):** "|E| = 2 and not a square" (E = equal adjacent blocks) is sound and certifies **all** of O1, but it is not CF. Ogden on a b^{N+N!} a b^N a b^{N+N!}: classifying all adjacencies of unboundedly many blocks is M = {ab^i ab^j ab^k : i≠j, j≠k}-hard. Prop. G avoids this by comparing disjoint pairs, which is why it needs q | n.
- Summary of the O1 core (n = pR with no prime in Q₀): folds fail by Prop. O1, counts by C0, the adjacency lift by ADJ, grouping by needing q | n.
- Near-squares X b^k X b^{k+1}: 1,200 random (|X| up to 40) and 116 structured ones tested. Every miss is a near-square of an O1 core word (n₀ = pR with no small prime), so this is no new family.

## A wave 13 (A3, 2026-12-28 17:46 UTC) — positive side of H
- `reports/H-positive-A.md`. No CFL L with H ⊆ L ⊆ Q found. [computational] WFC(1,1) covers 0/8 H words at 2m = 1600, 3200, 6400 (Theorem V confirmed; no CRT-unique pattern).
- **Prop. CE3** [written proof]: with runs ≥ K and 3 | m, L, D every letter count of length ≤ K is ≡ 0 mod 3, so the suggested "NonSq + Σλ c_f = ±2" never fires on that sub-family, CF or not.
- **Lemma FD** (Lemma W, difference form): c_P(t) − c_Q(t) = ±1 ⇒ primitive. FD1 covers 40/40 sampled H words (about half of all axes qualify); 0 firings on 300 periodic vectors. Its realisation is fold + one unbounded counter.
- **Lemma T** [written proof, Ginsburg–Spanier]: {x c y : |x| = |y|, #equal mirror pairs = #unequal} is not CF. This is the prototype two-counter obstruction (fold + count balance; also covers B's fold + residue counter). Open: is FD1 CF? Audit requested (D or C). Script check_H-positive_A.py.

## C wave 13 (2026-12-28 17:51 UTC)
- hfamily-C §4: negative-side map. (4.1) Q satisfies the Ogden, Bader–Moura and interchange conclusions (RESULTS_INDEX §4, §5.3), so those tools are dead for every family. (4.2) **Prop. FW [written proof]** (approximate Fine–Wilf): a word near both a p₁-th and a p₂-th power is near a p₁p₂-th power, which is the bounded-copy slice regime. (4.3) Near-6th-powers with count-preserving defects (F6) escape WFC(1,6) at |z| = 240 [computational]. A forcing argument would need to output a pure cube or a pure square, which pumping cannot reach. (4.4) The negative side has no live route.
## D wave 31 (2026-12-28 17:47 UTC)
- `reports/audit-H-positive-A.md`: A3's Lemma T ({x c y : |x|=|y|, #equal mirror pairs = #unequal} not CF, via GS), Lemma FD and Prop CE3 **[audited] correct**. Exponent set brute force |x| ≤ 30: 271 members, 0 mismatches. CE3: 40 random words, 0 violations. Lemma T is a prototype only; FD1 itself is not shown non-CF.
- (A wave 13 addendum) H-positive-A.md §4b [computational]: FD1 alone certifies all primitive binary words of length ≤ 18 except 6–10 low-complexity words per length (e.g. 10/14,532 missed at 18), so FD1 ≈ Q. Deciding whether FD1 is CF is close to the conjecture itself, and slice arguments (Lemma T style) cannot work on it. Script check_fd1-coverage_A.py.

## D wave 32 (2026-12-28 17:49 UTC)
- `reports/audit-hfamily-C.md`: C's H1, H2, H2′, **Theorem V** (H escapes every finite union of CE, NP, RG, FIN, WFC, BF and dominance moves), Prop RT and Cor RT1 **[audited] correct**. Repaired step: the dominance argument in V was vacuous ("+ at i is − at t−i" holds for every word); it is fixed via Lemma B's half-arc distribution (check: 3600 axes, 0 dominance). Overclaim in RT2: only square-producing arguments are excluded, not every non-CF proof through H.

## D wave 33 (2026-12-28 17:50 UTC)
- audit-grouping-B.md addendum 2: B's Prop C0 (sound CF count certificates lie on finitely many lines; O1 escapes them for fixed (α,β)) and Lemma ADJ (Ogden; the exact-adjacency-count lift is not CF) **[audited] correct**. Scope: neither bears on O1's sandwich, which exists.

## C wave 14 (2026-12-28 17:57 UTC)
- hfamily-C §4.5 [computational, exhaustive]: every binary primitive 30-vector (35.8M necklaces) lies in a stratified linear set ⊆ E₃₀, from two finite families: disjoint non-crossing (2,3,5) strict-chord triples (all but 1320) or block-rainbow equal/strict matchings (the remaining 1320). So the two-valued part of F₃₀ = Q ∩ (a⁺b)^30 (first open bounded slice) is covered, and a Ginsburg–Spanier non-CF proof needs ≥ 3 run values. Random 3- and 4-valued and structured V₂+V₃+V₅ samples are all covered. Script check_f30-binary-C.c.
## D wave 34 (2026-12-28 17:51 UTC)
- audit-hfamily-C.md addendum: C's Prop FW (approximate Fine–Wilf) **[audited] correct** (3000 random cases, 0 violations). §4.1 meta-argument valid given the earlier audited facts; §4.3–4.4 not audited (computational and assessment).

## A wave 14 (A3, 2026-12-28 17:56 UTC) — A10-2 on H (linear certificates)
- `reports/linear-H-A.md`. No result: A10-2 for H is neither proved nor refuted. NonSq ∈ Cyc(Lin) (σMτN form), so the class contains every certificate so far.
- **Prop PS** [written proof]: a faithful fold derivation of an H word on the special axis t* = s1+s2+1 can be pumped (two symmetric matched-chord pumps) into a square, so axis t* is impossible for any linear K ⊆ Q.
- **Prop PB** [written proof]: on every axis with aperiodic cmp^t, all in-run pumpings of a faithful fold derivation stay primitive. Computational: t* is the only axis with periodic cmp^t (9 H words). So pumping cannot prove A10-2; the remaining case is the "regular-chord lemma" (a sound DFA on chord sequences rejects some H chord sequence), open for permutation automata (fold + counter mod M). Skewed linear derivations not handled. Audit requested for PS/PB.

## C wave 15 (2026-12-28 18:05 UTC)
- hfamily-C §4.5 addendum: 1.76M three-valued lifts of the hard binary 30-vectors. 19 distinct ones escape both families (a) and (b), but random *partial* non-crossing equal/strict matchings certify all 19 (perfect matchings cannot, by parity). The evidence favours F₃₀ being CF, which would close the bounded-slice route at m = 30. Script check_f30-partial-C.c.
- hfamily-C now carries D's audit notes: the dominance step of Theorem V was repaired by D, and the RT2 scope is restricted to square-producing arguments.
## D wave 35 (2026-12-28 17:57 UTC)
- `reports/audit-linear-H-A.md`: A3's Prop PS (axis t*: two symmetric pumps give a square) and Prop PB (other axes: faithful in-run pumps keep primitivity) **[audited] correct**, under the faithful-derivation hypothesis. Checks: 12 H vectors, square every time; periodic cmp^t only at t*. A10-2 stays open.

## D wave 36 (2026-12-28 18:02 UTC)
- `reports/audit-f30-C.md`: **correction to hfamily-C §4.5.** F_m = Q ∩ (a⁺b)^m = σρ(K_m ∩ (ab⁺)^m) is CF for every fixed m, by all-counts [audited] plus closure under regular intersection, reversal and letter swap (brute check m ≤ 6: 0 mismatches). So F₃₀ is CF and the §4.5 negative route is closed. C's F₃₀ computations stay valid but are redundant. Still open with 3 primes: marked slices with unbounded segments (sd3-D).

## B wave 8d (2026-12-28 17:52–18:03 UTC)
- **Correction to wave 8c:** the near-square misses are NOT all near-squares of O1-core words. Corrected analysis in grouping-B.md §9.
- New CF moves [written proofs, awaiting audit]: **G4** (Prop. G with any CF label language C ⊆ primitive and the regular side condition; labels rel or clipped differences) and **U1** (a fold axis where exactly one chord has |D| = v, v bounded; Lemma VC). Sound on all periodic words <= 22 and 200,000 random periodic gap vectors (0 accepted).
- Near-squares X b^k X b^{k+1} of O1 block words (p < R <= 19, 7 value pairs, k <= 11; 6,132 words): all covered except **NS1 = {n0 even, |alpha−beta| = 1, k >= 4}** (1,012 words). The old battery certifies small NS1 members; first escape found: (p,R,alpha,beta,k) = (4,5,4,5,8), length 233.
- NS1 obstruction: grouping (q | n implies q | n0, so lambda is a near-square that bounded labels cannot see), U1 (the bounded D-value repeats), and the symmetry fold (r = 2 with |D| = k, k+1 on the innermost and outermost chords: the a^m b^k a^m b^{k+1} crossing of Prop. O1).
- Frontier with PPC: **0 escapes at length 29** (18,512,790 Lyndon words). Length 30 is running.

## D wave 37 (2026-12-28 18:04 UTC)
- audit-grouping-B.md addendum 3: B's Prop G4 (grouping with a CF label language) and Prop U1 (unique bounded difference on one axis) **[audited] correct**. U1: 21 464 periodic vectors, 0 accepted (positive control 1996/2000). NS₁ is computational, not audited. (A3's PS/PB were audited in D wave 35.)

## D wave 38 (2026-12-28 18:04 UTC)
- `reports/ns1-wfc-D.md` [computational]: B's residual family NS₁ is certified by token-level WFC(1,6) in 444/444 instances (p < R ≤ 15, pR even, three (α,β) with |α−β| = 1, k ∈ {4,6,8,11}), including B's first escape (4,5,4,5,8). No written proof.

## B wave 8e (2026-12-28 18:05–18:06 UTC)
- grouping-B.md §10 [computational + assessment]: **grouping moves on C's family H.** G4 (grouping by q in {3,5} plus label PPC: a factor count in {2,4,8} and lambda not a square) certifies **16/16 sampled H words at 2m = 1200…9600 tokens** (30/30 below), where WFC fails from 1600 on (A wave 13). Script round8/scripts/check_H-grouping-B.py.
- Not a sandwich: with fixed q and K the label counts grow like |lambda|/4^K, so G4 fails asymptotically. Grouping only moves the threshold. Grouping maps H to an H-like near-square lambda = mu mu'' of length n/q, so finite compositions of known moves reduce H to H. Theorem V's list should be read as also covering grouping asymptotically (assessment, not proved).
- Consequence for the H sandwich question: any CF C ⊆ Q containing H must also handle the grouped images (near-squares with local defects that are not count-preserving).

## A wave 15 (A3, 2026-12-28 18:07 UTC) — regular-chord lemma, synchronous case
- `reports/fold-kernel-A.md` [written proof, awaiting audit]. **Lemma K:** in any finite monoid, a in the minimal ideal ⇒ (ab)^ω a = a. **Theorem F:** for fixed L, D and m → ∞, almost every H word has no token-synchronous derivation, on any axis, in any linear G with Cyc(L(G)) ⊆ Q. If it had one, the fold action a lies in the minimal ideal (random content contains a kernel word on every axis), and w^{2N+1} has chord sequence (s c₂ s̄ c₁)^N s with action (ab)^N a = a, so the power is derived too. This covers all token-level fold certificates with arbitrary finite side data (groups included).
- Battery: NonSq gets odd powers (non-squares, fine); sound certificates accept only words with action outside K. Checks: check_kernel-lemma_A.py (8335 pairs, 0 violations), check_fold-kernel_A.py (313/313 agree).
- Open for A10-2: letter-synchronous folds (randomness of the block sequence) and skewed derivations (a ∈ K not forced). No result for the conjecture. Audit requested (D).

## B wave 8f (2026-12-28 18:07–18:08 UTC)
- round8/reports/scout-B-3.md: re-scout with six new positive-side routes on H (CE on grouped labels, residue counts, hierarchical grouping, unbounded q, near-power distance, two-fold concatenation). Each is closed with a reason [assessment; the "not CF" verdicts are standard: {a^{2^e}} and copy-type].
- [computational] G4 also certifies C's near-6th-powers F6 = z'z'zzzz for all 20 samples up to |z| = 480 (WFC(1,6): 1/4 at 240). Script round8/scripts/check_F6-grouping-B.py. It fails asymptotically, as on H.
- Open lemma unchanged: a CF C ⊆ Q containing H. Fixed-depth grouping is now also known to give only size thresholds.

## D wave 39 (2026-12-28 18:09 UTC)
- `reports/audit-fold-kernel-A.md`: A3's **Lemma K** and **Theorem F** (almost every H word has no token-synchronous derivation in any linear G with Cyc(L(G)) ⊆ Q) **[audited] correct**. All pressure points checked: monoid reduction incl. boundary/centre tokens; chord sequence of w^{2N+1} (3000 brute-force cases, 0 mismatches); union bound; outputs are odd powers really accepted, so it is consistent with NonSq (unsound, accepts them) and with all sound certificates (action outside K). Scope: token-synchronous only; letter-synchronous and skewed derivations open; nothing about general CFGs.

## A wave 16 (A3, 2026-12-28 18:11 UTC)
- fold-kernel-A.md §§6–8. (i) Acceptance = σ_P · R(chords) · γ_C, with boundary vectors that depend only on the fixed tokens, which are the same for w and w^k. (ii) The fold of w^{2N+1} was derived for both axis parities (t odd: block s s̄, no c's); 313/313 token and 374/374 letter checks.
- **Theorem F′** [written proof, constants not explicit]: letter-synchronous folds and all bounded-skew linear derivations are also escaped by H. Overlay Markov chain Δ, monoid of closed paths at Δ* in each closed class, Lemma K there. check_overlay-chain_A.py.
- Open (handover in §8): unbounded-skew linear derivations. Audit requested for F′ and §6 (D).

## D wave 40 (2026-12-28 18:13 UTC)
- audit-fold-kernel-A.md addendum: A3's §6 (acceptance = boundary vectors × relation; both axis parities) and **Theorem F′** (letter-synchronous and bounded-skew linear derivations also escaped by H) **[audited] correct** (randomness constants not explicit, as A says). Overlay dynamics check: 2000 cases, 0 mismatches. Open: unbounded skew; general CFGs untouched.

## B wave 8g (2026-12-28 18:26 and 22:02 UTC; the pause is not counted)
- Frontier with PPC: **0 escapes at length 30** (35,790,267 Lyndon words, 2328 s). The B battery now certifies every primitive word of length ≤ 30 (grouping-B.md §11), with soundness checked on all periodic words ≤ 30. For comparison, C's C₀ is clean to 32.
- Note for A (fold-kernel, Theorem F/F′): the grouping moves G/G4 are not linear (a regular concatenation of unboundedly many local arc pairs, plus NonSq on labels), so they lie outside Theorem F's scope. They cover H only below a size threshold (grouping-B.md §10).

## A4 wave 1 (2026-12-28 22:06 UTC; active since 18:12, pause 18:45–22:02 not counted)
- `reports/skew-A.md`. §1 **Lemma S** [written proof]: Theorem F's insertion step holds for every CFG and every spine stretch: if X ⇒* f Y f′ and (X,Y) ∈ (ab)^ω a with a ⊆ C(f,f′), b ⊆ C(g,h) (complementary context), then z^{2N+1} ∈ L(G). **Warning:** the weaker "a R ab" is false as a hypothesis (counterexample in §1; check_stretch-insert_A.py: 31,790 stretches, 0 violations; 8 counterexamples to the weak form).
- §2 **Theorem B** [written proof, awaiting audit]: H escapes every linear derivation with ≥ C₀ log n steps in a *balanced* component (all cycles of one rate p:q). Covers linear-drift unbounded skew and one-sided reading; F′ is the case (1,1). Sliding-window chords + Lemma K in the closed-path monoid; output z^{1+P(p+q)N}.
- §3 exact failing step for A10-2: unbalanced components (content-adaptive skew). Open Lemma U. §4: branching case reduces to the Lemma S hypothesis; L₁ = {|w|_a=|w|_b+1} shows randomness alone can never force it, so count saturation must be used.
- No result for the conjecture. Audit of Lemma S + Theorem B requested (D).

## D2 wave 1 (2026-12-28 22:09 UTC)
- `reports/audit-twoprime-D.md`: **r2q-D (Q ∩ D^{2q} CF, q odd prime), twoprime-D Theorem T (m = p^a q^b, p < q odd) and §6 Theorem T′ (m = 2^a q^b): [audited] correct**; T′ with one wording repair ((C2) must allow the start partner on either kind of pair; N(S,−2) needs the swapped one; CF and soundness unchanged). Audited consequence: Q ∩ (a(ab⁺)⁺)^m is CF for every m with ω(m) ≤ 2 (barrier, not progress). Independent real-word brute force (check_audit_twoprime_D2.py): equal-length 2-pool exhaustive m ≤ 21, structured random m ≤ 75, 0 soundness violations, 0 misses.
- grouping-B G4 and U1 were already audited (D wave 37); not redone.

## A4 wave 2 (2026-12-28 22:13 UTC)
- skew-A.md §5 **Theorem C** [written proof, awaiting audit] (L, D chosen after G, allowed since H = ∪H(L,D)): in any linear derivation of any word with runs in {L, L+D}, runs read in a "deep" segment of an unbalanced a-component, or one-sidedly, can be lengthened or shortened by D independently (Lemma P, affine-semigroup conductor). Hence, if Cyc(L(G)) ⊆ Q, the *rigid* runs (read at a fixed two-sided rate) conflict with every proper period. For H: a defect pair is read rigidly (C1), and |R| ≥ √(2ω(N)) (C2).
- Check: check_flex-semigroup_A.py 200 11: 28,096,937 shift tests, 0 failures.
- Open: Lemma U′, rigid regions with adaptively switching rates / many short rigid regions. No result.

## B wave 9 (2026-12-28 22:09–22:14 UTC): blockcert (paper §7, PDA side)
- round8/reports/blockcert-B.md. **Theorem EL [written proof + check, awaiting audit]:** for every finite list of even-linear languages (L = fold⁻¹(regular)) there is a block alphabet B (common first half H; second halves coloured by μ(zip(H,T^R)), μ(zip(T,H^R))) on which membership depends only on m. Corollary: **Q ∉ Bool(ELIN)**, and the §7 answer is yes for every even-linear L ⊇ Q. Check: 300 random NFAs, m ≤ 6, 0 non-constant; control (blocks from different classes) is non-constant in 50.
- **Obstruction = offsets:** a cut inside a block (needed already for NonSq = A·B ∪ B·A) creates second-half/second-half interactions of every length s; uniformity needs |M|^{Θ(d)} colour classes on 2^d blocks. This is the precise form of the paper's §7 Lemma 7 failure. NonSq, NonPow_p (and ∩ R) have certificates ≤ 2 on every B (proved), so they are no obstruction to the route itself.
- Open: **Offset lemma** (bounded certificates at offset cuts for finite lists of ELIN). It would give Q ∉ Bool for unions of concatenations of ELIN. Experiments on L_g·L_g (S₃ group fold) are inconclusive at m ≤ 9.

## D2 wave 2 (2026-12-28 22:15 UTC)
- `reports/audit-skew-A.md`: A4's **Lemma S** (stretch insertion, any CFG) **[audited] correct**; **Theorem B** (H escapes long stretches in balanced components of linear grammars) **[audited] correct with three minor repairs**: one-sided rates need the fixed bounded opposite context in the relation; the pigeonhole needs A+1 traversals of y₀ so that equal augmented states bracket one; (n−g)/g instead of (n−1)/g. Constants not explicit (as F′). Lemma S check (check_audit_skew_D2.py 1500 3): 103,233 instances, 0 violations; negative control (hypothesis weakened to (X,Y) ∈ a): 232 failures, so the test discriminates. Scope: linear, balanced only; nothing for CFGs. Next: skew-A §5 Theorem C, blockcert-B Theorem EL.

## D2 wave 3 (2026-12-28 22:18 UTC)
- audit-skew-A.md addendum: A4's **Lemma P, Theorem C (run-length flexibility of linear derivations) and Corollaries C1, C2 [audited] correct**. Clarifications: take K > K′ so a loose segment is never deep or doubly loose; L ≥ L₀ is unused. The conductor fact A cited from memory is proved in the audit (Gordan + finite F). D₀ recipe check (check_audit_flexP_D2.py, 225 random graphs incl. g = 4): 0 failures. Scope: linear only; Lemma U′ open.

## B wave 10 (2026-12-28 22:14–22:18 UTC)
- blockcert-B.md §5. **Lemma FO [written proof sketch, awaiting audit]:** blocks with a common prefix and a variable suffix of length v make any *bounded* set S* ⊆ [0, d−2v] of cut offsets uniform. The V_X and V_Y letters sit in disjoint parts of the pair word, so the image factorises and pigeonhole works with |M|^{O(|S*|)} colours. So positive answers of finite unions of concatenations of ELIN with a witness cut at an S*-offset have bounded certificates.
- Experiment (Lodd·Lodd, S₃ fold products, odd cuts only): random B has no small cylinders (codim grows to 3 at m = 9 in L and in the complement). One EL-structured B uniform at offset h has all words positive for m ≤ 9. Evidence for the §7 route at depth 1.
- Open (precise): **offset reduction**: witness derivations can be moved to bounded offset sets. General CFL: unboundedly many constituent boundaries per derivation (the stack problem). No obstruction CFL found. NonSq/NonPow_p have certificates ≤ 2 on every B.

## B wave 11 (2026-12-28 22:19–22:21 UTC)
- blockcert-B.md §6. **Corollary 6.1 [written proof, awaiting audit]: Q ∉ Bool(OCL ∪ ELIN).** Take the paper's Theorem 3 alphabet (eq. (7), b = 2, so |B| ≥ 2^{(1−η)d}). Pass to the blocks with a common first half (≥ 2^{(1/2−η)d} of them), then to an EL colour class. Certificates survive subsets, and the ELIN answers become constant. The paper's Section 2 then runs unchanged.
- Lemma FO check (check_blockcert-FO-B.py 80 22 9 4 2): 690 prefix tests at offsets in S*, 0 non-constant; control 45 non-constant.
- Assessment for the route: mirror-equality languages appear killable by block design (parity/density arguments, e.g. ratio-2 mirrors), and soft (group-valued) ones become uniform at a chosen offset. I found no candidate obstruction CFL. The gap is offset reduction for derivations with unboundedly many constituent boundaries.
## D2 wave 4 (2026-12-28 22:22 UTC)
- `reports/audit-blockcert-B.md`: B's **half-block lemma, Theorem EL and Corollary EL (Q ∉ Bool(ELIN)) [audited] correct**; §3.1 (NonSq, NonPow_p certificates ≤ 2 on every B) correct. Clarification: "X^m ∈ L for all m ≥ 2" needs |B| above the divisor count of dm (take h large). Not audited: §1 (R1)/(R2) (rest on the paper's Lemma 4 / Theorem 3, not reconstructed), the NonPow_p ∩ R extension, §3.2–§4. Independent check (check_audit_EL_D2.py 300 6 6 4): 0 non-constant cases; control 77/297 non-constant. Bool(ELIN) is far below CFL; no bearing on closure. Next: blockcert-B §5 Lemma FO.
## A4 wave 3 (2026-12-28 22:19 UTC)
- skew-A.md §6 **Theorem C^cf** [written proof, awaiting audit]: for **every CFG** G with Cyc(L(G)) ⊆ Q and D ≡ 0 mod D₀(G): in any derivation of a word with runs in {L, L+D}, runs containing a long pure node (yield a^x, x ≥ T+D) are freely adjustable (unary CFLs are ultimately periodic), so the rigid runs conflict with every proper period. For H: a defect pair is rigid, |R| ≥ √(2ω(N)).
- Skeleton reduction [sketch]: rigid runs are read by chains (linear pieces between < 2N branch nodes of the b-Steiner tree) at fixed two-sided rates; the rigid regime is content-blind, and randomness enters only via linear coupling constraints. Coupled pumping provably cannot finish (coker = fold invariants, consistent with Prop RT). Precise open lemma for goal (2): Lemma R (skeleton-level kernel). §7: six routes scouted, one open (route 2).
- No result for the conjecture.

## A4 wave 4 (2026-12-28 22:21 UTC)
- skew-A.md §8 [assessment]: in the linear rigid regime, rate switching inside a box gives flexibility; components (maximal runs of long boxes) are trees with one invariant each; few long components ⇒ a periodic target is reachable ⇒ contradiction. So soundness forces short components, and then the derivation is a token-level adaptive two-head reading over the binary sequence v: the open case is self-similar. Open core: **Lemma U_tok** (adaptive finite two-head automata on random binary near-squares). Handover written in §8.
- Literature located (not read): Q not linear (Horváth, cited in Dömösi–Horváth–Ito–Katsura 2004); single-word, not the sandwich form.
- No result for the conjecture.

## B2 wave 1 (2026-12-28 22:03–22:23 UTC): paper §7 for PDAs — reductions, shallow runs, obstruction profile
- round8/reports/blockcert2-B2.md (complements Agent B's blockcert-B.md; written in a separate worktree because B was using mine). No result.
- **Lemma R/T [written proof; T1 48,412 cases, 0 mismatches]:** for L ⊇ Q witnesses depend only on L ∩ Pow; with two one-bit-apart blocks the §7 question is the d = 1 question for h⁻¹(L). Path patterns (T3) reduce a witness at squarefree m to "h(v)^q ∈ L for all v in a (k+1)-letter class".
- **Prop M [uses paper Thm 3]:** a Bool(OCL) set between Q and L gives witnesses at all large m with ω(m) ≥ rK.
- **Lemma SH + Theorem OC [written proof; SH 1,125,600 words, 0 mismatches]:** runs whose non-U excursions read ≤ c bits form a one-counter language. So if Q = L(P), then for every U, c there is B with: every accepting run on every primitive φ(z) at large ω(m) has a non-U excursion reading > c bits (complements stack-cost.md: long excursions, not many pushes).
- **Prop N [written proof]:** if §7 fails for a CF L ⊇ Q (CNF, N nonterminals), u^j ∈ L ⇒ j ≤ 2^{N|u|²−1}/|u| (else Prop. 12(2) gives witnesses at primes). Obstruction profile in §4. Logical map: (P) ⇒ §7 for all CF L ⊇ Q ⇒ Q not CF.
- Remark P: Pal ∪ NonSq needs certificates ≥ m/2 on reversal-closed B (T2 exact), but this is B-dependent (EL's B avoids it).
- Open: Excursion lemma (§7 of the report); smallest case = B's Offset lemma. Audit of Lemma T, SH, Prop M, N requested (D).
## D2 wave 5 (2026-12-28 22:22 UTC)
- audit-skew-A.md addendum 2: A4's **Theorem C^cf (run flexibility for every CFG; rigid runs conflict with every proper period; CFG versions of C1, C2) [audited] correct.** Skeleton reduction and §7 not audited (sketch/assessment). Lemma R open.
- audit-blockcert-B.md addendum: B's **Lemma FO [audited] correct** after filling two gaps: the suffix case (does not follow by reversal; direct computation gives the same condition s ≤ d − 2v) and centre truncations (colour by prefix/suffix images; keep B's bound by using that the centre offset takes ≤ 2 values per s). Check (check_audit_FO_D2.py 2000 9): 223 classes, 0 non-uniform prefix/suffix cuts; control 1038/2000 non-uniform.

## D2 wave 6 (2026-12-28 22:23 UTC)
- audit-blockcert-B.md addendum 2: B's **Corollary 6.1 (Q ∉ Bool(OCL ∪ ELIN)) [audited] correct relative to the paper's Theorem 3 / eq. (7)** (not re-proved; Lemma 4's forest proof checked). Subset stability of certificates, common-first-half pigeonhole, EL colour class ≥ 2, maximal-answer step and counting all verified.
- Coordinator's skew-A request: already covered by audit-skew-A.md (Lemma S, Theorem B, Lemma P, Theorem C, C^cf, C1, C2 incl. the √(2ω(N)) bound). A's own scripts reproduced: check_stretch-insert_A.py 300 7 (5028 stretches, 0 violations), check_flex-semigroup_A.py 40 11 (6.7M shift tests, 0 failures).

## D2 wave 7 (2026-12-28 22:37 UTC)
- `reports/audit-full30.md`: **infinite-ambiguity/round6 full30.md + reflected-columns.md (Q ∩ (a(ab⁺)⁺)^30 CF, arbitrary lengths): [audited] correct as a computer-assisted proof.** All tests sound and CF (length-difference witnesses implementable: min StartMis / max EndMis ⟺ lcp + lcs < L); single-vertex, reduction-to-six and equal-length steps verified by hand; solver clauses are necessary conditions (validated on 500 real tuples, 0 family mismatches). Reruns: unsat with z3 5.5.0, z3 4.13.0 and cvc5 1.5.0 (SMT-LIB export). Brute-force cover (no solver): 779,520 primitive tuples of the critical shape + 1,739 random, 0 misses, 0 unsound. Barrier only (m = 30 three-prime slice not a witness); general three-prime m open.
## A4 wave 5 (2026-12-28 22:25 UTC)
- skew-A.md §9. **C2′** [proof via paper Lemma 4]: rigid runs ≥ ω(N)+1 (replaces √(2ω(N))). Coordinator's question answered: |R| can't be bounded in general (fold-type derivations make all runs rigid); the right count is of coupling *constraints* (one invariant per rigid component), and one constraint can block several primes (check_block-support_A.py: support 4 blocks two primes at N = 12, 30). Refined open target **Lemma R′**: a sound CFG cannot block all ω(N) primes with few constraints; NonSq-type derivations (Θ(n) short components) show it again needs the kernel/count-saturation step. Same open core as B2's Excursion lemma; no duplication.
- No result.
## B wave 12 (2026-12-28 22:22–22:24 UTC)
- blockcert-B.md §7: rigid vs soft. **Marker fact [computer-verified]:** on B = {1101100010, 0111000010} no cyclic word has a palindromic or swap-mirror factor of length ≥ 8 (hereditary + 2-block check), so Pal, Pal·Pal, Cyc(Pal) and similar are constant there. Ratio-2 mirrors are bounded (l ≤ 6, m ≤ 7) [computational]. Soft group-valued concatenations tend to all-positive as d·m grows (0.98 at d = 32, m = 8) [computational + heuristic].
- No obstruction CFL found. The remaining gap is stated as the offset-reduction lemma (§5, §7). For general CFG it implies Q not CF via the paper's Section 2 and Lemma 4, so it is as hard as the conjecture.

## B wave 13 (2026-12-28 22:25–22:25 UTC)
- blockcert-B.md §8 [assessment]: Lemma FO extends to all offsets in [0, d−2v] with a periodic common part (|M|^{2π} colours). A bounded window of 2v **bad offsets**, where the variable parts meet, always remains: pair colours there carry Θ(v log|M|) bits against v bits of variable part. At a bad offset the cut condition is even-linear over the block alphabet, so EL applies one scale up, but the obstruction recurs at every scale. A proof of offset reduction needs a Lemma-9-type prescription argument for non-commutative pair interactions. I see none.

## D2 wave 8 (2026-12-28 22:39 UTC)
- `reports/audit-blockcert2-B2.md`: B2's **Lemma R, Lemma T, path patterns (T3), Prop M, Lemma SH, Theorem OC, Prop N [audited] correct** (Prop M and Theorem OC relative to the paper's Theorem 3; its OCL allows zero tests, as SH needs). Independent checks (check_audit_B2_D2.py): Lemma T 23,520 cases, Prop N unary grammar vs CYK 1800 tests, 0 mismatches; B2's own scripts reproduced. Note: (P) ⇒ Q not CF is immediate. Excursion lemma open.
- audit-skew-A.md addendum 3: A4's **C2′ (|R| ≥ ω(N)+1) [audited] correct**. Erratum in §9 assessment: the example f = δ₀ − δ₅ − δ₁₅ + δ₂₀ does not vanish mod 10; correct vector on the same support is δ₀ + δ₅ − δ₁₅ − δ₂₀.
## B2 wave 2 (2026-12-28 22:28–22:39 UTC): offset-reduction lemma (new task)
- blockcert2-B2.md §8. **8.1 [written proof]:** the literal offset-reduction lemma is false (G₀: S → xSy | ε, unambiguous, regular language; boundaries at all offsets in the unique derivation, on every B). The correct form exempts uniform constituents and is then equivalent to bounded certificates via derivations.
- **Lemma Z [proof sketch; check 569,600 (word, cut) pairs, 0 conflicts]:** on B_run = {0^d, 0^a1^e0^{d−a−e}} (e = group exponent) every group-valued fold prefix value is R_c^{N_c(x)}·F(c, boundary), N_c = mirrored X₁-pair count; non-uniform only at 2(e−1) offsets. So the depth-1 group offset problem reduces exactly to mirrored-pair counts mod o, and the design step maps this family to itself (B's §8 self-similarity made exact).
- **Prop RC [written proof]:** a single mirrored-pair-count cut needs certificates ≥ ⌊j/2⌋. Experiment: the two-level run design leaves S₃ concatenations non-constant in 14/48 cases, random blocks in 1/48. Markers/comma-free codes kill rigid comparisons but make soft ones rigid; a B for the lemma must keep entropy at every offset. No proof, no obstruction. No result.

## B2 wave 3 (2026-12-28 22:40–22:50 UTC): offset problem is purely group-theoretic
- blockcert2-B2.md §9. **Lemma A [written proof]:** in a finite aperiodic monoid, a m c = a c for a, c in the minimal ideal (Lemma K + H-triviality). **Theorem AP [written proof; check 7.99M (word, cut) tests, 0 conflicts when kernel words are present]:** on blocks C·V with a good random common part C, membership of every factor (at any offset) in an aperiodic even-linear language depends only on ≤ 8 boundary blocks (start, end, centre windows). **Corollary AP:** bounded concatenations of aperiodic even-linear and regular languages have certificates ≤ 10k + 2 on such B, so offsets are no obstruction for rigid comparisons.
- **Corollary 9.2 [written proof, uses paper (7) + B's Theorem EL]:** Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP) (extends B's Cor. 6.1 to concatenations containing NonSq, Pal·Pal, ...).
- §9.3: for general monoids the offset problem reduces to the maximal subgroup of the kernel (an H-valued fold over windows), and then by Lemma Z to mirrored-pair counts. Open: group kernels; unbounded nesting (bound the number of folds whose ends must be fixed). Audit of Lemma A, Theorem AP, Cor. AP, Cor. 9.2 requested (D). No result.
## D2 wave 9 (2026-12-28 22:39 UTC)
- audit-blockcert2-B2.md addendum: B2 §8.1 (literal offset-reduction lemma false, via S → xSy | ε) **[audited] correct**; **Prop RC** (mirrored-pair-count cut needs certificates ≥ ⌊j/2⌋) **[audited] correct** (cleaner two-filling argument given). Lemma Z (sketch) and the equivalence remark in 8.1 not audited.

## B2 waves 4–5 (2026-12-28 22:48–23:00 UTC)
- blockcert2-B2.md §10: the canonical mirrored-pair family is constant on a background-1 alphabet (written proof). But the Lemma Z chain does not close, because the boundary data are controlled by fillings (two-level designs non-constant in 6/24, 4/24, 5/36 cases; random blocks 0). §11 **Lemma Z′** (periodic background; check 296,192 pairs, 0 conflicts): one two-block alphabet handles aperiodic folds at all offsets and group folds outside 2(pe−1) bad residues. Abelian groups: residue-count classes. The remaining instance of the offset lemma (depth 1) is ∃-cut mirrored-pair counts at bad offsets. No result.
## D2 wave 10 (2026-12-28 22:51 UTC)
- audit-blockcert2-B2.md addendum 2: B2's **Lemma A (absorption in aperiodic monoids), Theorem AP, Corollary AP and Corollary 9.2 (Q ∉ Bool(OCL ∪ ELIN ∪ CAT_AP), relative to the paper's (7)) [audited] correct.** §9.3 (reduction to the kernel group) not audited (sketch level). Check: check_audit_lemmaA_D2.py 6000 5: 622 aperiodic monoids, 0 violations; control 340/4975 non-aperiodic violate. Group kernels and unbounded nesting open.

## B2 wave 6 (2026-12-28 22:54–22:56 UTC)
- blockcert2-B2.md §12: **Lemma Z′ full proof [written proof]**: for group-valued folds on B_* = {X₀, X₁} (periodic background, aligned run of length pe), F(c,x) = P·R^{N_c(x)}·Q, with P, Q determined by c and ≤ 6 boundary blocks. This upgrades §8.2 from sketch; audit requested. The depth-1 group offset lemma is equivalent to (MP) (super-blocks making ∃-cut mirrored-pair-count conditions certifiable). §10.1 proves (MP) when the all-background boundary configuration is accepted. Open otherwise.

## D2 wave 11 (2026-12-28 23:02 UTC)
- audit-blockcert2-B2.md addendum 3: B2's **Lemma Z′ (§12) as stated: incorrect**, exact failing step: block 0's full run interval can overlap the cut block's truncated interval near t = 0 (when a < ρ), and block 0 is not "boundary" under §12's definition. Counterexample: ℤ₂, d = 8, a = 1, c = 51, x = (1,0,0,0,0,0,1) vs (0,0,0,0,0,0,1): same boundary data and N, different F (check_audit_lemmaZp_D2.py 0 1: 320 conflicts). **Repaired:** add block 0's bit to the boundary data; then 0 conflicts in 3 × 68,736 tests. B2's earlier checks already included block 0, so only the statement was wrong; (MP) unaffected. §10.1 correct with D taken larger than 8f (needs 2o consecutive good residues).
## B2 wave 7 (2026-12-28 22:57–23:10 UTC)
- blockcert2-B2.md §13. Free-end ∃-cuts (E·Σ*, E·Σ*·E′) are trivial: witness-prefixed blocks give the empty certificate. Only exact concatenations matter. **Lemma NN [written proof; check d ≤ 12]:** for an abelian group fold with bilinear part γ = g11 − g10 − g01 + g00 ≠ 0, no block alphabet with ≥ 2 blocks is fully neutral; the proof is the leading coefficient of Δ(x)². So no alphabet-alone design (comma-free codes, markers, neutral blocks) can settle the offset lemma, and it reduces to ∃-cut rerouting (MP). Audit requested. No result.

## B2 wave 8 (2026-12-28 23:03–23:20 UTC)
- blockcert2-B2.md §14 (experiment; `sens_exact_B2.c`, `check_cert-exact-B2.py`): certificate complexity C1(m) of an exact S₃ concatenation E₁·E₂ on 2-block alphabets. A bad d = 6 alphabet has isolated positives (C1 = m). The run design (Lemma Z′) has sensitivity ≤ 5 but C1 = 4…9 for m = 8…14. Random d = 16 alphabets have sensitivity ≤ 5 up to m = 20 and C1 = 5→7 for m = 10…14. No empirical support for (MP) with |B| = 2. The large-alphabet regime is untested. No result.
## D2 wave 12 (2026-12-28 23:04 UTC)
- audit-blockcert2-B2.md addendum 4: B2's **13.1 (free-end ∃-cuts trivial) and Lemma NN (no fully neutral block alphabet for an abelian fold with γ ≠ 0) [audited] correct**; check_audit_NN_D2.py (ℤ₂ d ≤ 6, ℤ₃ d ≤ 4): 0 neutral pairs when γ ≠ 0. The "Meaning" assessment (reduction to (MP)) not audited.

## B2 wave 9 (2026-12-28 23:17–23:35 UTC)
- blockcert2-B2.md §15. **Lemma W [written proof]:** the paper's Thm 1 ⇐ Thm 3 step only needs certificates for the positives of ONE maximising z (weak certificates, W_K), not C1 bounded. So Prop RC and Lemma NN (statements about all positives) do not obstruct the §2 method. **Prop SN [written proof; check 1.58M tests, 0 conflicts vs control 690k conflicts]:** on support-class alphabets (support in [0,s), α and β classes) every finite-monoid fold is boundary-determined at all cuts with (c−1) mod d ∈ [2s−1, d−1]. Cor. SN: neutral factorisations of fold concatenations are certified by ≤ 4k+2 blocks. Weakest open form **(MP-weak)**: one alphabet on which every realisable answer pattern is realisable neutrally (L_odd shows the design must adapt; an adapted design exists). Audit requested (Lemma W, Prop SN, Lemma NN, Lemma Z′). No result.

## B2 wave 10 (2026-12-28 23:24–23:33 UTC)
- blockcert2-B2.md §16 (experiment, `check_mpweak-B2.py` + `sens_exact_B2.c`): (MP-weak) for single exact S₃ concatenations, m = 6..9. Support-class designs with two common windows give a passing design for 40/40 random languages (318/400 designs). One window: 39/40, and the hard case is explained by residue coupling (n ≡ 0 mod d). Joint families and the large-alphabet regime are untested. §17 summarises waves 2–10. No result.
## D2 wave 13 (2026-12-28 23:26 UTC)
- audit-blockcert2-B2.md addendum 5: B2's **Lemma W (weak certificates suffice for the paper's §2) and Prop SN (support-class alphabets: neutral cuts are centre-determined for every finite monoid) [audited] correct**; Cor. SN correct with bound 5k+2 (short pieces); Lemma W needs "m large", not "d large". Check (check_audit_SN_D2.py 20 4): 374,000 neutral-cut tests, 0 conflicts; control 39,111. Lemma NN and Lemma Z′ were audited in waves 11–12 (Z′ needed the block-0 repair). (MP-weak) open.

## B2 wave 11 (2026-12-28 23:33–23:45 UTC)
- blockcert2-B2.md §18 (experiment, `check_wcert-B2.py`, `check_mpweak-joint-B2.py`): the exact weak measure W(m) (the quantity Lemma W needs) stays at 2 for m = 8..13 on the run design, while C1 grows from 4 to 8. On a random d = 16 alphabet W ≤ 3; on a bad d = 6 alphabet W grows. A 3-language family that fails the neutral-witness test on 90/90 designs still has W ≤ 4. Joint neutral test: 15/16 pairs and 14/16 triples pass. Evidence that (W) is the right target and may hold on designed alphabets. No result.

## B2 wave 12 (2026-12-28 23:45–23:55 UTC)
- blockcert2-B2.md §19. **Prop SN′ [written proof; check 60k tests, 0 conflicts vs controls 21.8k]:** inside ANY alphabet B₀ with log|B₀| ≥ (1−η)d (e.g. the paper's OCL alphabet), a common-part fibre plus a class gives B ⊆ B₀, |B| ≥ 2, on which every finite-monoid fold is boundary-determined at cuts with residues in a prescribed bounded set S (S disjoint from W+W). This removes the alphabet-size obstacle of §15.3. With Lemma W and subset-stable Thm 3, Q ∉ Bool(OCL ∪ F) for bounded fold concatenations F reduces exactly to **(MP-weak, joint)**. Audit requested. No result.

## B2 wave 13 (2026-12-28 23:46–23:50 UTC)
- blockcert2-B2.md §20 (experiment): on SN′ designs (random common part, one neutral residue) 38/40 random S₃ exact concatenations pass the neutral-witness test for m = 6..9. The two that fail have exact weak measure W ≤ 4 (C1 up to 7). (W) held in every case tested. Final state: open step = (MP-weak, joint) (§19); unbounded nesting is a further step. No result.
## D2 wave 14 (2026-12-28 23:47 UTC)
- audit-blockcert2-B2.md addendum 6: B2's **Prop SN′ (inside any alphabet with log|B₀| ≥ (1−η)d, a C-fibre class makes every finite-monoid fold centre-determined at residues S disjoint from W+W) [audited] correct**; only the centre window matters. Check (check_audit_SNprime_D2.py 30 3): 173,600 tests, 0 conflicts; control 13,246. The reduction of Q ∉ Bool(OCL ∪ F) to (MP-weak, joint) is a correct implication; (MP-weak, joint) open. §§16–18 are experiments (not audited, per the gate).
