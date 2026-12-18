# Fixing the center separates the two product questions

**[written proof]** For all sufficiently long even primitive words, the [arbitrary product cover](products.md) works with the middle of X at **any prescribed antipodal mismatch**. Here the middle is at zero-based index ⌊|X|/2⌋. The proof in §3 allows either such letter as the origin. To be precise about the simultaneous assertion, the failure bound applies to each displayed linear word with a mismatch at position zero, of which there are at most 2ⁿ per length. Each choice of origin is among those linear words. The same colors work for every choice. There is no need to change the exceptional-length convention.

In contrast, let (Lᵢ,Mᵢ) be any finite family with Lᵢ Mᵢ ⊆ Q. Suppose **only** that for each Lᵢ its membership on a^u b a^v is a semilinear predicate of (u,v). This includes all context-free Lᵢ by taking the inverse morphism on distinct left and right copies of a, restricting to the bounded pattern and applying Parikh's theorem [published]. Then infinitely many even primitive words have an antipodal mismatch at which **no** balanced cut works. No assumption whatsoever on Mᵢ is needed.

Indeed, membership of each of
```
a^t b a^t,       a^t b a^{t−1}
```
in each Lᵢ is ultimately periodic in t by Presburger closure and unary semilinearity. Choose a common positive period D and a common threshold. For any sufficiently large even p use
```
w = b a^{p+D−1} b a^{p−1} b a^{p+D−1},       n = 3p+2D.
```
A power exponent must divide three, and unequal circular gaps rule out a cube. The first b has an a opposite it. If a rotation XY has X centered at this first b and n/3 < |X| ≤ 2n/3, then X has one of the two indicated forms. In fact t=⌊|X|/2⌋ ≤ p+2D/3 < p+D, so no other b enters X. Also t−D tends uniformly to infinity. Replace t by t−D within X. This preserves membership in whichever Lᵢ was used. With exactly the same Y, the two enlarged gaps both shrink to ordinary spacing p. We obtain a rotation of (b a^{p−1})³ in Lᵢ Mᵢ, a contradiction.

The argument also rules out covering one prescribed center up to any fixed additive error. Add the finitely many offsets to the one-variable tests before taking D, and take D more than three times the error so the adjacent b's remain outside X. If the role of the two factors can be swapped, assume both sides semilinear on this pattern and include the swapped products, which remain primitive by rotation.

## Why the periodic color cannot be a finite list of CF answers

**[written proof]** The phase coloring J in products.md cannot even be obtained by a Boolean function of finitely many CF membership tests on its input block. Suppose it could. On the primitive blocks a^i b a^{N−i}, 0 ≤ i ≤ N, all tests are semilinear in the two exponents as above. Write them as Boolean combinations of linear inequalities and congruences by Presburger elimination [published]. Fix a positive D divisible by all moduli. Replacing i by i+D on this diagonal preserves every congruence. Each inequality has constant truth value or a single threshold in i for fixed N. Thus only O(1) indices can have changed color, counting also wraparound, since D and the predicates are fixed.

The two infinite periodic sequences obtained from (a^N b) by shifting one copy by D positions are distinct for N>D and have least period N+1. Their successive phase blocks traverse exactly these diagonals in cyclic order with relative shift D. The coloring would have to disagree at least (N+1)/2 times in one period. This contradicts the constant bound. This proof applies even if the tests need realize J only on primitive blocks.

**[assessment]** Neither restriction is forced by the grammar-to-products theorem. Its balanced node may put the cut center far from a designated mismatch. The displayed words themselves are handled by a CF slice (three markers). Thus a negative answer to the unrestricted product question still needs a mechanism that treats all possible centers.
