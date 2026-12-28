# Uniform chord certificates and the two-valued obstruction (Agent B, wave 4)

Date: 2026-12-28 (UTC). Status: Lemma VC, Corollary VC and the soundness of G_CA, G_R [written proof, awaiting
audit]; coverage and census statements [computational]; obstruction statements O1, O2 [assessment] unless marked.
**No result** in the sense of prompt §1: no CFG for Q and no uniform CFG for Q ∩ (ab*)*. This wave is about the
*uniform* side (one grammar for all n), as asked in route B4 of `scout-B-1.md`.

## 0. Why F(n,p) is hard for uniform certificates

Every vector of F(n,p) (`labels-A.md` §3) is **reflection-symmetric**: x_i = x_{−i}, because the four types
(i = 0; i ∈ dℤ∖0; p^a | i, i ∉ dℤ; the rest) are invariant under i ↦ −i. The reflection-dominance certificates
D and RD of `R4/reports/builder.md`, `builder2.md` need an axis along which one half dominates the other; on a
symmetric necklace the symmetric axis gives equality, and the others often have mixed signs.

*Census* (`round8/scripts/check_uniform-Fnp-B.py`, independent re-implementation of D, GB, RD, RGB and the
ceilings G, RG, plus E1 = (|#a − #b| = 1) and UF4 = (some factor of length ≤ 4 occurs exactly once)). Random
primitive words, 300 per class: missed by all of D, GB, RD, RGB, E1, UF4:

| length | 20 | 24 | 28 | 32 | 40 |
|---|---|---|---|---|---|
| symmetric necklaces | 0 | 2 | 7 | 8 | 34 |
| other words | 0 | 0 | 0 | 1 | 5 |

On F(n,p) (values 1..4 at the four types, n ∈ {30, 42, 60, 66, 70, 105, 210}): for p = 2 the 4 order types with
u₁ = u₂ ∉ {u₃, u₄}, u₃ ≠ u₄ escape every certificate for every tested n; for p = 3, 5 types; for p ≥ 5, 28 of 70.

The simplest escaping family is (p = 2, a = 1, n = 2m, m odd)

  Z = { x = α (γβ)^k α (βγ)^k : k ≥ 1, α, β, γ distinct }  (positions 0 and m carry α, even positions β, odd γ).

Every x ∈ Z is primitive (an even period would fix the single α among the even positions; an odd period swaps
parities, but β ≠ γ). With all values ≥ 4 and k ≥ 2: **every** x ∈ Z with α ∉ [min(β,γ), max(β,γ)] escapes D, GB,
RD, RGB, E1, UF4 (560 of 560 tested); with α strictly between β and γ, D or RD always hits. Reason: on the axes
c ≡ 0 (mod 2), c ≠ 0, exactly the chords {0, c} and {m, c − m} are mismatched, with differences α − β and α − γ;
when α is extreme both positive ends (0 and m) are antipodal, so no half-arc contains both (dominance fails), and
the mismatch count 2 is even (bounded counting fails).

## 1. Lemma VC (value classes on an axis) [written proof]

Let x ∈ ℕ^{ℤ_n}, c ∈ ℤ_n, and D_i = x_i − x_{c−i}. A *chord* is a pair {i, c − i} with i ≠ c − i; it is
*mismatched* if D_i ≠ 0, and then exactly one of its ends has D > 0. For v > 0 let V_v = {i : D_i = v}.

**Lemma VC.** If x has period d | n, d < n, then every V_v is a union of cosets of dℤ/nℤ, so k = n/d divides |V_v|.

*Proof.* D_{i+d} = x_{i+d} − x_{c−i−d} = x_i − x_{c−i} = D_i. ∎

**Corollary VC.** Let r be the number of mismatched chords of the axis c (so Σ_{v>0} |V_v| = r).
(a) r = 1 ⇒ x primitive. (b) r prime and two mismatched chords have different |D| ⇒ x primitive.
*Proof.* (a) k | 1. (b) Two non-empty classes V_v, V_{v'}, each of size ≥ k, sizes summing to r and divisible by k;
k | r prime gives k = r, so each class has size ≥ r, impossible with two classes. ∎

(The ceilings G and RG of builder2 are the unbounded form "some class size coprime to n"; they are not CF, see
the registry entries on fixed-cut gcd tests.)

## 2. Two explicit uniform grammars [written proof of soundness; computational coverage]

*Chord order.* The chords of a reflection of ℤ_n are parallel chords of the circle, ordered from one centre to the
other; cutting the circle anywhere gives non-crossing arcs. Excess comparisons between two chords cross every chord
between them, so the grammars only compare **consecutive** chords.

**G_CA** (`round8/scripts/check_adjacent-chords-B.py`, 21 nonterminals, 42 rules) generates, for all n at once,
the gap words whose rotation reads as a nest of chords a b^y … a b^y (optional centre gap, optional far gap) with
exactly two mismatched chords, consecutive, with unequal |excess|. The four placements of the two excesses are
realised without crossing: e.g. for both excesses on the left, the outer left run is b^{y₂} b^{e₂}, the inner left
run b^{e₁} b^{y₁}, and the nonterminal Neq generates b^{e₂} a b^{e₁} with e₁ ≠ e₂ ≥ 1.

**G_R** (`round8/scripts/check_prime-chords-B.py`, 107 nonterminals, 257 rules) does the same with exactly r
mismatched chords, r ∈ {1, 2, 3, 5, 7}, one designated consecutive pair unequal (counter r and a flag in the
nonterminal).

Soundness of both: Corollary VC (r = 2, 3, 5, 7 prime; r = 1). Tests:
- G_CA: all binary words of length ≤ 16: 22,283 accepted, 0 non-primitive; all 45,092 gap words ≤ 16 certified by
  the gap-level predicate have a rotation in L(G_CA); all Z words (k ≤ 3, values ≤ 4) with |α−β| ≠ |α−γ|: 60/60.
- G_R: all binary words ≤ 15: 27,002 accepted, 0 non-primitive; ≤ 12: 3,988 certified words, 0 without a rotation
  in L(G_R); F(n,p) for (n,p) = (30,3), (42,3), (30,2), (42,2): every C_r-certified order type (38, 38, 46, 46) has a
  rotation in L(G_R).
- Predicates: 16,940 non-primitive binary words of length ≤ 26: none accepted by any of the CF certificates above.

**Effect on F(n,p).** Adding C_adj and C_r (r ≤ 7) to the battery: for p = 2 with a = 1 and for p = 3, no order type
of F(n,p) escapes for any tested n (30, 42, 60, 66, 70, 105, 210). Remaining escapes: p = 2 with a = 2 (n = 60:
4 types); p = 5, 7: 18 of 70 types; p = 11: 28 of 70. So F(n,p) **is not a handle** for p ∈ {2, 3} (a = 1) even in
the uniform setting; the residue grows with p.

## 3. The obstructions for value-class certificates

**O1 (two-valued vectors) [assessment; the computations are checks].** Let
H^{α,β}_{p,R} ∈ {α, β}^{ℤ_{pR}}, gcd(p, R) = 1, with x_i = α iff p | i or R | i. This is the type (0,0,0,1) of F(n,p)
when a = 1. It is primitive. On a two-valued vector every mismatched chord has |D| = |α − β|, so Corollary VC (b)
never applies, and every value-class certificate reduces to the size r of the single class. Computed minimum of r
over all axes: p − 1 for (p,R) ∈ {(5,6), (5,7), (5,12), (7,8), (7,9), (11,12), (13,14)}. A certificate must
therefore test an unbounded count r against the divisors of n, which is the fixed-cut gcd test (not CF, builder2).
The *binary* word u(p,R) = 1_{pℤ∪Rℤ} (letters instead of blocks) is certified by C_r (r ≤ 7) for p ≤ 7 and
R < 40, but mostly **not** for p ≥ 11 (28 of the 32 values R < 40 coprime to p escape every certificate of the battery for p = 11, 29 of 32 for p = 13). On its
own gap vector g (for R = p + 1, g = (p, 1, p−1, 2, …, 1)) the best axis has r = p − 1 mismatched chords (even,
unbounded) whose |D| are pairwise distinct for R = p + 1 (classes of size 1; computed for p = 5, 7, 11, 13, 17).
Lemma VC proves primitivity, but certifying a class of size 1 is O2 below. So the binary family
U = {u(p, p+1) : p prime} is a clean letter-level obstruction for the value-class mechanism. This is not a proof
that no uniform CFG covers H or U; it shows that the value-class mechanism cannot.

**O2 (one excess used twice).** For F(42,7) and F(66,11) types such as (0,1,0,2) the best axis has r = 6 mismatched
chords with classes of sizes (1, 5): primitivity follows from Lemma VC, but showing that one value occurs exactly
once needs comparing one excess with five others (or a chain of four equalities). Each comparison uses the excess
once; two comparisons of the same unbounded quantity are not available in a CFG.

## 4. Where this leaves the uniform route

Lemma VC underlies the counting certificates of the project (GB/RGB: r bounded with a gcd condition; the ceilings
G/RG: some class size coprime to n); C_adj and C_r are new. Dominance (D/RD) has its own proof and is not a case of
Lemma VC. The CF fragment
is exactly: bounded number of mismatched chords, each excess used in at most one comparison, comparisons only
between consecutive chords. O1 and O2 are the precise families outside that fragment. Neither is shown to be
outside every CFG.
