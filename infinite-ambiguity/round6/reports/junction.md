# The two junctions of a pumped family

**[written proof]** Conjecture J of [r9_ufk §3.2](r9_ufk.md) holds in the asymptotic sense, for every integer window length k(n) tending to infinity with k(n) = o(n). In fact every fixed pumped family of unbounded length has an eventual dichotomy. Either it has a cyclic factor of **fixed length** occurring once for every sufficiently large index, or it eventually has no unique cyclic k(n)-factor. In the latter case the words are eventually powers or have the doubled-defect form below.

Write the words up to rotation as

    Z_i = V^i A X^i B,     |V| + |X| > 0.

Here A is the middle connector and B concatenates the final and initial contexts in this order. A cyclic factor is counted by starting positions, not by distinct strings. If Z_i is primitive for infinitely many i and lacks a unique k(n)-factor for infinitely many i (the index sets need not coincide), then for every sufficiently large i it is a rotation of

    ρ^{a_i} C ρ^{c_i} C

with ρ primitive, C fixed, and a_i,c_i distinct positive integers affine in i with positive integer slopes.

## Proof

First take both V and X nonempty. Put d = lcm(|V|,|X|). On the circle mark each position j whose letter differs from that at j+d. Deep inside either repeated block there is no mark. More precisely all marks lie in the two intervals from d letters before each connector through the last letter of that connector. For all sufficiently large i these intervals are disjoint, with distances growing linearly in i. The contents, marks and any fixed-size surrounding windows there are independent of i in coordinates relative to the connector. The repeated blocks end and start in fixed phases.

If there are no marks, translation by d is a nonidentity symmetry for large i, hence the words are powers and have no unique windows. Otherwise center a window of radius R on the **first** mark of a nonempty interval, ordering that interval from its left end. Choose R larger than twice the larger interval length plus 2d. The window determines the mark status at every offset within the larger interval length of the center by direct comparison. Any second occurrence must center on a mark and must center on the first mark of its interval, since any earlier mark there would be visible at a negative offset absent from the source. It therefore centers at the other interval's first mark. In particular with one nonempty interval we already have a fixed unique window.

With both intervals nonempty compare windows centered on their first marks. If they differ at any fixed radius, increase it to at least R. These stable windows now give a fixed unique factor for all large i. Any enlargement of a unique factor remains unique, proving the first alternative. Otherwise the two bi-infinite limiting strings about the centers coincide at **all** integer offsets. They have periodic tails and a nonempty finite set of marks.

The left tail at the first junction repeats V and the right repeats X. At the second junction these roles reverse. By equality of the left tails, the two periodic backgrounds have the same least period r and agree up to phase (an infinite periodic tail determines its full periodic extension). In particular r divides both block lengths. The right tail is also a shift of this same periodic sequence. Choose an offset u far enough to the left of the marks and both connectors. Choose v far enough to the right of them so the background starting at v has the same phase as the left background starting at u. Such v exists by shifting it through one period. The substring on [u,v) is the same fixed C at both centers, and the r-letter background block at either selected phase is a primitive word ρ.

In each sufficiently large finite word the gap from v at one center to u at the next lies wholly inside a repeated block. It begins and ends at the same phase: the r letters beginning at each endpoint agree and lie in that same periodic stretch. Distinct phases modulo the least period have distinct r-blocks. Hence the gap is a whole number of copies of ρ. These two exponents have slopes |X|/r and |V|/r, with constant offsets from the chosen cuts. If identical as functions the word is eventually a square. Otherwise they coincide at most once. The infinite primitivity hypothesis therefore gives the stated unequal exponents.

In this form no sublinear window is unique for large i. Each gap is linear in i, so windows meeting a copy of C repeat at the same offset around the other copy, and windows wholly inside a gap have room to move one period in at least one direction. If either original pump is empty, combine the two connectors cyclically into one and take d equal to the surviving block length. Only the single-interval or no-mark case applies. This completes the proof.

## What this does and does not exclude

[assessment] This proves the proposed shape constraint. A CFL contained in the unique-window language cannot have a pump of the second kind. The proof does not force any such pump in a grammar with high rotation density. It does not imply a bound on the density of primitive CFLs. In particular the radius establishing uniqueness can depend on the entire base word and pump.

## A uniform consequence for languages [written proof]

Write UF(k) for the words with a unique cyclic factor of length k(n), with 1 ≤ k(n) ≤ n and k(n) = o(n). If a CFL L is contained in UF(k), then for every fixed m ≥ 1 there is an absolute bound B(L,m) on the shortest unique cyclic factor of words of L containing exactly m letters b. Here “absolute” is independent of word length. In particular UF(k) itself is not CF when k(n) also tends to infinity.

To prove this, rotate to end in b, using cyclic closure and regular intersection. By Parikh's theorem on the finite-state tagged gaps, the vectors of a-run lengths before the m successive b's form a semilinear set. The following argument requires only semilinearity. Fix one linear component, write its base as c, its nonzero periods as P_j, and put D = 1 + ‖c‖₁ + ∑ ‖P_j‖₁. For any particular representation c + ∑ t_j P_j choose T among 1,D,…,D^s where s is the number of periods so that no coefficient is in [T,DT). This is possible by disjointness (for D=1 the sole vector is zero and can be handled directly). Freeze all coefficients below T. The resulting frozen vector has sum strictly below DT. A gap touched by any remaining period has length ≥ DT, and all other gaps have length < DT.

If there are no long gaps then the entire word has length < m+DT and is primitive by uniqueness, so use the whole word. Otherwise split the circle into clusters of consecutive b's connected by short gaps, bounded by long gaps on each side. Each cluster from first to last b has length at most m+DT. Some cluster occurs just once as a cluster. Indeed, otherwise add the same growing integer to every unfrozen coefficient. This stays in the component. All long gaps grow linearly and all short gaps stay fixed. For sufficiently large increments, any cyclic k-window either lies in a long gap and repeats there, or touches b's of at most one cluster and repeats at the corresponding offset of its duplicate. This contradicts containment in UF(k).

A unique cluster flanked by DT copies of a on each side gives a unique factor because the padding identifies its boundaries. With just one long gap the padding may wrap over itself, in which case use the entire word of length at most m+3DT instead. Taking the maximum over finitely many components gives the assertion.

For m=2 use a^i b a^j b with j ≥ i+2. Its shortest unique cyclic factor has length i+2. The substring b a^i b occurs once. Every shorter window containing one b repeats around the other b, and all-a windows of length at most i+1 occur at least twice in the longer run. Take arbitrarily large i and then j ≥ i+2 so large that k(i+j+2) ≥ i+2. Uniqueness persists upon extension. This violates any fixed bound for UF(k) itself. The argument does not bound the density of CFL subsets, because typical words have unbounded m.
