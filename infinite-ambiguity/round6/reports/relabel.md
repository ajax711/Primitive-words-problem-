# The exact cost of relabeling run lengths

[written proof] For a primitive cyclic list x of m nonnegative integers let c(x) be the smallest number of colors in a map on **values** for which the color list is still primitive. The map can depend arbitrarily on the entire input. Write p₁ < … < pᵣ for the distinct prime divisors of m. Then

    max_x c(x) = max { t ≥ 1 : k = binom(t,2) ≤ r and k p₁…pₖ ≤ m }.

The empty product is 1. In particular 30 needs only two colors, 90 needs three, and the maximum is unbounded. The formula concerns a single recoding chosen per word. It allows much more freedom than a finite list of fixed unary predicates.

## Proof

A cyclic list is primitive iff for every prime p dividing m the shift m/p changes it. Indeed any nontrivial subgroup of the cyclic translation group has an element of prime order, generating the same subgroup as one of these shifts.

Take a minimizing recoding with t used colors. In the resulting primitive list every unordered color pair e is essential. Merging this pair creates a period m/p(e), so every unequal neighboring pair in this direction is exactly e, and at least one exists. Distinct pairs require distinct primes. The chosen shifts generate a subgroup H of size the product of those k primes, a direct product of the corresponding cyclic groups.

In one H-coset suppose a step in direction e changes color from u to v. Translating this step by one step in another direction f cannot make the endpoints equal. If they became equal, the identification of the two colors of f would identify u and v, impossible. They must therefore still form e, and neither can change because the only allowed change along f is f itself. Any varying f-line in the coset would likewise propagate its unequal step across every other coordinate. The two varying lines can then be translated to intersect at the starting corner of both unequal steps. The e-step was unchanged on translation by f, contradicting the f-change at its starting point. Thus at most one direction varies in each coset. Each of the k directions needs a coset, giving the bound.

Conversely choose the first k primes and assign a distinct H-coset to each unordered pair of t colors. In that coset use one endpoint at coordinate zero in the corresponding prime direction and the other endpoint elsewhere, constant along all other directions. Color unused cosets constantly. Every selected direction changes somewhere, and any translation preserving the list preserves the unique coset where that direction changes. Thus it belongs to H. Within H its coordinate for every pair must be zero, by the singleton zero pattern. The list is primitive. Identifying either endpoint pair makes its direction invariant everywhere. This proves sharpness for t ≥ 2. For m = 1 use one symbol.

## Application and limit

[written proof] Encode a list by concatenating blocks a^x b. A power repeats the cyclic list of gaps between b's, and conversely a repeated list repeats whole blocks. Hence the lower bound occurs on actual binary primitive words. Even allowing any fixed radius d of local context and any fixed output alphabet of size B fails uniformly. Replace each list entry by a marker value encoding that entry and 2d+1 copies of a fresh padding value. Marker positions force any period to be a whole number of blocks. Every sliding-window output on this expanded list is, up to rotation, a concatenation of equal-length words determined separately by each original entry (center a block around each marker, assigning the remaining constant window to a neighbor). There are at most B^(2d+2) possible words. Choose t larger. Every such output repeats, regardless of how the local rule was selected. A power remains periodic under circular local recoding, so a primitive output would have been sound.

[assessment] This defeats bounded-output local compression even with an oracle choosing the rule. A PDA could compare unbounded gaps directly. No deduction about general CFGs follows. Related prior constructions include OA/weighted_projection_lift.md and OA/recursive_constructive_notes.md in the prompt's notation. They allow different operations, including unbounded numerical projections.

## Finite checks [computational]

Run `python3 scripts/relabel.py` from round6. Restricted growth strings give every equality pattern once. Primitive patterns at lengths 1 through 9 number 1, 1, 4, 13, 51, 197, 876, 4125, 21142. All admit a binary recoding. For lengths 90 and 180180 the script verifies the exact unequal pair for each prime shift on the displayed construction (three and four required colors). The proof above handles arbitrary lengths.
