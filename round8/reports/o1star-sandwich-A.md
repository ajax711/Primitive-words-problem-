# Wave 12 (agent A3): O1* has a context-free sandwich (axis p − 2, one window pattern of count exactly 1)

Date: 2026-12-28, 17:26–17:33 UTC. Status: Theorem S [written proof + computational check, awaiting audit].
**No result** for the conjecture: this answers the O1* sandwich question **positively**, so O1* is a barrier and not a
non-CF witness. It extends C's Prop. O1*-W (`wfc-C.md` §4b, which needs pR odd and uses counts {2} or {1,1}) to all
(p, R), with one fixed pattern of count exactly 1, and gives the grammar explicitly. D found the same conclusion
concurrently (`o1star-even-D.md`, Prop. E: axis 2i₁, pattern (0, 0, s); audited by me in `audit-o1star-even-D.md`);
the two proofs are independent and use different axes.
Script: `round8/scripts/check_o1star_sandwich_A.py` (stdlib; uses `cfg.py`).

## 1. Setting

O1*(p, R, α, β): the cyclic word ∏_{i ∈ ℤ_n} a b^{x_i}, n = pR, gcd(p, R) = 1, 2 ≤ p < R, x_i = β on M = pℤ ∪ Rℤ and
x_i = α elsewhere, α ≠ β ≥ 1, and all rotations. (Which value sits on M does not matter below; the roles of p and R
are symmetric, so p < R is no restriction.) For an axis t ∈ ℤ_n put cmp_i = sign(x_i − x_{t−i}) and, for
P ∈ {−1,0,1}³, c_t(P) = #{i ∈ ℤ_n : (cmp_{i−1}, cmp_i, cmp_{i+1}) = P}.

## 2. Prop. S (the unique pattern)

**Prop. S.** Let 3 ≤ p < R, gcd(p, R) = 1, s = sign(β − α), t = p − 2. Then c_t((−s, s, 0)) = 1. The unique position is
the i with i ≡ 0 (mod p), i ≡ p − 1 (mod R) if p ≥ 4, and the i with i ≡ 0 (mod R), i ≡ −1 (mod p) if p = 3.
For p = 2 (R ≥ 3 odd) the same holds with t = 1; the position is i ≡ 0 (mod 2), i ≡ −1 (mod R).

*Proof.* cmp_i = s·([i ∈ M] − [t − i ∈ M]) = s·f(i) with f(i) = [i ∈ M] − [i − t ∈ M], because M = −M.
So we count the i with f(i − 1) = −1, f(i) = 1, f(i + 1) = 0, i.e.
(a) i ∈ M, (b) i − t ∉ M, (c) i − 1 ∉ M, (d) i − 1 − t ∈ M, (e) [i + 1 ∈ M] = [i + 1 − t ∈ M].
Let p ≥ 3, t = p − 2. By (a), (d), i and i − (p − 1) both lie in M. Both in pℤ would need p | p − 1; both in Rℤ would need
R | p − 1, impossible as 1 ≤ p − 1 < R. So (A) i ∈ pℤ, i ≡ p − 1 (mod R), or (B) i ∈ Rℤ, i ≡ −1 (mod p). Each system has
exactly one solution in ℤ_n (CRT); the two are distinct (residues 0 and −1 mod p). We use only that R ∤ m for
1 ≤ m ≤ p (as R > p) and that p ∤ 1, 2.
(A): (c) i − 1 ≡ −1 (mod p) ∉ pℤ, and i − 1 ≡ p − 2 (mod R) with 1 ≤ p − 2 < R, so ∉ Rℤ. ✓
(b) i − p + 2 ≡ 2 (mod p) ∉ pℤ; i − p + 2 ≡ 1 (mod R) ∉ Rℤ. ✓
(e) i + 1 ≡ 1 (mod p), ≡ p (mod R): not in M. i − p + 3 ≡ 3 (mod p), ≡ 2 (mod R): in M iff p = 3.
So (A) is a solution iff p ≥ 4.
(B): (c) i − 1 ≡ −2 (mod p), ≡ −1 (mod R): not in M. ✓ (b) i − p + 2 ≡ 1 (mod p), ≡ 2 − p (mod R), and
1 ≤ p − 2 < R: not in M. ✓ (e) i + 1 ≡ 0 (mod p), so i + 1 ∈ M; i − p + 3 ≡ 2 (mod p), ≡ 3 − p (mod R): in M iff
R | p − 3 iff p = 3. So (B) is a solution iff p = 3.
Hence exactly one solution for every p ≥ 3.
p = 2, t = 1: (a), (d) say i, i − 2 ∈ M; (c) i − 1 ∉ M; (e) [i + 1 ∈ M] = [i ∈ M] = 1. Two consecutive elements i, i + 1 of
M are one even and one odd, the odd one in Rℤ. If i is odd, i − 1 is even, contradicting (c). So i is even and
i + 1 ∈ Rℤ: one CRT solution; (c) holds (i − 1 odd, ≡ −2 mod R, R ∤ 2), (b) i − 1 ∉ M, (d) i − 2 even ∈ M. ∎

Check (`prop 60 150`): 8,344 instances (3 ≤ p ≤ 60, p < R ≤ 150, random α ≠ β, both orders): the pattern occurs
exactly once, at the predicted position, every time.

## 3. The certificate language and Theorem S

For P ∈ {(−,+,0), (+,−,0)} let
- L_I(P): words ∏_{j=0}^{n−1} a b^{x_j} (n ≥ 1, x_j ≥ 1) with c_{n−1}(P) = 1, where the axis n − 1 pairs token j
  with token n − 1 − j;
- L_II(P): the same words with c_0(P) = 1 (axis 0 pairs token j with token −j);
- L(P) = Cyc(L_I(P) ∪ L_II(P)), the set of all conjugates; L = L((−,+,0)) ∪ L((+,−,0)).

**Theorem S.** L is context-free, L ⊆ Q, and O1* ⊆ L.

*Proof.* (1) **O1* ⊆ L.** Take w ∈ O1*, token sequence x on ℤ_n, axis t from Prop. S. Re-index j = i − σ: the axis
becomes t − 2σ. If n is odd choose σ with t − 2σ ≡ n − 1; if n is even choose σ with t − 2σ ≡ 0 (t even) or ≡ n − 1
(t odd). Counts of window patterns are unchanged by re-indexing, so the rotation of w that starts at the a of token σ
lies in L_I(P) or L_II(P), with P = (−s, s, 0). Hence w ∈ L(P).
(2) **L ⊆ Q (Lemma W, C's wfc-C.md §2).** Q is closed under conjugation, so let u ∈ L_I(P) ∪ L_II(P) and suppose
u = v^k, k ≥ 2. Every conjugate of u lies in (ab⁺)⁺ up to rotation, so u has n tokens, v has n/k tokens, and the token
sequence satisfies x_{j+d} = x_j with d = n/k. For the axis τ ∈ {n − 1, 0}: cmp_{j+d} = sign(x_{j+d} − x_{τ−j−d}) =
sign(x_j − x_{τ−j}) = cmp_j, so the set of j with window pattern P is invariant under j ↦ j + d, which acts on ℤ_n
with orbits of size k. So k divides c_τ(P) = 1: contradiction.
(3) **L is CF.** Cyc preserves context-freeness (Maslov 1973; Oshiba 1972; Hopcroft–Ullman Ex. 6.4), so it suffices
that L_I(P), L_II(P) are CF. They are linear: a grammar produces token pairs outside-in. In u = a b^{x_0} a b^{x_1} …
a b^{x_{n−1}}, pair j consists of the left token a b^{x_j} and the right token a b^{x_{n−1−j}} (form I) whose a lies on
the inner side; so one step is
  X[q] → a G_s[q′],  G_0 → b G_0 b | b H b,  G_+ → b G_+ b | b K_+ b, K_+ → b K_+ | b H,
  G_− → b G_− b | b K_− b, K_− → K_− b | H b,  H[q′] → X[q′] a,
which generates a b^{x} X[q′] a b^{y} with x, y ≥ 1 and sign(x − y) = s, and q′ = δ(q, s). The state q stores cmp_0,
the last two signs, the number of pairs done (capped at 2) and the pattern count saturated at 2. Since cmp_{τ−i} =
−cmp_i, the window at τ − i is P*(window at i) with P* = (−P₃, −P₂, −P₁); so c_τ(P) = Σ over left-half positions of
[w = P] + [w = P*] plus Σ over fixed points of [w = P], and every window is local in the pair order: the window at 0
is (−cmp_0, cmp_0, cmp_1) in form I and (−cmp_1, 0, cmp_1) in form II (fixed token 0, produced by S → a b⁺ X_II);
at the centre the window uses cmp_{h} = −cmp_{h−1} (n even, form I), or the fixed middle token a b⁺ with cmp = 0.
Termination X[q] → ε or X[q] → a b⁺ is allowed iff the final count is 1. All of this is finite-state, so
L_I(P), L_II(P) are linear CFLs. The script builds this grammar (802 nonterminals) and compares it with the definition. ∎

Checks (`cfg 16`): Earley on the explicit grammar equals the definition on all 1,596 words of (ab⁺)⁺ of length ≤ 16,
for both P (561 accepted each, 0 mismatches, 0 non-primitive accepted); canonical rotations of 15 small O1* words
(p, R ∈ {(3,4),(3,5),(4,5),(3,7),(5,6)}, three (α, β) each) are accepted.

## 4. Consequences and limitations

- The O1* sandwich question is answered **yes**. O1* is not an obstruction, for any parity of pR.
- Why Theorem U* missed it: U* bounds the *total* number of mismatched chords; here axis p − 2 has about 2(p + R)
  mismatched chords, but one *window pattern* is CRT-unique. The rare configuration is the pair (i, i − p + 1) of marks
  from different lattices at distance p − 1, seen through an axis whose shift is p − 2 ≡ −2 (mod p).
- General lesson (agrees with C's §4b): any family built from finitely many lattices has CRT-unique configurations
  (pairs of marks from two lattices at a prescribed offset), and a suitable axis makes one of them a window pattern of
  count 1. A witness must avoid rare window patterns on every axis, i.e. have "random" content (C's family H).
- Not shown: anything about Q. The same method should cover A's offset-lattice family U2 (§5 of o1star-A.md); not
  checked here.

## 5. Next lemma

The surviving candidate witness is C's family H (near-squares with even short counts and random content; wfc-C.md §5):
is there a CFL L with H ⊆ L ⊆ Q? On H every fixed-window fold count is large (Theorem V sketch), so a sandwich would
need a new certificate class; a "no" would prove Q not CF.
