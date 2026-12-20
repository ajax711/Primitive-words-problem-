# What every grammar must do on long congruent gaps

**[Written proof]** This concerns all parses of arbitrary context-free grammars with language contained in Q. No assumption is made on ambiguity or on what the grammar tests. Unlike the unary example in [support-density.md](support-density.md), the density constant is independent of the gap length.

## Statement

Let G be any fixed grammar in binary Chomsky normal form with L(G) ⊆ Q. There are integers D, K, n₀, N₀ and a real c>0 depending only on G such that the following holds. Consider **any parse** in G of
```
                  a b^{x₁} a b^{x₂} ⋯ a b^{xₙ}
```
where n≥n₀ and N≤xᵢ≤2N with N≥N₀. Assume the xᵢ are all congruent modulo D.

There is a noncrossing matching of at least cn disjoint pairs of distinct gaps, and one pair of integers 1≤u,v≤K, such that in every matched pair (i,j), i<j, the tree contains at least cN independently repeatable contexts of the form
```
                    A ⇒* b^u A b^v
```
adding the left flank in gap i and the right flank in gap j. All displayed contexts may be deleted or repeated independently, leaving the inside subtree in place. In particular the whole grid
```
             x + Σ_{(i,j)} tᵢⱼ (u eᵢ + v eⱼ),    tᵢⱼ integral, |tᵢⱼ| ≤ floor(cN)
```
belongs to the language in gap coordinates. Every word on this grid is primitive. The pairs, and the common slope, may depend on the parse. The phrase “independently repeatable” allows nesting along paths, with no production occurrence used by two contexts. It does not assert multiple parses of any one grid point.

If Q is context-free, choose any CNF grammar for it. The statement then applies, for example, to every parse of every sufficiently large list with one gap N+D and all others N, simultaneously for arbitrary large n and N. The unique exceptional length rules out all powers. Changing a grammar to CNF here only needs to preserve its language, since the argument applies anew to each CNF grammar.

## 1. A uniform pumping bound with movable seams

Fix a context-free language of strings over a marker a and a finite collection of unary tokens. A token of weight w≥1 either stands for exactly b^w or is flexible and stands for any b^{w+tD} for t≥0. Choices at different occurrences are independent. Require **every** expansion of every string to be primitive. We consider token strings starting at a and their gaps, as above. Write Bᵢ for the sum of weights in gap i.

Suppose Bᵢ≡R modulo D throughout, and every gap has an expansion of length at least N. Call a gap light if Bᵢ≤N/2, and heavy otherwise. A light gap must contain a flexible token. There are constants C,C' independent of N,R such that
```
                   n ≤ C (# heavy gaps) + C'.
```
Here are details, since ordinary semilinearity with a fixed cutoff N does not give the needed uniformity.

Take a fixed CNF grammar for the token language restricted to strings starting with a marker. Mark the leaves for heavy markers (the a immediately before a heavy gap). Color every cut in the token string with the following information:
* whether it is before the first marker, in a heavy gap, or in a light gap, using the last marker strictly to the left of the cut,
* the weight since that marker modulo D,
* in a light gap, whether its prefix already contains a flexible token.

Use a special initial color before the first marker. Color a variable occurrence by its variable and the colors at both ends of its yield. The number H of colors is independent of N.

Suppose two occurrences of the same color on a downward path give an outer yield v x y with inner yield x, where v,y together contain at least one marker and no heavy marker. Pump the context, giving v^t x y^t in place of v x y for any t≥1. Consider either repeated side containing markers. Both ends of that side are cuts in light gaps: the last marker of the side is light and the cut colors agree. Each new gap at a join consists of the prefix up to the end cut and the suffix from the start cut. Its weight is at most N and congruent to R. It contains a flexible token because the prefix flags agree: either the end prefix contains one or the start suffix does. Every other newly copied complete gap on this side is light. Thus these extra gaps can realize **every** length ≥N congruent to R. A side containing no marker only lengthens one gap by a multiple of D since the cut residues agree. It may be kept exceptional. All old gaps can still realize some length ≥N in the common residue class. More explicitly, on a side containing markers the external pieces at the first and last copies are unchanged, and each original internal gap occurs unchanged. We may exempt all n old gaps, counting an enlarged old gap as old. No new gap requires exemption.

The pumped marker counts are n+(t−1)h, h>0. Choose t with more than n distinct prime divisors of this count, by prescribing divisibility by primes not dividing h and using CRT. There is a prime p of the new count m for which no two exempt positions are congruent modulo m/p. Indeed, otherwise choose an edge of exempt positions per prime. They form a forest: in a cycle all but the edge for p have displacement divisible by the full p-part of m, while that edge does not. This contradicts the number of primes. Pick an admissible expansion at every exempt position and copy its length on its entire orbit modulo m/p. Fill any unassigned orbits uniformly in the same class at lengths ≥N. The independent choices produce a p-th power, a contradiction.

Finally retain in the parse only nodes having marker descendants, suppressing unary chains for counting purposes. In this binary marker tree, follow any path and charge a step only when its off-path branch has a marker. If all the off-path branches on a segment have no heavy marker, at most H such steps occur there by the preceding argument. Thus a subtree containing no heavy marker has at most 2^H marker leaves. In the subtree connecting the root to k>0 heavy leaves there are k−1 binary branchings and at most 2k−1 chains of one-child steps. Each chain sheds at most H subtrees containing markers, each of size at most 2^H. Thus n≤k+(2k−1)H2^H, and for k=0 we have n≤2^H. This proves the bound.

## 2. Turning an arbitrary parse into tokens

In a parse of G keep the marker tree before suppressing chains. Each one-child step comes from a binary rule with one child containing all markers below the rule and one child generating only b's. Record the side on which this pure yield is attached. Decompose each maximal one-child chain into maximal consecutive runs of the same side. Each such run is a context from a variable A down to a variable B, emitting a positive number L of b's all in one gap. Together these runs account for every b exactly once.

For each choice of A,B and side, the possible lengths of nonempty runs (without imposing maximality) form a unary regular language. Indeed follow the path as a finite walk between variables with side languages the b-only yields of siblings. These are unary CFLs, hence ultimately periodic by Parikh's theorem, and concatenation along finite-state walks preserves regularity. Fix a common eventual period D≥1 and threshold T≥1 for these finitely many sets.

For L<T use an exact token of weight L. For L≥T use a flexible token of weight w in [T,T+D−1] congruent to L. Put W=T+D. All lengths represented by this token are possible for the same interface A,B and side. The resulting strings are generated inside a **single fixed** CFL of tokens all of whose expansions are in L(G). To construct it, retain the marker productions, use branching productions with both children required to contain markers, and allow shortcuts A→token B or A→B token for the indicated contexts and admissible tokens. Variables in this grammar generate marker-containing subtrees. Restrict to strings starting with a marker. Adjacent shortcuts need not be maximal, which is harmless since they can be filled independently. This gives a token parse for the maximal runs of every original parse and allows extra token strings only with sound expansions.

The original gap lengths are expansions. By §1 there is a constant δ>0 such that, for n sufficiently large, at least δn gaps have Bᵢ>N/2. Each such gap contains more than N/(2W) distinct runs. In particular the original tree has at least α nN runs with α=δ/(2W), uniformly in N. The upper bound 2N was not used up to this point.

## 3. From changes of side to bounded two-sided loops

Write h for the number of variables of G. On each maximal one-child chain group runs consecutively into disjoint batches of 2h+1 whole runs, discarding the last incomplete batch. There are at most 2n−1 chains. Consequently for N sufficiently large there are at least β nN full batches with β=α/(2(2h+1)). Every b belongs to only one run, so at most 2nN/K batches have total length exceeding K. Choose K≥4/β. At least γ nN batches of length at most K remain, where γ=β/2.

In each retained batch inspect the h+1 boundaries numbered 0,2,…,2h from its top. Two carry the same variable. The intervening path spans at least two consecutive runs, so emits nonempty strings on both sides. This gives one context with positive increments at most K. Contexts from distinct batches use disjoint productions including their pure sibling subtrees. Inserting a copy or bypassing any of these paths leaves the same variable interface for everything below. The marker order and count are unchanged.

Each chain spans a fixed nonempty interval of marker leaves, say markers i+1 through j. The two sides of its loops contribute in gaps i and j, respectively. A retained chain cannot begin at the first marker (i=0), since the word has no leading b's. Intervals of markers from a parse are laminar, so their gap pairs cannot strictly alternate.

Discard chains with fewer than γN/4 chosen loops. At least γ nN/2 loops remain since there were at most 2n−1 chains. At any one gap at most 2N loops are incident, since each spends at least one distinct b there. Greedily choose a chain and remove all chains sharing either of its gaps. Each choice removes at most 4N loops. This gives a matching of at least γn/8 chains. On each, some (u,v) in {1,…,K}² occurs at least γN/(4K²) times. Pigeonhole once more among the chains to keep at least γn/(8K²) with the same pair. Taking c=γ/(8K²) proves the statement.

## 4. Arbitrarily separated active gaps, with a fixed set of directions

There is a useful distinction between the length bound on **literal subtrees** and the size of the **increments in the grid**. In the following strengthening the grid increments and the congruence modulus can be fixed before the spacing between active gaps is chosen.

Fix G as above. There are D and K₀ depending only on G such that for **every** fixed binary word U beginning and ending in a, the grid conclusion holds on
```
                   U b^{x₁} U b^{x₂} ⋯ U b^{xₙ}.
```
Here (u,v) is bounded by K₀, and c,n₀,N₀ may depend on U. Changes affect only the displayed b-runs. The loops yielding the small increments may now use different derivations of the same one-sided contexts. No assumption that the representation by U is unique is needed.

Indeed, use the same token grammar from §2 with the same D,W. Fix one tokenized version B of U: it has all its a's and the intervening sequences of tokens, with one allowed expansion equal to U. There are finitely many such B because weights are positive. Different copies of U may be tokenized differently. In the token grammar apply the finite-state transduction which replaces **each** occurrence chosen for a copy of U by a fresh marker, permitting all these B's at every choice. Retain the intervening tokens. Require the whole input to be consumed in this form. This is a fixed CFL for fixed U. Since U begins and ends with a, the displayed gaps are whole original gaps. Every expansion of the new string is primitive as a list of marker gaps: a power of the list would expand, with each B realized as U, to a binary power in G. Thus §1 applies to the new marker, and gives at least δ_U n displayed gaps of base weight greater than N/2.

Use the original tree on **all** its a's to form the chains of §2. There are at most 2n|U| chains. At least δ_U n N/(2W) runs are attached in displayed gaps. At most n|U| runs attach elsewhere, since each consumes a letter inside a U. Group into batches as before, discarding incomplete batches and batches with any run outside the displayed gaps. This loses at most (2n|U|)2h+(2h+1)n|U| runs. For sufficiently large N there are at least β_U nN surviving batches for a fixed β_U>0. Pick a two-sided loop in each. Discarding chains with few loops and choosing a matching works as in §3, using the bound 2n|U| on chains and a threshold β_U N/(4|U|) loops per retained chain.

For each loop replace the individual run lengths by their token weights. Its two side totals now lie between 1 and K₀=(2h+1)W. For each retained chain choose a most frequent **ordered list** of run interfaces, sides and token weights in its chosen loops. There are only finitely many possibilities depending on G. Reserve one such loop and retain a positive fraction of N other copies. For a positive increment insert copies with the reduced lengths. To decrease by t times the reduced totals, remove t of the original copies. On the reserved loop add to each corresponding run the sum of removed lengths in excess of that run's reduced length. This excess is zero for exact tokens and a nonnegative multiple of D for flexible ones. The changes are legal and achieve the claimed net decrease. A final pigeonhole among the chains gives a common pair (u,v). This also permits arbitrary **positive** multiples independently with no upper bound, since insertion is unrestricted.

In particular take U=a^s, with s arbitrary. Matched displayed gaps then have at least s markers on each side between them on the circle. Each interval of the grid is generated by genuine parse changes. If G generates Q, inputs with just one length N+D and all others N must be present for every s and all sufficiently large n,N: a power would repeat the unique longest cyclic b-run. This rules out a fixed bound on the number of intervening markers for two-sided b-only contexts in the parses needed for Q.

## 5. A limitation realized by a single unambiguous grammar

The grid conclusion alone cannot yield a contradiction, even with arbitrarily many markers separating the paired gaps. Consider the language
```
         (a⁺ b^i a⁺ b^j)(a⁺ b^k a⁺ b^k) ⋯ (a⁺ b^l a⁺ b^l)
```
with positive lengths, any positive number of pairs including the first, i≠j, and independent choices of the common length in each subsequent pair. The displayed pattern describes an unambiguous CFL. Split at the uniquely determined maximal runs, compare the first pair for strict inequality with disjoint choices of direction, and use matched unary recursion for all subsequent pairs. Equivalently a deterministic stack suffices.

Every word here is primitive. A copy boundary of any power must be at a cyclic b-to-a transition, so the list of b-run lengths itself would be a power. Let its proposed root have length d and exponent e≥2. For even d, the unequal-pair count is a multiple of e. For odd d, e must be even. In two consecutive copies the disjoint pairs check every cyclic neighboring edge of the root exactly once, since stepping by two visits all residues. A cyclic list cannot have exactly one change. Repeating these two-copy groups still cannot give one unequal pair.

This single language contains every even-count example with U=a^s, first gap N+D and all other gaps N. The equal pairs can all move independently by (1,1) without threatening primitivity. Thus neither the one-defect examples nor just the existence of many independent paired changes separates Q from context-free languages. The unresolved issue is the simultaneous coverage of arbitrary primitive gap lists by one grammar.
