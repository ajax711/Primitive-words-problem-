# Scout A: closure reductions and new non-CF techniques (Round 7, agent A)

Date: 2026-12-27 (UTC). Status: [assessment]. No result.

**Summary.** I searched the literature (web search and Consensus, listed in §0), then listed eight candidate routes towards
"Q is not context-free". Each route has the statement it would prove, why it would close the conjecture, and the barrier
from prompt §5 or `RESULTS_INDEX.md` that it must avoid. Four are killed in this wave. The survivors are ranked in §3.
The top route (A1, the two-exponent sandwich) is a reformulation, not a result. It is worked in `sandwich-A.md`.
Route A2 (size lower bounds for the infinite bounded slices Q ∩ (ab*)ⁿ) was not on any earlier list I could find. A fast
kill failed (§2). It leaves one small proved lemma: polynomial-size grammars cover every gap vector outside the periodic
span W_n.

## 0. Literature actually read this wave

I read the following (abstract or full text, as stated). Everything else below is from memory and is marked so.
- Koga, *Dense languages and non primitive words*, Acta Cybernetica 25 (2022) 717–731. Correction: I read the first
  150 lines of the pdftotext extract, which ends partway into §3, not §§1–3 in full. Main Theorem 2.3: if L lies in the regular closure Γ(TL) of the thin languages and L is dense, then for all
  u, v there are z ∈ Σ*vΣ* and p ≥ 1 with (zu)^{pn} z ∈ L for every n. It also records that Sin'ya's Claim 1.1
  ("a CFL of density 1 contains a regular subset of positive density") is **false**, with counterexample
  {v : |v|_a ≤ 2|v|_b}.
- Sin'ya, *Asymptotic approximation by regular languages* (SOFSEM 2021; arXiv 2008.01413): abstract only. Every regular
  language of positive density contains infinitely many non-primitive words; Q is REG-immeasurable.
- Abstracts only: Petersen (TCS 1996), Dömösi–Horváth–Ito–Kászonyi–Mitrana (LNCS 710, 1993: Q satisfies the strong
  Bader–Moura condition), Kászonyi–Katsura (1997), Kászonyi (2010), Leupold (LATA 2010: Q is unavoidable for non-linear
  CFLs), Itô–Katsura (1991: structure of CFLs consisting of non-primitive words), Srivastava et al. (ins-/del-robust
  primitive words: the non-robust parts are not CF), Domaratzki–Rampersad (abelian primitive words are not CF),
  Brough (thesis: tools against poly-context-free languages), Amarilli et al. (2025: probabilistic membership for Q is
  tractable by circuits with negation).
- No paper later than 2022 claims progress on whether Q is CF. The newest survey-type sources (Koga 2022; Sin'ya's
  Japanese note, 2018, abstract only) still call it open.

What the literature offers as technique: pumping/Ogden/Bader–Moura (Q satisfies them, `RESULTS_INDEX.md` §4), Parikh and
Ginsburg on bounded intersections (every bounded slice (ab*)ⁿ is CF, `all-counts.md`), generating functions (unambiguous
case only), and density (Sin'ya, Koga). The non-CF proofs for the related languages (Lyndon, abelian-primitive,
unbordered, non-robust primitive) all use a regular intersection that makes the language bounded and then Ginsburg or
pumping. For Q this is excluded by `all-counts.md`. So none of the published techniques applies directly.

## 1. Candidate routes

**A1. Two-exponent sandwich.** For a finite set P of primes put Q_P = {w ≠ ε : w is not a p-th power for any p ∈ P}.
Since Q ⊆ Q_P, if Q is CF then Q itself is a CFL L with Q ⊆ L ⊆ Q_P. Statement to prove: *for P = {2,3}, every CFL
that contains every primitive word contains a square or a cube.* That gives "Q not CF". Barriers: |P| = 1 is impossible
because coPow_p is CF (devil.md T1), so the proof must use two exponents at once. The two-exponent case is the open
core noted in `R2/l6.md` (L₆ = NonSq ∩ NonCube ∩ Σ^{6ℕ}, CF status open) and in round 6 `partner.md` Lemma A. Not on the
closed list. Survives. Caveat: this statement is *stronger* than "Q not CF". It is only worth working if the
two-exponent structure is easier, or if a CF sandwich (a barrier) can be found quickly.

**A2. Super-polynomial grammar size for the infinite bounded slices K_n = Q ∩ (ab*)ⁿ.** If Q has a CNF grammar with g
nonterminals, the Bar-Hillel product with the (n+1)-state automaton of (ab*)ⁿ gives a CNF grammar for K_n with at most
g(n+1)² nonterminals. So "min CFG size of K_n is n^{ω(1)} along some sequence of n" implies Q not CF. The finite-slice
version (Q ∩ Σⁿ) is dead because Q ∩ Σⁿ has NFAs with n^{2+o(1)} states (`rectangles.md` Cor 3.3). The infinite slice K_n
has no NFA, the parity trick fails on unbounded gaps, and fixed-cut rectangle covers of K_n do not exist at all (already
{(y,z) : y ≠ z} ⊆ ℕ² is not a finite union of rectangles), so the rectangle barrier does not apply literally. Barrier B1
concerns finite index, not size. Not on the closed list. Survives (§2).

**A3. Sin'ya's quantitative statement.** "Every CFL of positive upper density contains a non-primitive word" implies the
conjecture (Q has density 1). Koga's theorem covers only Γ(TL). Barriers: factor-density is useless, since E′ =
{|w|_b = |w|_a + 1} is a dense DCFL inside Q (`density.md` O4). Asymptotic density: Claim 1.1 is false (Koga), and the
standing density caps (Prop P, Thm P_K, Prop K, T8) cover only restricted classes. BIG and UMR are sound with positive
density and their CF status is open (round 6 `r8_density.md`). The statement is stronger than the conjecture and would
need to beat every candidate dense subset. Survives with low rank.

**A4. Closure under CF substitution and cyclic shift.** Extend the transduction search (`R4/transduce.md`,
`closure.md`) to compositions with CF substitutions and Cyc, aiming at a known non-CF image. Barrier: every such image
still has a semilinear Parikh image, and the targets that are not rational images of Q (`transduce.md`) require
equality constraints between distant factors, which monotone images of a set containing almost all words cannot create.
Proving the image non-CF would need its own pumping proof, so this does not escape the Ogden ceiling (`R4/ogden.md`).
**Killed** as a closure route: no target with a non-pumping non-CF proof is available.

**A5. Logical locality.** CFL = ∃(nested matching) FO[<, M] (Lautemann–Schwentick–Thérien, from memory). Hanf or Gaifman
locality would bound what φ can see. Barrier: the linear order destroys bounded degree; with successor only one needs
MSO, which is equivalent to tree automata, i.e. to the grammar. **Killed** (reformulation with no new invariant).

**A6. Incompressibility (Kolmogorov) pumping.** Choose an incompressible w and argue on the parse of a near-power.
Barrier: by the Ogden ceiling theorem every iteration lemma is a weakening of "Q is CF", and the random-witness choice is
already the single-flip program (round 6 §0), whose missing step is detector escape. **Killed** (no new ingredient).

**A7. Itô–Katsura duality.** CFLs contained in the non-primitive words have a known structure (Itô–Katsura 1991, abstract
only). One would need a CF-preserving construction that turns a grammar for Q into a CFL of non-primitive words with
forbidden structure. I found no such construction: every CF operation applied to Q stays inside Q or adds arbitrary
words. Survives only as an idea, lowest rank.

**A8. Poly-context-free (finite intersections of CFLs).** Prove that Q is not an intersection of finitely many CFLs,
which is stronger. Barrier: `G_sizebounds.md` §6 shows the k-intersection question is as hard as the main problem, and
Brough's tools work through bounded intersections, which are CF for Q. Survives with low rank, no plan.

## 2. Route A2 examined: the fast kill fails; one partial lemma [computational + written proof, awaiting audit]

*First attempt (withdrawn).* Call a set of chords (i, i + j n/p mod n), one per prime p | n with 1 ≤ j < p and x unequal
at the two ends, a witness system. If every primitive gap vector x had a witness system whose chords are pairwise
non-crossing **and vertex-disjoint**, an interval grammar with O(n³) nonterminals would generate K_n: each chord tests
x_i ≠ x_{i′} by nested rules N → b N b | b M | M b around the inner interval. Vertex-disjointness is needed, because
the b's of one gap can be paired by the stack only once. (For binary words, conjecture F5 of
`context-free/reports/scout.md` may share endpoints, since letters are finite-state data. Gaps are not.)
`round7/scripts/check_scout_A.py` shows the following.
- With shared endpoints allowed, a non-crossing witness system exists in every test: n = 6 over 4 letters, exhaustive
  (4020 words); n = 12 over 3 letters, exhaustive (530,640); periodic-sum samples at n = 30, 42, 60.
- With vertex-disjoint chords it fails: for **every** word at n = 6 (a diameter and a chord of length 2 on six points
  always cross or touch), and for 7,092 of the 530,640 words at n = 12.

So the cheap construction does not exist, and A2 is not killed. This is why `all-counts.md` needs signed sums.

*Partial lemma (outside the periodic span).* Let W_n = Σ_{p|n} V_p ⊆ ℚⁿ, where V_p is the space of vectors invariant
under the cyclic shift σ^{n/p}. Put f = ∏_{p|n} (1 − σ^{n/p}) e₀, an integer vector with entries in {−1, 0, 1} (the subset sums Σ_{p∈T} n/p are distinct mod n; D's nit, replacing the
weaker bound 2^{ω(n)} stated here first). Then the language of words in (ab*)ⁿ whose cyclic gap vector x has ⟨σ^j f, x⟩ ≠ 0 for some j is CF,
with a grammar of size polynomial in n. It contains exactly the gap vectors outside W_n, and all of these are primitive.
*Proof.* For v ∈ V_q, ⟨σ^j f, v⟩ = ⟨e₀, σ^{−j}∏_p(1 − σ^{−n/p}) v⟩ = 0 because (1 − σ^{−n/q}) v = 0. So every vector of
⋃_p V_p, hence of W_n, is orthogonal to all shifts of f, and a vector with a nonzero product is outside W_n, in particular
primitive. Conversely, the discrete Fourier transform of f at frequency k is ∏_p (1 − ω^{k n/p}) with ω = e^{2πi/n}. It
vanishes exactly when some p | n divides k. V_p is spanned by the characters of frequencies divisible by p, so W_n is
spanned by the characters with gcd(k, n) > 1. The shifts of f span the characters with gcd(k, n) = 1, that is W_n^⊥.
Hence x ∉ W_n gives some j with ⟨σ^j f, x⟩ ≠ 0. For fixed j the test is a one-counter scan that adds f_{i−j} per b in
gap i, with a nondeterministic guess of the sign. Its size is O(n · max|f|) = O(n²). The union over the n values of j
has size O(n³). This counts PDA size; the equivalent CFG is larger but still polynomial (D's nit). ∎ [audited] (D)

*Status of A2.* Every primitive gap vector outside W_n is covered with polynomial size. The whole question is about
primitive vectors **inside** W_n (the devil region of `R2`). There a single linear test is impossible: every functional
that vanishes on all V_p vanishes on W_n. `R2/r3_offw.md` Theorem X gives restricted-class barriers there. A
super-polynomial lower bound would have to come from K_n ∩ W_n, which is not a regular slice. I know of no lower-bound
technique for CFG size of bounded languages beyond rectangle and counting arguments, and neither applies.
Survives at rank 2. First task: decide whether the construction of `all-counts.md` can be implemented with
poly(n) nonterminals. If so, A2 is dead. (Correction, wave 5: that would kill A2 but not the size route.
A lower bound of ω(1) labels per interval already gives "Q not CF"; see `audit-size-A.md` §3 and `labels-A.md`.)

## 3. Ranking of survivors

1. A1 (two-exponent sandwich): worked next, `round7/reports/sandwich-A.md`.
2. A2 (size of K_n): first task in §2.
3. A3 (Sin'ya density): only if A1 dies; the first task would be the CF status of BIG.
4. A8, A7: no concrete plan.

Killed: A4, A5, A6.

## 4. Addendum after wave 3

*Pointer (wave 4):* A2 was reopened at the coordinator's request; see `size-A.md`.

- A1 killed: `sandwich-A.md` (the sandwich statement is not known to follow from the conjecture, and in the single-flip program it has
  strictly weaker hypotheses, Lemma S there).
- A2 dropped [assessment]. Literature checked: Filmus (IPL 2011), Gruber–Holzer–Wolfsteiner (2018), Mengel et al. (2025),
  Lavado–Pighizzini–Seki (2012), abstracts only. Known CFG-size lower bounds for explicit languages are rectangle and
  communication arguments on finite languages, and for bounded languages only Parikh-type size bounds in the number of
  variables. None separates poly(n) from n^{ω(1)} for a bounded slice whose fixed-cut structure is not a rectangle
  family. Without such a technique the route cannot produce a lemma a final proof would use. Open first task, for the
  record: is the grammar of `all-counts.md` implementable with poly(n) nonterminals?
- A3 dropped: it is the DENSE-SOUND problem (`R2/r5_dense.md`, round 6 `r8_density.md`) in its strongest form, with no new
  ingredient.
