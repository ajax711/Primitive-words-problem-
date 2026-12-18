# The exact price of avoiding an injective type map

[written proof] This refines [the answer to Round 9](merged-followup.md) for a prescribed number m of pieces. We fix a canonical factorization throughout. In particular this applies separately to the positive-drift and minimum-excursion schemes in r8_tower. A piece alphabet S is infinite. A map is any function on S, possibly with infinite range. The question is how many **noninjective** maps suffice if one can test primitivity of their output by any means. This is the strongest possible test under the independent substitutions of r8_tower, Lemma CS.

Order the distinct prime divisors of m as p₁,…,pᵣ increasingly. Define

    b(m) = max { k in {0,...,r} : k · p₁ ··· pₖ ≤ m }.

The minimum number of maps that together preserve at least one primitive image of **every** primitive m-tuple is exactly b(m)+1. In fact if the maps each identify only one unordered pair, they work precisely when they identify more than b(m) distinct pairs.

## Lower bound, including arbitrary collision sets

Take 1 ≤ k ≤ b(m) noninjective maps. Select an unequal collision pair (aᵢ,bᵢ) for each map independently. Set P = p₁⋯pₖ and h = m/P ≥ k. In the positions i−1+h j for j from 0 to P−1 put aᵢ when j is zero modulo pᵢ, and bᵢ otherwise. Fill any spare residue classes mod h constantly. Translation by m/pᵢ changes row i and no other row. Map i therefore loses that direction. A period of the original tuple preserves the nonempty set changed by that translation, forcing the period to be divisible by h. Within each row the zero residue forces the quotient to be divisible by pᵢ for every i. Only the trivial period remains. Zero maps cannot cover a nonempty family either. This works even if different maps identify exactly the same two pieces.

## Upper bound

Choose b(m)+1 different pairs and make each map merge just its own pair. Suppose a primitive list is lost by all of them. Each lost image has some prime-order symmetry. Before recoding, all unequal steps in that direction are precisely the associated pair, and at least one step is unequal. The directions are distinct. If k of them occur, their shifts generate a product group of size ≥ p₁⋯pₖ. In each coset at most one of the directions can vary. Indeed, a change along one direction propagates unchanged across any other direction because that other pair cannot identify its endpoints, and cannot exchange them. Changes along two directions would then meet at a corner where one change must preserve the starting letter of the other, impossible. Thus at least k cosets are needed. This is the propagation argument of [relabel.md](relabel.md), now applied to individual collisions rather than a complete graph. It gives k ≤ b(m), a contradiction. Repeated copies of an identical single-pair merger have the same effect, giving the last assertion of the theorem.

## Sharp consequences and limits

[written proof] The first possible simultaneous defeat of two arbitrary lossy maps guaranteed by this construction is m = 12. For m = 6 two distinct single-pair maps always suffice. At m = 30 two can be defeated but three suitably chosen maps suffice. At m = 90 three can be defeated. More generally the least m forcing failure for every family of k noninjective maps is k times the product of the first k primes. The extra prime factors of k never invalidate the lower bound. If a family may depend on m, the optimal size is unbounded, even though b(m) is either r or r−1 when m > 1 (the largest prime factor exceeds r−1).

[assessment] The distinction between fixed m and a single finite grammar is essential. The upper bound uses infinite alphabets with nearly injective maps and an unrestricted test of output primitivity. It provides no implementation by a PDA. A regular filter fixing the number of separators can isolate the two-prime case in two-primes.md. The number of canonical walk pieces is a separate parameter and need not be observable by a DFA.
