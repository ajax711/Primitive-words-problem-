# Wave 13 (agent A3): the positive side of C's family H

Date: 2026-12-28, 17:34–17:47 UTC. Status: Prop. CE3, Lemma FD, Lemma T [written proof]; §2, §4 [computational];
§5 [assessment]. **No result**: I found no CFL L with H ⊆ L ⊆ Q. The one certificate that covers every sampled H word
is a fold plus one unbounded counter. Its natural realisation needs two counters, and Lemma T proves that the
prototype of that combination is not CF. The negative side of H is C's (two-pump forcing); this report does not touch it.
Script: `round8/scripts/check_H-positive_A.py` (numpy).

## 1. H, made precise (C's definition, wfc-C.md §5)

Parameters m, K, L, D ≥ 1. Choose x ∈ {0,1}^m of the form A p 01 s B p 10 s C (|p| = |s| = K), set
x′ = A p 10 s B p 01 s C and v = x x′ ∈ {0,1}^{2m}. The word is h(v) = ∏_{i ∈ ℤ_{2m}} a^{L + D v_i} b (all rotations).
v is not its own half-shift, so h(v) is not a square. Every K-window statistic of x′ equals that of x, so every cyclic
count of a token factor of length ≤ K is even. H_rand: x uniformly random apart from the two sites. The script uses
K = 6 and random site positions in the two halves of x.

## 2. Theorem V checked: H does not die the way O1* did [computational]

Token level, window 1, all 2m axes, 8 random words per size (`cover 100,400,800,1600,3200 11 8`):

| 2m | 200 | 800 | 1600 | 3200 | 6400 |
|---|---|---|---|---|---|
| some axis has a window pattern of count exactly 1 (WFC(1,1)) | 8/8 | 5/8 | **0/8** | **0/8** | **0/8** |
| FD1 (§4): some axis has two window patterns whose counts differ by exactly 1 | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 |

On the 2m = 1600, 3200, 6400 samples the smallest nonzero pattern count over all axes was 1, 9, 46 in one run each
(it grows). This agrees with C. There is no CRT-unique configuration to exploit.

## 3. The coordinator's certificate "NonSq and Σ λ_f c_f = ±2" fails on H, whether or not it is CF

**Prop. CE3.** Fix K. Let all runs of h(v) be ≥ K (L ≥ K), and let 3 | m, 3 | L, 3 | D. Then every cyclic count of a
letter factor of length ≤ K is ≡ 0 (mod 3). So no relation Σ λ_f c_f = ±1 or ±2 holds, for any integer λ.
*Proof.* With runs ≥ K, the factors of length ≤ K are a^s (1 ≤ s ≤ K), b, and a^s b a^t with s + t + 1 ≤ K. Their cyclic
counts are Σ_i (r_i − s + 1) = Σ r_i − 2m(s − 1), then 2m, then 2m. Here Σ r_i = 2mL + D·#₁(v) = 2mL + 2D·#₁(x). All of
these are ≡ 0 (mod 3). ∎

So on the sub-family 3 | m, L, D the count-equation half of the certificate never fires, at any K and with any
coefficients. Token-level counts (factors such as "short run, then long run") cannot help: counting them needs each
run compared with both of its neighbours, and with L, D unbounded and ≡ 0 mod every loop length this is not
finite-state. (Token-level CE(±2) with |f|, |g| ≤ 3 and coefficients ≤ 3 would fire on about half the samples, 4–6 of 8
at each size, but it is not a CF move.) The suggested two-in-one grammar would therefore not cover H even if it exists.
One structural point that does hold: the non-square witness w = A σ M τ D with σ ≠ τ needs only the **one** length
equation |A| + |D| = |M|. So NonSq ∩ (one count equation) is exactly two linear equations over a 5-segment structure.
I did not settle whether that language is CF. It is moot for H by Prop. CE3.

## 4. What does cover H: a fold with one unbounded count relation

**Lemma FD (Lemma W, difference form).** For an axis t of ℤ_q let c_P(t) be the count of the window pattern P (as in
Lemma W). If v has exponent k ≥ 2, then k | c_P(t) − c_Q(t) for all P, Q, t. So if c_P(t) − c_Q(t) = ±1 for some t, P, Q,
then v (and h(v)) is primitive.
*Proof.* Lemma W gives k | c_P(t) and k | c_Q(t). ∎

FD1 = words with such (t, P, Q) at window 1. It is sound, and the script found 0 firings on 300 random periodic vectors
(`sound 300`). It covered every sampled H word (table in §2). On a single word, about half of all axes have such a pair
(622/800, 1905/3200, 3179/6400). Heuristically, each axis gives Θ(m) for c_P − c_Q with spread √m, so P(= ±1) is about
1/√m, and there are 2m axes and finitely many (P, Q). So FD1 should contain all but a vanishing fraction of H_rand, and
probably all of it for large m.

### 4b. FD1 is almost all of Q [computational]

On **all** primitive binary words (letter level, window 1; Lyndon enumeration, tmp script), FD1 misses only 6–10 words
per length for lengths 9–18. For example, at length 18 it misses 10 of 14,532. The misses are low-complexity:
a^k b^j with j ≤ 3, a^3 b^k, and (ab)^k with one or two local defects. All of these are certified by trivial CF
moves (a bounded number of b's, or bounded folds). On the 4-block token slice 0^{n1}1^{n2}0^{n3}1^{n4} (n_i ≤ 9), FD1
misses 20 of 6,480 primitive vectors, all with entries ≤ 4. So FD1 behaves like Q itself and not like a narrow
certificate. Two consequences. (1) Whether FD1 is CF is close to the original question, so it is unlikely to be
settled cheaply in either direction. (2) A slice argument like Lemma T's cannot work on FD1: on structured slices
FD1 ∩ slice ≈ Q ∩ slice, which is CF there. Any proof that FD1 is not CF has to use slices with random-like content,
i.e. the same difficulty as for Q.

**Its CF realisation needs two counters.** The fold pairs token i with token t − i outside-in along one spine. That uses
the stack, or the linear-grammar nesting, and also the nested comparison of the two runs inside each chord.
c_P − c_Q is a sum over the chord sequence with unbounded partial sums. Any matching that pairs a P-chord with a
Q-chord links two different nesting depths, so it crosses every fold arc between them. Lemma T makes this precise
for the prototype.

**Lemma T.** L_T = { x c y : x, y ∈ {a,b}*, |x| = |y|, e(x, y) = d(x, y) } is not context-free. Here e and d are the
numbers of equal and unequal mirror pairs (x_s, y_{|y|+1−s}).
*Proof.* Intersect with a*b*c b*a*. For x = a^i b^j, y = b^{j′} a^{i′} (i + j = i′ + j′) the reversed y is a^{i′} b^{j′}.
If i ≥ i′, then e = i′ + j and d = i − i′. If i < i′, then e = i + j′ and d = i′ − i. So the exponent set (i, j, j′, i′) is
E = {s(2,0,1,1) + t(1,1,2,0)} ∪ {s(1,1,0,2) + t(0,2,1,1)} (s, t ≥ 0) (brute force `LT 40`: 461 members, 0 mismatches).
By the Ginsburg–Spanier theorem, a bounded language is CF iff its exponent set is a finite union of stratified linear sets.
Stratified means every period has at most two nonzero coordinates and no two periods cross. Suppose such a union equals
E. E is infinite, so some linear set c₀ + ⟨P⟩ in it has a period p ≠ 0. All points c₀ + np (n ≥ 0) lie in E. Infinitely
many of them lie in one of the two pieces, and (c₀ + np)/n → p. So p lies in that piece's real cone. Every nonzero vector
s(2,0,1,1) + t(1,1,2,0) has coordinates 1 and 3 positive, coordinate 2 positive iff t > 0 and coordinate 4 positive
iff s > 0: at least three nonzero coordinates. The other piece is the same with coordinates permuted. This contradicts
stratification. CFLs are closed under intersection with regular sets, so L_T is not CF. ∎

The same argument shows the common pattern: a mirror pairing forces the exponents of mirrored blocks to move
together, and a nontrivial count balance then forces at least three coordinates into every period. This is the precise
**two-counter obstruction** for the natural constructions:
(i) fold + count relation (FD1);
(ii) B's fold + residue counter (grouping-B.md §5);
(iii) NonSq + count equation (if one tried to synchronise the count with the two length matchings).
Lemma T does not show that FD1 itself is not CF, because FD1 has an existential axis and is closed under rotation. Nor
does it show that H has no sandwich, because other certificate types might exist.

## 5. Assessment and next lemma

Certificates that are sound and CF so far: bounded fold-window counts (WFC), count equations, NonPow_q ∩ R, grouping,
PPC, and bounded folds. All of them miss H at large m (Theorem V, Prop. CE3, Theorem U-type pumping). The certificate
that does cover H (FD1) has the shape that Lemma T rules out in its prototype. So H is the strongest witness candidate.
The positive side would need a certificate class that is neither a bounded-count fold nor a count equation, and I have
no candidate.

**Open lemma (positive side, sharpened).** Is FD1, or any CF subset of Q containing H, context-free? A proof that FD1
is not CF would extend Lemma T. It would have to handle all axes at once (the cyclic closure) on a bounded slice where
the axis is forced. That is the next concrete step on the positive side. It would kill the natural construction, but it
would not settle H.
