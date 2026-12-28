# wfc-C: the sandwich question for F_dbl, windowed fold counts, a uniform candidate up to length 30, and the family H

Date: 2026-12-28, C wave 7 (17:02–17:25 UTC). Status labels per section. **No result** for the conjecture.
Scripts: `round8/scripts/check_wfc-C.py` (stdlib; soundness, families, small coverage),
`round8/scripts/check_wfc-C.c` (coverage over all Lyndon words, n ≤ 33).

## 0. Summary

1. **Sandwich for F_dbl: yes.** F_dbl lies in a sound fold CFL: B's CRrun piece (`frontier-B.md`), checked for
   j ∈ {2,…,7,10}. It also lies in the windowed-fold-count move WFC(1,6) of §2 for all j ≤ 20. So F_dbl is
   **not** an obstruction, even though Theorem U (audited) shows that count-equation, chord∩regular and regular
   moves miss it.
2. **Identical marks F_id** (D = E) escape B's whole battery and A's four derived-fold sandwiches (j = 2…10, both
   letter orientations). They fall to WFC with window 1. The plain mismatch count (window 0) misses exactly the
   cases 5 | j, as predicted by the orbit count (§3).
3. **Lemma W** [written proof]: for every axis of a cyclic word, every window pattern of the mirror comparisons
   has a count divisible by the exponent. This contains Lemma D of `cl5refute.md` (window 0) and B's Lemma DA*
   as special cases. Each WFC move with bounded window W and bounded exact counts ≤ R is a CF subset of Q.
4. **A uniform candidate** [computational]: C₀ = CE_strict(3) ∪ WFC(1,6), a finite union of sound CF languages,
   certifies **every primitive binary word of length ≤ 32** (exhaustive over Lyndon words; no bounded-slice moves
   used). With the looser count move and bounded slices: length ≤ 33. Soundness: 267,106 non-primitive words of
   length ≤ 34, none accepted. B's battery stopped at 26 (escapes at 27), so this is a strictly stronger battery.
   It goes to B and D as a candidate. It cannot be a grammar for Q: see 5.
5. **A's O1\*** (Theorem U*, audited) is covered by WFC(1,2) at token level when pR is odd (§4b; Prop. O1*-W [audited] by D, audit-wfc-C.md). For pR even, D's Prop E (o1star-even-D.md, [audited] by C in audit-o1star-even-D-by-C.md) gives WFC(1,1) on axis 2i₁. So all of O1* has a CF sandwich and is not an obstruction.
6. **The family H** (near-squares with even local counts and random content) escapes C₀ and every WFC(W,R) with
   fixed W, R once the length is large. Observed: block-coded H with 1600 and 2400 runs escapes run-level WFC(1,6),
   and at letter level (n ≈ 11,200) the smallest nonzero pattern count over all axes is 284 (W=1), 36 (W=2),
   34 (W=3), far above R. Theorem V (§5) states this as a scheme-level obstruction [proof sketch]. The no-sandwich
   statement for H is the open lemma I hand to A.

## 1. F_dbl and F_id against the existing fold batteries [computational]

`F_dbl(j, L, D, E)`: run vector r_i = L + D[i ∈ 2jℤ] + E[i ∈ 1+3jℤ] over ℤ_{6j}, word ∏ a^{r_i} b.
`F_id`: D = E (identical marks); the generic version puts the 2-orbit at e₀ + 3jℤ. The battery table was produced by a scratch script that imports `check_frontier-B.py` (BATTERY) and `check_derivedfold_A.py` (in_sandwich); it is reproduced by `check_wfc-C.py battery`.

| family (j ∈ {2,…,7,10}; (L,D,E) as listed) | B battery (frontier-B) | A derived folds (L_F, L_s, L_ℓ, L_2), both letter orientations |
|---|---|---|
| F_dbl, (L,D,E) ∈ {(3,6,12),(3,12,6),(3,30,60)} | covered by CRrun in every case | none |
| F_id (e₀ = 1), (L,D,E) ∈ {(3,6,6),(4,12,12),(3,30,30)} | **none** | **none** |

Theorem U holds for F_id too (j ≥ 2; added to `uniform-moves-C.md`, check in `check_fdbl-C.py`: 24 cases, 0 failures).

## 2. Lemma W and the WFC moves

**Lemma W [written proof].** Let v be a cyclic sequence of length q over a totally ordered set, t ∈ ℤ_q an axis,
cmp_i = sign(v_i − v_{t−i}), and for W ≥ 0 and P ∈ {−1,0,1}^{2W+1} let c_P = #{i : (cmp_{i+u})_{|u|≤W} = P}. If v has
period d (d | q, d < q), then (q/d) | c_P for every P.
*Proof.* cmp_{i+d} = sign(v_{i+d} − v_{t−i−d}) = sign(v_i − v_{t−i}) = cmp_i, so the set of positions with pattern P is
invariant under i ↦ i + d. That shift acts freely on ℤ_q with orbits of size q/d. ∎

**Certificate.** If for some axis t the gcd g of some pattern counts is coprime to q, then v is primitive. If
v_i are the run lengths of a word with single-letter separators (or the letters themselves), the word is primitive.

**CF realisation [written proof sketch].** Rotate the word so that it starts right after one fixed point of the axis.
Then the axis pairs positions s and n − 1 − s (up to one fixed letter), i.e. the word is one mirror structure. A grammar
generates mirror pairs outside-in, computes the sign of each pair (for letters directly; for runs by the nested
run comparison of A's Lin_ℓ grammar), keeps the last 2W signs in its finite state (consecutive mirror pairs are
consecutive in the nesting), and counts occurrences of finitely many chosen patterns up to R + 1. Requiring exact
counts c₁, …, c_s ≤ R and q ≢ 0 mod p for every prime p | gcd(c₁, …, c_s) is finite-state. The language is
closed under cyclic shift. There are finitely many choices of patterns and counts, so WFC(W, R) is a finite union of
CF languages, each ⊆ Q. Window 0 with a single pattern "≠" is Lemma D / A's derived folds; dominance (B's DA*) is a
different, order-based device and is not contained in WFC.

**CE_strict(K).** Either the counts ≤ R of factors of length ≤ K have gcd coprime to n (finite-state), or
α c_f − β c_g = ±1 for factors f, g of length ≤ K and α, β ∈ {1,2,3} (one counter). Both are sound (a k-th power has
all cyclic factor counts divisible by k) and CF.

## 3. Why window 0 fails on F_dbl and F_id exactly when 5 | j, and why window 1 works [written proof sketch + computational]

Mark set S = D₃ ∪ E₂ with D₃ = 2jℤ_q (3 points), E₂ = e₀ + 3jℤ_q (2 points), q = 6j. For an axis t, the mismatch set is
M_t = M_D ∪ M_E, where M_D is invariant under +2j (so |M_D| ∈ {0, 6}) and M_E under +3j (|M_E| ∈ {0, 4}). If M_D = ∅,
M is 3j-invariant, which is compatible with a square. If M_E = ∅, it is compatible with a cube. Otherwise generically
|M| = 10, i.e. 5 mismatched pairs. The oriented set {i : v_i > v_{t−i}} is invariant under the period, so the
exponent divides 5: a certificate exactly when 5 ∤ q. Check (`check_wfc-C.py fam`): uncovered at window 0 exactly for
j ∈ {5, 10, 15, 20}.

With window 1 the axis can be put next to the D-orbit's axis of symmetry (t = 1 for F_id: D is symmetric about 0, so
1 − d is adjacent to −d ∈ D). Then each D-point sits in a local cluster (mark, reflected mark) whose window patterns
occur 3 times. The E-points stay isolated, and their patterns occur 2 times. gcd(3, 2) = 1 is a certificate. When all
clusters are more than 2W + 1 apart, the pattern counts are cluster multiplicities and do not depend on j. Observed vectors:
F_id(j, ⌊j/2⌋), axis 1: counts {2,2,2,2,3,3,5,5}. F_dbl, axis 3: a unique cluster around 0 gives counts 1. Check:
F_dbl and F_id uncovered at window 1 for no j ≤ 20; also O1 (u(p,R) = 1_{pℤ ∪ Rℤ}, p ≤ 13), which defeats B's battery (`frontier-B.md`), is covered at letter level by WFC(1,6).

**The structural invariant.** Every axis-dependent count of a pattern that involves only D-marks is divisible by 3,
and of one that involves only E-marks by 2. A certificate needs an axis where D-patterns and E-patterns are told
apart, or where a mixed D–E interaction occurs an odd number of times not divisible by 3. With identical marks and
window 0 this fails. Any window ≥ 1 restores it.

## 4. The uniform candidate C₀ [computational]

`check_wfc-C.c` (C, FKM Lyndon enumeration). C₀ = CE_strict(3) ∪ WFC(1,6) at letter level, no other moves:

| n | 20 | 24 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
|---|---|---|---|---|---|---|---|---|---|
| Lyndon words | 52,377 | 698,870 | 2,580,795 | 4,971,008 | 9,586,395 | 18,512,790 | 35,790,267 | 69,273,666 | 134,215,680 |
| escapes | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Smaller variants: WFC(1,2) ∪ CE_strict(3) has 0 escapes for n ≤ 26. The minimal variant CE_strict(2) ∪ WFC(1,1) (CE also
capped at count 1) has 0 escapes for n ≤ 26 and at 28, but 6 at n = 27 (near-squares such as
aaaaaaaabaaaaaaaabaabaabaab), so counts up to 6 or K = 3 matter there.

With the looser count move (gcd of all ≤ 3-factor counts = 1) and the slices "≤ 4 b's or a's / ≤ 8 runs":
0 escapes for n = 33 as well (260.3M Lyndon words).
Soundness: `sound3`-type test: every non-primitive binary word of length ≤ 34 (267,106 with repetitions) rejected
for (K,W,R) = (3,1,6); length ≤ 30 rejected for (3,2,12). Python check: `check_wfc-C.py sound 9 1 6` (1404 vectors, 0).
B's 27-escapes (near-squares X b^k X b^{k+1}) are covered by C₀.

## 4b. A's O1* (o1star-A.md, Theorem U* audited by D) is covered by a window-1 token fold [written proof]

O1*: tokens a b^{x_i}, i ∈ ℤ_{pR}, x_i = β on M = pℤ ∪ Rℤ, α elsewhere (α ≠ β unbounded). Theorem U* excludes folds
with a *bounded total* number of mismatched chords. WFC bounds only the counts of the *chosen* patterns, so it is not in
that class.

**Prop. O1\*-W.** Let 3 ≤ p < R, gcd(p, R) = 1, pR odd. At token level, take axis c = 1 (token i ↔ token 1 − i) and window 1.
Some nonzero window pattern occurs exactly once or exactly twice. Since the number of tokens pR is odd, Lemma W gives
exponent 1: the word is certified by WFC(1, 2).
*Proof.* M = −M, so 1 − i ∈ M ⟺ i − 1 ∈ M, and cmp_i = [i ∈ M] − [i − 1 ∈ M] up to the global sign of β − α. Two
consecutive elements of M lie in different lattices (p, R ≥ 3). By CRT, the systems (i ∈ pℤ, i + 1 ∈ Rℤ) and
(i ∈ Rℤ, i + 1 ∈ pℤ) each have exactly one solution. They give two distinct maximal M-runs of length 2 (runs of length 3 would
need p | 2 or R | 2), and every other M-run has length 1. Let i be the start of a length-2 run. Then cmp_i = +,
cmp_{i+1} = 0, cmp_{i−1} = −[i − 2 ∈ M] ∈ {0, −}, so the pattern at i is (0, +, 0) or (−, +, 0). Any i with one of these two
patterns has cmp_i = +, so i ∈ M and i − 1 ∉ M, and cmp_{i+1} = 0, so i + 1 ∈ M: i starts a length-2 run. So the two
patterns together occur exactly twice, which leaves counts {2} or {1, 1}. ∎
Check: `check_wfc-C.py fam`, 245 pairs (3 ≤ p < 30, p < R < 60, pR odd), 0 failures. The language "a token fold
with some window-1 pattern occurring exactly once, or exactly twice with an odd number of tokens" is a single linear-CFG
fold with finite control (mirror token comparison as in Lemma DF / B's G_R, plus the last two signs and two saturating
counters), closed under rotation. So **O1\* with pR odd has a CF sandwich**; for pR even see D's Prop E (o1star-even-D.md), which covers every parity with WFC(1,1).

**A's U2 (o1star-A.md §5, Prop. U2 audited)** [computational]. Token level (tokens a^g b, g the gaps of A ∪ B), WFC(1,2)
certifies every instance tested: 720 of 720 (p ≠ q ∈ {5,7,11,13}, N = 3…7, every admissible r) and 107 of 107 random
larger instances (p, q up to 41/43, N ≤ 11). The certificate always uses patterns with count 1 (for example p = 11,
q = 13, N = 5, r = 3: axis 0, counts {1,1,1,1,1,1,9,9}). Window 0 (plain mismatch counts) certifies none of the 720,
consistent with Prop. U2. Heuristic reason: the A/B interleaving is a two-lattice (Beatty-type) pattern, and the few
places where the interleaving order breaks are CRT-unique. No written proof yet. Script: scratch, reproduced by
`check_wfc-C.py u2`.

General lesson: families built from finitely many lattices with identical marks have CRT-unique local
configurations (adjacent marks from two lattices). An axis next to a symmetry axis turns each of them into a window
pattern with count 1 or 2. A witness must avoid rare local configurations on every axis. This leads to random
content, i.e. to H (§5).

## 5. The family H and Theorem V

**Family H_block(m, L, D).** Take x ∈ {0,1}^m random of the form A p 01 s B p 10 s C (p, s contexts of length ≥ K),
x′ = A p 10 s B p 01 s C, v = x x′ (2m runs), word ∏ a^{L + D v_i} b. Then v ≠ its half-shift (so w is not a square), and
all cyclic counts of factors of length ≤ K ≤ L are even (each count is a sum over the blocks of v, and x′ has the
same K-local block statistics as x). The word is primitive whenever v is (checked for every sample).

**Theorem V [proof sketch, awaiting a full write-up].** Fix K, W, R and a finite set of sound moves, each of one of
the forms: (i) a subset of CE_strict(K); (ii) NonPow_p ∩ (regular); (iii) regular; (iv) finite; (v) WFC(W,R) at
letter or run level. Then some word of H_block is in none of them.
*Sketch.* (i) all ≤ K-counts are even and n is even. (ii)–(iv) as in Theorem U: with L ≥ DFA size and D a multiple
of every loop length, pumping D into chosen runs turns v into v ∨ σ^{q/3}v ∨ σ^{2q/3}v (a cube, generically not a
square) or v ∨ σ^{q/2}v (a square, generically not a p-th power for odd p). The near-square structure is not needed
here, only "generic". (v) For random x, every axis and every window pattern either does not occur or occurs at
least c·q/3^{2W+1} times, outside O(W) exceptional positions near the two fixed points and the two swap sites.
Chernoff bounds plus a union bound over q axes and 3^{2W+1} patterns give this for q ≥ C_W·(R + log q). So no
count ≤ R remains. The missing piece of a full proof is this concentration statement with explicit constants. The
near-square correlations (positions i and i + m see almost the same comparisons) only pair counts up; they do not
create small ones.
Evidence: run level, W = 1, R = 6: 2m = 100…800 all covered (small counts still present), 2m = 1600, 2400: 6/6 escape.
Letter level, 2m = 1600 (n = 11,200 and 11,272): no certificate; minimum nonzero pattern count over all axes 284 (W=1),
36 (W=2), 34 (W=3).

H against the other batteries (word hword0: n = 11,200, 1600 runs): B's BATTERY members D, GB, RD, RGB, E1, UF4, CA,
CRrun, ODD, LV2, CRM, VCP all return False. CR timed out after 120 s, but it needs some letter axis with at most 7
mismatched chords, and the minimum over all letter axes is 946 (C program, window 0). So CR is False as well. A's derived
folds are bounded folds, and they fail for the same reason.

**What H needs from a CFG [assessment].** On H the cheap prime-2 certificate is the antipodal fold (NonSq = T_a T_b).
The odd primes are refuted only by the global statement "the gcd of the local counts is 2", i.e. by an exact count
equation Σ α_f c_f = 2 whose partial sums are unbounded. A fold plus an unbounded counter is the natural certificate,
and it uses two stacks. Reflections give nothing (random content), and local unique factors do not exist (all short
counts are even). **Open lemma for A: is there a CFL L with H_block ⊆ L ⊆ Q?** "No" proves Q is not CF. Like every
sandwich question, it is out of reach of iteration lemmas (Ogden ceiling).

**Why H has two swap sites, and what a no-sandwich proof must do [assessment].** With one swap site
(w = x x', x and x' differing only near one site) the short counts are not balanced, so CE usually certifies the word.
Also, a single Ogden pump with u at the site in x and v at the matching site in x' (i = 0) would produce a square,
which is the shape of argument a non-CF proof needs. With two sites, one pump pair can repair at most one site. Every
pumped word x₁uⁱx₂·x₁′vⁱx₂′ keeps the second antipodal mismatch, or its halves fall out of alignment because the length
changed, and random content then has no period. A no-sandwich proof for H needs a *two-pump* forcing statement: in every
grammar for L ⊇ H, some word has two independent pumpable pairs (u₁, v₁), (u₂, v₂) that sit at corresponding positions of
the two halves at both swap sites and can be deleted together. Ogden, Bader–Moura and the interchange lemmas give no
such correspondence (it is the copy-language matching problem twice), so this is the exact missing tool.

## 6. Limitations

C₀'s CF realisation (§2) is a proof sketch, and the CE_strict count move is the one-counter version. The coverage
tables say nothing about large n; §5 says C₀ fails there. Theorem V is a sketch. F_dbl/F_id coverage at window 1 is
proved only via the cluster argument (sketch) plus checks for j ≤ 20 (and ≤ 35 for the fixed count vectors).
