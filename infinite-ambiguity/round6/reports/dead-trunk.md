# Dead trunks: a parse-independent form of complete-turn insertion

**Date** 24 Dec 2026. **Status** [written proof, unaudited] for §§1–4 and §6. [computational] for §5. [assessment] and [conjecture] are marked in §§7–8. This does not resolve the problem.

**Purpose.** [Context-zero](context-zero.md) shows that every fixed long schedule has a forbidden labeling. A parse, however, chooses its schedule after seeing the word. This report moves the complete-turn obstruction from schedules onto variables. The resulting constraint holds for **every** parse at once, so the parse's choice can no longer dodge it. The price is that the constraint is now a property of the fixed languages L(A) along a chain of nested windows. §7 explains why that alone still gives no contradiction, and §8 isolates the lemma that remains.

Notation. G is a trimmed CNF grammar with L(G) ⊆ Q. Let w be primitive with |w| = n. Write w^∞[a,b) for the word of length b−a read from the bi-infinite periodic word with phase 0 at position 0. A word α of length N = Kn is **clean outside** [i,j) if α[t] = w[t mod n] for all t ∉ [i,j). A parse node X = (A,i,j) means a node labelled A whose yield is α[i,j).

## 1. Clean splice

**Lemma 1.** Let α ∈ L(G) be clean outside [i,j), and let X = (A,i,j) be a node of some parse of α. Suppose A ⇒* w^∞[i, i+ℓ) with ℓ ≥ 1, ℓ ≡ j−i (mod n) and Kn − (j−i) + ℓ ≥ 2n. Then L(G) contains the proper power w^M with M = (Kn − (j−i) + ℓ)/n ≥ 2. This is impossible.

*Proof.* Replace the subtree at X by a derivation of the clean segment. The prefix is α[0,i) = w^∞[0,i). Since j ≡ i+ℓ (mod n), the suffix α[j,N) = w^∞[j,N) equals w^∞[i+ℓ, i+ℓ+N−j). The result is w^∞[0, N−(j−i)+ℓ), and N ≡ 0 gives w^M. ∎

Complete-turn insertion is the special case ℓ = (j−i) + kn with the segment produced by pumping A through a turn loop. Context-zero §2 manufactures such loops from the no-zero hypothesis. Lemma 1 only asks for **some** clean derivation from A at the right phases, by any route.

## 2. Dead trunk

Call the key (A, i mod n, j mod n) **dead for w above length λ** if A derives no clean segment w^∞[i, i+ℓ) with ℓ ≡ j−i (mod n) and ℓ ≥ max(1, λ). This depends only on L(A), w and the two phases. It does not depend on a parse.

**Theorem 2 (dead trunk).** Let α ∈ L(G) have length Kn and be clean outside a set Δ of positions (Δ arbitrary, e.g. one flipped letter). In **every** parse of α, every node X = (A,i,j) whose span contains Δ has a key that is dead above j−i−(K−2)n. If j−i ≤ (K−2)n, the key is dead above 1, i.e. A derives no clean segment of its phase class at all.

*Proof.* X is clean outside [i,j). Apply Lemma 1. ∎

So the whole chain of ancestors of a defect, the **trunk**, runs through keys that are dead. Deadness is fixed by G and w before any parse is chosen. Off-trunk nodes whose spans miss Δ are clean and therefore live, since each derives its own clean yield. A parse of a defect word must route its trunk through the fixed dead set D_w(G) ⊆ V × Z_n × Z_n while all its sibling subtrees stay in the live set.

For a doubled word c u c' u (K = 2, Δ = {h}) the theorem says that every ancestor of the flipped site derives no clean segment of its class of length at least its own span. In particular it cannot derive its own unflipped yield.

**Corollary 3 (forced long dead window).** Let Δ = {f} with f in the middle, so min(f, N−f) ≥ N/2 − 1. Every parse has a trunk node whose key is dead above 1 and whose window has length at least min(f, N−f) − 2n + 1 and at most (K−2)n. Such a window extends from f to within 2n of one end of α.

*Proof.* The root has span N > (K−2)n. Let W_top be the lowest trunk node of span > (K−2)n. Its outside has fewer than 2n letters on each side. Its trunk child W₁ has span ≤ (K−2)n and is W_top with a prefix or a suffix removed. Since W₁ ∋ f, it contains [i_top, f] or [f, j_top). Apply Theorem 2. ∎

## 3. Interface form

**Corollary 4 (disjoint clean phase sets).** Let X = (A,i,j) be a trunk node of span ≤ (K−2)n with rule A → B C. Suppose the trunk continues into B on [i,m) and C covers [m,j) cleanly. Define Φ→_B(i) as the set of phases p ∈ Z_n such that B derives a clean segment starting at phase i and ending at phase p. Define Φ←_C(j) as the set of phases p such that C derives a clean segment starting at phase p and ending at phase j. Then Φ→_B(i) ∩ Φ←_C(j) = ∅, while m mod n ∈ Φ←_C(j).

*Proof.* A common p would give A ⇒ BC ⇒* a clean segment of A's phase class, contradicting Theorem 2. C derives its own clean yield. ∎

The mirror statement holds when the trunk continues into C. Thus every trunk rule application separates the phase sets of its two children. These sets are finite data attached to (variable, phase, w). This is the "finite variable interface" asked for in the handover.

## 4. What changed in the quantifiers

Context-zero needs one labeling that defeats every schedule a parse might choose. Here nothing is chosen against a schedule. Theorem 2 holds for all parses simultaneously, and the adversary's remaining freedom is

* which nested chain of windows around Δ forms the trunk, and
* which variable sits on each window.

That gives at most |V| · O(N²) choices per trunk node instead of exponentially many ordered trees. A union bound over these choices would finish the problem if, for each fixed variable and window, a dead window were unlikely on a suitable random family of defect words. §7 shows that this per-window probability is **not** small, so the union bound fails as stated.

## 5. Checks

`python3 scripts/check_dead_trunk.py` (standard library, about 8 s) reports:

| Check | Result |
|---|---|
| Lemma 1 splice identity, 20,000 random (w, K, window, arbitrary interior, ℓ) cases | 0 violations |
| Theorem 2 on the CNF grammar G_E for {#b − #a = 1} ⊆ Q, all w with #b − #a = 1 and n ≤ 7, K = 3, every b flipped to a: 528 defect words, 37,993 trunk nodes over all parses | 179,922 CYK clean-segment tests, 0 derivable |
| Corollary 3 on the same parses, every trunk edge crossing span (K−2)n | 107,786 of 107,786 satisfy the length bound |
| Split versus unsplit relations for G_E, left contexts of length 2+2 | 2 of 16 split products strictly smaller than the unsplit relation; 2 setwise products of length-2 colours lie outside the length-4 colour |

The last line confirms §6 on an actual grammar inside Q. G_E is easy, because its variables are offset counters, so these checks exercise the code paths and the statements rather than a hard instance.

## 6. The Ramsey step does not transfer to unsplit relations

A natural attempt at adaptivity replaces the split product by the unsplit relation R(x,y) = {(A,B) : A ⇒* xBy}, which already contains every internal schedule. Colour an interval by the set of R-values of all labelings of its total lengths. Context-zero §3 needs the colour of [i,k) to equal the setwise product of the colours of [i,j) and [j,k). For unsplit values only R(x₁,y₁)R(x₂,y₂) ⊆ R(x₁x₂, y₂y₁) holds, so a product of two values is generally not itself a value. The monochromatic triple then gives no subsemigroup, and the minimal-ideal argument has nothing to act on. Down-closing restores products but puts ∅ in every colour. Up-closing fails the inclusion. §5 exhibits both failures on G_E. Any adaptive version must therefore use something other than the colour semigroup.

## 7. Why dead trunks alone give no contradiction [assessment, with proved examples]

1. **Fixed w.** For one fixed w, the single-flip words ⋃_K w^K with one flip form a regular language. A right-linear grammar whose states record (phase, flip seen) has exactly the dead and live typing of Theorem 2. Any contradiction must therefore couple different base words through the fixed languages L(A). Deadness of (A,p,q) for w is the statement L(A) ∩ {w^∞[p, q+tn)} = ∅.
2. **Boundary windows are cheap.** In Corollary 3 the grammar may take W₁ = [i_top, f+1), ending exactly at the flipped letter. The local language "ends with the flipped letter" is then dead for every w, since all clean segments of that phase class end with the original letter. So a forced long dead window can be certified by a one-letter test. The work moves to the clean sibling C on [f+1, j_top). By Corollary 4 its phase set Φ←_C must avoid every phase at which the dead child derives clean material. With "ends with a" that is every phase whose preceding letter of w is a. Hence C must accept the clean suffix after a b-phase of w and reject the clean suffixes after a-phases. That is a statement about the letter one period before the start of C's yield, which is a copy-type test of unknown period. This is the [product](products.md) situation, which is already known to need more than factor recognizers.
3. **Counting separators.** A variable can be a count test mod M. For w with a-count coprime to M and n ≢ 0 (mod M) such a test separates the flipped window from all clean segments with probability about 1/M per window. With N windows available, some window succeeds. Taking n divisible by all small moduli removes this, which is exactly the divisible near-square setting of [cycle window](cycle-window.md). Its two alternatives, near-tight inequalities and large prime-power congruences, reappear as the two ways a fixed semilinear Parikh image can separate a point at distance one from a lattice line of slope a(w)/n.

So Theorem 2 links the terminal route to the gap route. The parse-dependent witnesses there become properties of fixed variable languages here. The quantitative input that is still missing is the same in both routes.

## 8. Exact next lemma [conjecture]

**Interface lemma.** There are a distribution on primitive w (for example n divisible by R! with random letters subject to coprime counts), K and f = N/2 with the following property. For each rule A → BC of G and each pair of cut positions (i,m), the probability that

* B ⇒* α_f[i,m) with f ∈ [i,m), m − i ≤ (K−2)n, and
* Φ→_B(i) ∩ Φ←_C(j) = ∅ for some j with C ⇒* w^∞[m,j)

is o(1/(|G|·N²)).

By Theorem 2, Corollary 4 and a union bound over trunk edges, this lemma implies that some single-flip word is missing from L(G). Hence it implies that Q is not context-free. That target is stronger than non-context-freeness. §7.2 shows that the lemma cannot hold for windows ending at the flip unless C's phase set is forced to be large. A proof must therefore show that a clean variable cannot separate phases by the letter one period back, uniformly over random w. That is where the copying obstruction lives.

**Failed assumptions recorded.** (a) The unsplit colour semigroup is not closed (§6). (b) Per-window union bounds fail against modular tests unless n is divisible (§7.3). (c) Forced long dead windows can be certified locally at the window boundary (§7.2).
