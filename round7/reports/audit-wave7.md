# Audit of copygap-B.md, sparsity.md, and the kill reasons in scout-B2.md

2026-12-27 23:25 UTC. Auditor: agent D. Status: independent audit of the versions in commit 989e2a8. No sec. 7 result is claimed in them, and none follows.

**Summary.** Lemmas I and J are correct. The list of ways in which a mismatched piece can be sound is incomplete (sec. 1), so Lemma AC, even if proved, would not close the (H2) gap. sparsity.md is sound, and its reason for stopping can be strengthened: at the
cover level the sparsity step is *false* (sec. 2). In scout-B2.md, **two routes are listed as dead without a sound reason: B15 (global ply) and B13 (uniformity of one grammar). Both should be listed as open.** B10 and B12 are parked, not killed (sec. 3).

## 1. copygap-B.md

| claim | verdict |
|---|---|
| Lemma J | correct for rings whose turn vector has two nonzero entries (then {\|p\|,\|q\|} is the support) |
| pairs language is CF; Sigma = copy section, not automatically CF | correct; agrees with audit-global-ply.md G7, found independently |
| {s : ss in L} contains all L_1 cap L_2 (with a split marker) | correct |
| Lemma I | correct under its hypothesis \|s_l - t_l\| = 1 at mismatches; the formula fails without it (260 of the tested pairs over {2,3,4}) |
| "Soundness does not rule mismatched pairs out" | correct, and true more often than stated |
| "There are two ways for a mismatched piece to be sound" | **incomplete**, see below |
| "differ both early and late ... a deep enough piece should meet Delta" (assessment) | **false in general** |
| Lemma AC "is false without the protection hypothesis: take P = L_1 x L_2" | true, but not proved there; example below |

**Sign protection is much wider (D) [written proof, awaiting audit].** Let T^s_l(u) = u_l - T^s_{l+1}(u)/s_l, as in the shell report. On a diagonal point the coefficient of v* is eps(psi_s(u) - psi_t(u)), with u - 1 in both chain cones, so all T^s_l, T^t_l >= 0 there (for u-1).
*Claim.* Suppose s_{M-1} >= t_{M-1}, s_{M-2} <= t_{M-2}, s_{M-3} >= t_{M-3}, and so on, alternating. Then psi_s - psi_t has a constant (weak) sign on the common cone, so for one eps a piece with residue digits (0..r-1) as offsets misses Delta, whatever the digits. *Corrected:* the first version said this for all offsets; that is false. For arbitrary offsets it needs the multiplicity of v* to exceed a bound depending on the offsets.
*Proof.* Let D_l = T^s_l - T^t_l, so D_M = 0. If D_{l+1} <= 0 and s_l >= t_l, then T^s_{l+1}/s_l <= T^t_{l+1}/t_l, so D_l >= 0. If D_{l+1} >= 0 and s_l <= t_l, then D_l <= 0. Induct downwards. With residue digits the coefficients are T_l = floor((u_{l+1} - T_{l+1})/s_l) style integer divisions, which are monotone in the same way, so the integer coefficients keep the sign and a v* coefficient >= 1 is impossible on Delta. ∎
This covers every pair that differs in exactly one position, anywhere, and pairs that differ in both the first and the last position (80 such pairs for M <= 6 over {2,3}). They have index 1 or a short common suffix, so they are not "protected" in the sense of Lemma AC. A sound P may therefore violate the hypothesis of Lemma AC.
The hypothesis must at least admit alternating pairs.

*Example for the last row.* Configurations (u,i) on two tracks, |u| = l, i counting from 0 to 2^l - 1, alternately reversed: u constant and i increasing is an intersection of two CFLs. There are 2^l words of length about l 2^l (polynomial growth), and every window of length >= 4l+3 shows 2^l different patterns (a window this long contains a whole block).

## 2. sparsity.md

| claim | verdict |
|---|---|
| ply bounds the weighted count, not the number of types | correct. The boundary terms need R much larger than KM, not only R > K |
| one-sided example: unique representation, all 2^{M-1} words | correct |
| shares 25%, 12.5%, 6.2% | correct |
| "I do not know a two-sided cover with exponentially many light types and low ply" | **answered below: it exists on shells** |
| "The first implication is the one that fails as stated" | for grammars it is open, as C says in the registry; for covers it is false, by the example below |

**Two-sided example (D) [written proof, awaiting audit].** Let s(x) in {2,4}^{M-1} be C's ratio word of x - 1. Take the mirrored chain basis with word w and integral digits as offsets: the x-digits must follow C's rule, so that s(x) = w; the y-digits range over all residues 0..r_l - 1; the coefficient of v* is >= 1.
All data are as in Prop. 4 (K = 5, offsets O(M)). For fixed z only w = s(x) is possible, and then the digits and the sign are determined, so the ply is <= 1. A diagonal point has equal x- and y-digits and equal roots, so its v* coefficient is 0 and it is avoided everywhere. All ratios are >= 2, so on a shell the chain coordinates are >= 0.
Hence every shell point with different roots is covered, and all 2^{M-1} types occur, each of weight about 2^{-(M-1)}. Points with equal roots and x != y are left out (10.6%, 10.9%, 2.1% in the tests). Adding C's audited shell family covers them. **The union covers the shell off the diagonal, with 2^{M-1} types and ply <= s + 1 = O(log R log(RM)).** ∎
So the sparsity step and the weight lemma (sparsity.md sec. 5) are both false for covers of one shell. A proof must use the fixed grammar; note that here y must copy a word computed from x, which is again the copy condition. Stopping route 3(b) in its stated form was justified.

## 3. Kill reasons in scout-B2.md

| route | stated reason | verdict |
|---|---|---|
| B8 first moment | count of forms is polylog in the shell cover | O1 correct. **Kill sound at the cover level**; Prop. 1 of global-ply.md is the better reason, since it covers every base point with coordinates poly(M). It is not a kill for actual grammars |
| B9 amplification | low-ply covers of S_N | **partly sound.** The cited laminar covers are audited near U only, and their total-ply step is a sketch (RESULTS_INDEX line 278, STOP_REPORT). global.md itself leaves one construction gap. It refutes "choices multiply" there, not everywhere on S_N |
| B10 unboundedly many marker patterns | no structure theorem | **not a kill: no tool is known.** The Ogden remark concerns iteration lemmas only. Should be "parked, open" |
| B11 Shamir-type count | alternative certificates exist | **sound**, and there is a simpler complete reason: for any single w, (Q minus {w}) is a regular restriction of a CFL, and w can be added with one tree. So no inherent lower bound can hold for each word, only for suprema |
| B12 Wich's methods | proofs not readable | parked, as B says. Untested, not dead |
| B13 one grammar for all m | O2: no counting dichotomy | **kill unsound**, see (a) |
| B14 super-heterogeneous base points | lattice index is a product over all edges | the conclusion holds for one-box arguments with coordinates poly(M), by Prop. 1 of global-ply.md. The stated reason is an assessment; the premise "valid trees are forced to be shallow" is not true for all pieces, since Prop. 1 uses long chains inside one scale class |
| B15 global ply, lower-bound side | expects a global polylog cover | **kill unsound**, see (b) |

**(a) B13.** O2 shows that sets {r : (r,r) in C} with C an arbitrary CFL have no dichotomy "O(1) or >= m^c". That refutes an inference, not the statement about grammars with L(G) = Q: no such C has been derived from a sound and complete grammar.
Two more points. The stated example does not have Theta(log M) members of length M: for M <= 3000 the mean is 1.6 and the maximum 4. It is repaired by a_1 = 1 and a free last block (3, 6, 9, 11 members for M = 10, 100, 1000, 3000).
And all members of that repaired family start with the same ratio 2, so their forms share the zero e_1 + 2e_2. So even for it the conclusion wanted (an uncovered word) holds. The dichotomy should read "small common zero, or many forms", and that version is untouched.
Finally, "many forms give high ply by O1" fails for light types (sec. 2), so a proof of B13 needs a second new idea. **Status should be: open. It is the only route listed that uses the fixed grammar; lemma (U) is its exact statement.**

**(b) B15.** The reason is a conjecture ("I expect a global polylog cover to exist") with no construction. C's global-ply.md sec. 2 gives evidence against the obvious construction: chains built for one profile stay valid at many others, and the natural union has exponential ply on shells. Its first step (points of norm O(M) by single-point pieces) is
correct. The local covers do not decide the matter, because Prop. 1 concerns one box. **Status should be: open in both directions; a proof gives L^c, a construction closes the cover-level route.**

The sentence "No live route remains" in scout-B2.md is therefore too strong. The unresolved statements worth further work are the global ply lemma (shell-cover-barrier.md sec. 6) and lemma (U).

## 4. C's check of my own audit

`check-of-audit-global-ply.md` found a gap in **my** version without (H2) (audit-global-ply.md sec. 5): (H1') does not give psi_s(x-y) != 0 on the skeleton sets. **C is right; the gap is mine, the repair is C's.** I checked C's Repair 2 by reading (denominators divide a product of at most W of the a_l; equal multiplicities of v* and twin cancel;
the x- and y-edge multiplicities can be chosen >= 0 with the required differences): correct. The statement stays a restricted-model statement, because (H1') and (H3') are unproved.

**Not audited here (see `audit-size-A.md`):** `size-A.md` (Agent A, wave 4) arrived while this report was being written. Its Theorems 1, 2 and Propositions 3, 4 are still [written proof, awaiting audit].

## 5. Tests

`round7/scripts/check_audit_wave7.py` (35 s, standard library, B's and C's scripts not opened), no failure:
- Lemma I on 739 pairs by integer elimination.
- Alternating pairs: 600 for M = 3 to 6, never both signs on 1,650 sample points each; of the other pairs, 626 of 700 show both signs.
- Two-sided example: all 262,144 shell points for M = 3, R = 8; 60,000 random points each for M = 4, R = 8 and M = 5, R = 40. All 2^{M-1} words occur, the chain coordinates are always >= 0, and x = y is never covered. The union with C's family was not run; it follows from the audited Proposition.
- Alternation with residue digits: 38 pairs for M = 4, all diagonal points with entries < 12, one sign each; with larger offsets both signs occur (M = 2), which is why the claim was corrected.
- Copy example: least window length 11 for l = 2 and 15 for l = 3.
- Counts for O2. B's and C's scripts were rerun and pass.
