# A simultaneous obstruction for several cuts, including Boolean tests

**[written proof]** For any finite family of tests described below, there are a primitive word and a proper power of the **same length and letter counts** on which *every test gives the same answer*. They can additionally agree on any prescribed finite family of regular languages. The two words can be arbitrarily long.

The predicates on the individual type lists need not be sound, nor computable. Therefore even a fixed Boolean combination (including negations) of such predicates cannot characterize Q. The result strengthens the selector construction in [merged-followup.md](merged-followup.md) in two ways. It permits several different canonical decompositions of the same word, and it defeats correlations among finitely many separate answers. It does not cover an arbitrary test with access to several full lists at once.

## Test families

Each test reads the **cyclic list** of labels of the pieces from its own cut rule. Its label function on individual pieces must have at least one collision between distinct possible pieces. Infinite label sets, jointly injective maps and any predicate on one cyclic list are allowed. There are two versions of the theorem.

1. **Positive drift.** Each rule can have its own weights a = α > 0, b = −β < 0 and either reading direction. The test words have positive drift for every rule. Cut at strict records (height larger than at all earlier times in the bi-infinite periodic walk). Pieces have positive total and all proper prefixes have weight ≤ 0. Reading in reverse accounts also for the other convention in [r9_ulp §0](r9_ulp.md), since a record on the reversed word corresponds to a cut lower than every future height on the original. Labels can equivalently be defined on reversed pieces. Weights can be normalized by sign if the rule swaps signs for negative drift, using the branch in which a has positive weight.
2. **Balanced.** Use a = 1, b = −1 and cut at all global minima, or at all global maxima, independently per test. The test words have zero drift. Reversal and letter exchange are included, since these exchange extrema or reverse the pieces and list, which can be absorbed into the label function and predicate.

The two versions are separate. A family branching between the ordinary positive and balanced schemes must succeed on both domains, so a failure on either suffices. For a finite union of sound certificates based on these cuts, in particular, a necessary condition for coverage on each domain is that some individual type map be injective there. This does not make an injective type test context-free. The regular languages in the first paragraph are tested on the displayed linear representatives. For recognition up to rotation that depends on a joint choice of cut and automaton state, a separate argument would be needed.

## 1. Constructing interchangeable rows

Let k ≥ 1 be the number of cyclic tests. We construct two alternative words U_i(0), U_i(1) for each row i ∈ {1,…,k}. A cell consists of a fixed sentinel followed by one alternative per row in order. Arbitrary concatenations of cells have the following properties.

* The sentinel positions are intrinsically recognizable on the circle. Different bit vectors give different cells. The periods of the circular word must preserve the cell decomposition.
* Changing the bit in row i of any cell leaves the cyclic label list of test i unchanged, regardless of the other bits.
* The alternatives in each row have identical counts of both letters and act identically on every state of the prescribed finite automata.

To get the last property, first construct raw slots with two distinct, uniquely recoverable alternatives for test i. Concatenate 2t slots of this kind with t choices of each alternative. These words have identical counts. For t sufficiently large the central binomial coefficient exceeds the size of the finite product of the automata's transformation monoids, so two different slot lists have identical action. Choose them as the two alternatives of the row. This device does not require the original colliding pieces to have equal lengths. Once the rows are fixed all cells have the same length.

### Positive drift

Choose colliding pieces f_i, g_i for test i, writing them in physical order (reverse them if the test reads backwards). Choose L larger than all their lengths. For a large common H use the slots and sentinel

    a^H x a^H b^L a^H           (x = f_i or g_i)
    a^H b^(L+1) a^H             (sentinel).

For every rule and both directions, every slot and sentinel has strictly positive nonempty prefix and suffix weights. Indeed H times the smallest α can be taken larger than the largest β times the total number of b's in any one slot or sentinel. Every boundary is therefore a strict record in the oriented walk. The decomposition inside each slot is independent of every other slot. In test i, x starts at a record and forms exactly one piece, since the preceding padding or separator gadget ends at a strict record. Everything else in that slot factors independently of x. Thus the raw alternatives are interchangeable for test i. In the underlying circular binary string b-runs of length L+1 locate sentinels, and b-runs of length L locate the ends of the variable portions of slots. Fixed padding can be removed between these markers, so the bit vector is recoverable.

### Balanced

Pick a pair of colliding strict positive excursions for a minimum test, or strict negative excursions for a maximum test. Their heights relative to their starting levels have absolute value strictly below a common H. Use these slots:

    a^H b^H x          minimum test, x a positive excursion
    a^H x b^H          maximum test, x a negative excursion
    a^H b^H            sentinel.

The walk remains between 0 and H. In a minimum slot, the positive excursion x lies between consecutive minima. Replacing it leaves the minimum-test list unchanged for its designated test. In a maximum slot x lies between consecutive maxima, with the analogous property. In particular no alteration inside x changes which neighboring boundaries occur at the designated extremum. All runs of length H are the displayed ramps, since each nonempty x starts and ends with the letters opposite its neighboring ramps and has no H-run. A sentinel is exactly an H-ascent immediately followed by an H-descent immediately followed by another H-ascent. The next ascent can belong to the following slot. Thus sentinels identify cell starts, and the ramps identify the slot data uniquely.

## 2. A finite coloring lemma

Use the Hales–Jewett line property [published]. Here is a self-contained argument for the form needed. For any alphabet of size k and any finite number of colors there is d such that every coloring of the length-d strings has a monochromatic line: a nonempty variable set of coordinates, each filled by the same letter, and fixed letters elsewhere.

Induct on k, starting with the singleton alphabet. For k ≥ 2 choose m large enough for the induction hypothesis with k−1 letters and r colors. Divide d positions into m blocks, choosing their lengths b_i from left to right with

    b_i > r^(k^(b_1 + … + b_(i−1) + m−i)).

Process the blocks from right to left. At block i, the right blocks already have one free letter each and the left positions are still unrestricted. For each of the b_i+1 strings consisting of a prefix of copies of letter k and the remaining copies of letter k−1, record the vector of colors over every possible setting of the other positions and free letters. Two vectors agree. Fix the common positions of these two strings and use the differing nonempty interval for one free letter of block i. Switching that letter between k−1 and k preserves color in all contexts. Restricting earlier blocks later preserves this property. In the resulting m-dimensional space restrict to k−1 letters and take a line by induction. Its value for k has the same color as for k−1 by switching its variable blocks one at a time. This proves the lemma.

## 3. Converting the line into two words

Choose d for k letters and 2^k colors. Pick d distinct primes p_j and put P = ∏ p_j. For every string c in {1,…,k}^d construct P cells numbered u = 0,…,P−1. Set bit i in cell u to one exactly when

    p_j divides u for every j with c_j = i.

Color c by the k test answers on the concatenation. This word is primitive. Its sentinel positions force any period to be an integer number h of cells. In cell zero all bits are one, so they must also all be one in cell h. This requires every p_j to divide h. Thus h is zero modulo P.

Take a monochromatic line with variable set J. Make another word using only the constraints from the fixed positions off J, omitting every condition arising from J. It repeats after ∏_{j outside J} p_j cells, a proper divisor of P, including the empty-product case of one cell. For each i compare it to the line member with all variable positions colored i. Only row i could differ, so by §1 test i answers exactly as on that line member. The line is monochromatic, hence **all** its answers agree with those of the proper power. Counts and prescribed automata actions agree by construction. The primes can be chosen arbitrarily large.

## 4. Gap

[assessment] This leaves open a single stack that integrates information from multiple cuts **before** reducing each decomposition to finitely many answers. In particular the proof does not imply a lower bound for arbitrary CFGs. If a valid construction on this route used only the separate Boolean answers above, it would contradict §3; that precise strategy stops here.
