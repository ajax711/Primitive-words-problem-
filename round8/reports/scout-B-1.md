# Scout B-1: the positive direction (a CFG for Q, or for Q ∩ (ab*)*), Round 8

Date: 2026-12-28 (UTC). Status: [assessment] unless marked. Agent B. No result.

## 0. What the positive side already knows (read, not redone)

- Per n: K_n = Q ∩ (ab*)ⁿ is CF (`all-counts.md`, audited); polynomial size for many n (`size-A.md`, audited);
  O(1) labels per interval for every *single-anchor flat* family (Spine Lemma, audited in
  `round8/reports/audit-labels-repairs-B.md`).
- Uniform (all lengths at once), binary world: the reflection/fold certificates (`R4/reports/builder.md`,
  `builder2.md`: Cyc(D ∪ GB ∪ RD ∪ RGB) ⊆ Q is CF and contains every primitive word of length ≤ 17, density → 0),
  the walk/piece operators T, U (`R4/reports/walk.md`, `round6/reports/balanced.md`: CF subsets of Q of density
  n^{−1/4}, n^{−ε}), and the scale-transfer cap (`round6/reports/r8_density.md` Thm D: finite towers have density
  → 0). Every positive-density sound certificate found so far (G⁻, F_K, UMR, ULP, BIG, G) needs **one unbounded
  comparison straddling a CF structure** (a second counter next to the fold or piece stack); BIG is proved not CF
  (`round6/reports/big-followup.md`); G⁻, F_K, UMR, ULP are open.
- Obstacles with proofs: Theorem R (`R2/l6.md` §4: no CFG exposes ≥ 3 points at fixed fractions of the length),
  Lemma S / Prop N (`builder2.md` §3: coprimality of fold counts is not semilinear), Prop K (`R2/r6_build.md`:
  regular fold conditions have exponentially small density).

So the question for B is sharper than "find a grammar": **which K_n mechanism can be made uniform in n, and what
exactly stops the rest.** The K_n mechanisms (direct chords, spine anchors, signed sums) all place comparisons at
offsets n/q, n/q + p^a, Σ_T n/q, i.e. at fractions of n that depend on the prime set of n.

## 1. Routes (each checked against round8 prompt §3 and round7 §5)

**B1. Label-side stress test (per n, O(1) labels).** Push the O(1)-label constructions to every family that A or D
proposes as a handle, until either all of K_n is covered with O(1) labels (that would kill A's route: a barrier,
reported as such) or a family resists every O(1)-label mechanism (that family goes to A). Not closed: the label
target is open and the prompt asks B to test it. First target: D's open even family 2e₀ + e_{n/2}
(`audit-labels-A.md` §4). **Wave 3.**

**B2. Generalised partners.** The anchor-partner soundness argument does not need equal lengths: an anchor {a, b}
with sign σ and a partner {a + k₁n/q, b + k₂n/q} with sign ≠ σ refute n/q-periodicity for any k₁, k₂. Partners may
then nest inside the anchor arc. This enlarges the Spine Lemma to laminar patterns. Check whether the nested form
keeps O(1) labels. **Wave 3, with B1.**

**B3. Two superposed anchored structures** (A's `labels-A.md` §5 "before that" question). Decide whether O(1)
hardwired anchor options avoid each other for two shared-gap structures with independent rotations. Expected: yes
(bad relative offsets form O(ω) residues per option, so two options with disjoint bad sets suffice). If so the
family is dead and A needs nested multi-scale words. **Wave 4.**

**B4. Lifting per-n grammars to one grammar.** A uniform grammar must place every comparison without knowing the
primes of n. Make precise which K_n mechanism survives uniformisation: fixed-fraction chords (finitely many primes,
at most one tied fraction per derivation by Theorem R), fraction-free mechanisms (fold, reflection, pieces), and
nothing else known. Output: the exact obstruction family for "fraction-free + one tied fraction" grammars, stated
for A and C. Not closed: the closed items are certificate-exposure arguments for *lower bounds*; here the statement
is about what a construction can use, and the family is handed on as a test set, not as a proof. **Wave 5.**

**B5. Fold with an exact chord.** Combine one exact chord (n/2 or n/3) with a fold window. Quick analysis: both
must be mirror pairs of one axis or the chord crosses the fold; and a length tie between the fold region and the
chord forces a third tied segment (Theorem R), so the window collapses to the chord's inside, of half-length n/4,
which kills only p ≥ 5. So "fold + one chord" leaves p = 3 (with a 2-chord) or p = 2 (with a 3-chord) uncovered:
the L₆ core again. **Killed in this scout** (argument in §2).

**B6. Uniform signed sums.** A nonzero linear test vanishing on W_n has support ≥ 2^{ω(n)} at offsets Σ_{q∈T} n/q
(cyclotomic barrier, `context-free/old_campaigns/claude_2026-11-07_to_11-08/campaign/round1/E_constructive.md` Lemma 5). Placing ≥ 3 of them uniformly is Theorem R. **Killed**
as a uniform mechanism; it stays a per-n mechanism.

**B7. Marker-world BIG.** In K = Q ∩ (ab*)*, "one gap exceeds the sum of all other gaps" is sound and CF
(a b^y w with y > |w|_b, then cyclic closure). It is the marker analogue of BIG and of the unique-maximum
certificates; like them it has density → 0 on (ab*)ⁿ with bounded gaps. Recorded as a CF piece for B4's union;
not a route by itself.

## 2. The kill of B5 (sketch, [assessment])

Let the exact chord be {i, i + n/2} and let the fold have axis c, comparing w_j with w_{c−j} for j in a half-arc H.
A CFG checks both only if the chord is laminar with the mirror pairs, so i + (i + n/2) ≡ c: the chord is a mirror
pair. Builder's Lemma D needs H to contain a complete residue system mod d for each period d = n/p it must kill.
If the fold is unconstrained by length (any c, H up to a half-arc), this is builder's Theorem D, of density → 0.
If H is to be confined to the chord's inside or outside (to tie its length to n through the chord), then
|H| ≤ n/4, so it kills d ≤ n/4 only, i.e. p ≥ 5 (p = 4 is not prime). A second exact chord for p = 3 is a third tied
segment. So the fold does not remove the two-prime core.

## 3. Order of work

Wave 3: B1 + B2 (nested anchors on the even family). Wave 4: B3. Wave 5: B4 write-up of the obstruction family.
Then re-scout (scout-B-2.md) as required by prompt §5.
