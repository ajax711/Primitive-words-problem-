# A uniform grammar cannot expose sublinear gap certificates

**[Written proof]** The bound below applies simultaneously to every marker count. It separates the verification cost of the [odd construction](odd-hierarchy.md) from what one context-free language of certificates can express. The final section gives a necessary condition on **all** parses in any grammar contained in Q.

Write a list of n positive or zero integers as the gaps in a b^{x₀} ⋯ a b^{x_{n−1}}. A power is equivalent to equality around the orbits of the shift by n/p for some prime p dividing n. All copies must start at markers, so this applies with empty gaps too.

## A density lemma

Let T be any semilinear subset of ℕ². Suppose that for each (n,k) in T with n≥2, we have k≥ω(n), where ω counts distinct prime factors. Then there are c>0 and C≥0 such that
```
                   k ≥ cn − C     throughout T.
```

Indeed, no linear component can have a period (h,0) with h>0. Otherwise fix its base (a,b) and choose more than b distinct primes not dividing h. By the Chinese remainder theorem there are arbitrarily large t≥0 with a+th divisible by all of them. This contradicts the hypothesis. Thus among periods with positive first coordinate the minimum second-to-first ratio is positive. Take it as c (or take 1 if there are no such periods) and absorb the finitely many bases into C.

This also gives an effective bound without computing a semilinear decomposition when T is the count image of a CFL. Map the word to one symbol per counted position, retaining the mark bit, and take a CNF grammar with h variables for this image. On each root-to-leaf path, a repeated variable whose intervening context has no marked leaf would pump a positive number of unmarked leaves, impossible by the same CRT argument. In particular every wholly unmarked subtree has at most 2^h leaves. In the subtree connecting the root to the k marked leaves there are k−1 binary branchings when k>0. Each chain of one-child vertices between branchings or leaves, including the initial chain, has at most h vertices by the same repetition argument. There are at most 2k−1 chains. Consequently
```
                   n ≤ k + (2k−1) h 2^h     for k>0,
                   n ≤ 2^h                 for k=0.
```

## From soundness to the cost bound

Use any common nonempty alphabet of gap values. A partial assignment to k of the n positions is sound if **every** completion is primitive. It need not be a minimal assignment. For each p dividing n there must be two assigned positions with different values congruent modulo n/p. Otherwise assign a constant to each residue, respecting all specified values, to obtain a power.

Choose one such edge per prime. These edges form a forest: a cycle would have one edge for a prime p, with displacement nonzero modulo p^v where p^v is the full power of p dividing n. Every other displacement is zero modulo p^v, contradicting closure of the cycle. Thus for n≥2 at least ω(n)+1 positions are assigned. This recovers the finite support obstruction and turns it into a uniform density bound using the lemma.

In particular let a context-free language of decorated inputs record one finite mark bit per marker, possibly along with arbitrary other finite annotations. Suppose for each accepted decoration the input gaps at marked positions constitute a sound partial assignment. It suffices to assume this for a common alphabet of admissible values containing the marked values on each individual input. The counts (number of markers, number marked) are semilinear by Parikh's theorem. Hence **every accepted decoration at all sufficiently large marker counts marks at least a fixed positive fraction of the gaps**. There is no restriction on ambiguity, the number of decorations, or the sizes of the gaps. The same proof works when the two counts come from a finite-state output or from additive weights on productions, by labeling the derivation trees and taking their context-free yields.

The odd construction uses at most 4ω(n) marked positions, hence at most 4 log₂ n. Even a single accepting computation of that cost for arbitrarily large n is impossible in such a uniform PDA. This remains true if the machine also accepts dense certificates, and even on a subsequence of prime marker counts. The argument does not assume that the PDA accepts precisely the odd lengths or tests primality.

## Consequence for ordinary grammar parses

Here is a version with no annotation assumption on the original grammar. Let G be any CFG with language contained in Q. Fix **any** two distinct binary blocks U,V of the same length. On words in (U|V)⁺, read them as letters 0,1. A power of this block list gives a power of its binary expansion, so every accepted list is primitive. Equivalently one can work with any two distinct marker blocks a b^i, a b^j, even of different lengths.

Fix a parse of such a word. Call a block independently replaceable if a tree node spans exactly that copy and its variable can also yield the other block. Consider all such positions, choosing one node per position. Their subtrees are disjoint, so arbitrary replacements at all these positions preserve membership. The other positions are therefore a sound partial assignment over the two-letter alphabet.

For every fixed G,U,V there exist c>0 and C≥0 such that **in every parse**, at least cn−C blocks among n are not independently replaceable in this sense. To see the required semilinearity directly, mark any subset of the replaceable positions. At a node with variable A capable of both blocks allow a shortcut emitting either complete block with a special bit on its first symbol. Keep all original productions unmarked. Intersect with the regular language of aligned blocks with only initial bits allowed (for marker blocks, use the next marker or the end as delimiter and require the complete shortcut to coincide with the block, for example by tagging its interior and end too). A shortcut expands back to a subtree of G, so this construction is sound. Conversely every chosen set of nodes in the given parse gives such a derivation. Count the blocks and the positions without shortcuts, and apply the lemma. The same reasoning permits any fixed finite vocabulary of equal-length blocks, using variables capable of every block in it.

For a concrete unary-pumping consequence let G be in CNF with h variables. There is a common D>0 such that a b-only subtree with more than 2^h leaves can be lengthened by D. Use a repetition in the bottom h+1 variable levels of a longest path, giving an increment between 1 and 2^{h+1}, and take their least common multiple. Fix N≥1. On
```
               a b^{N+D} (a b^N)^{n−1}
```
every parse has at least c_N n−C_N ordinary gaps containing **no** such large b-only subtree. Indeed, any ordinary gap with one can be independently changed from N to N+D. Mark the exceptional gap and all ordinary gaps lacking this freedom. The marked values are a sound assignment over {N,N+D}. The count image is semilinear: optionally tag one qualifying subtree in each selected ordinary gap by emitting a delimited run of its original length (only lengths ≤N are needed), and enforce the displayed regular input shape and at most one tag per gap by finite control. This proof applies to every parse of every grammar contained in Q. The displayed words are primitive, so a grammar for all of Q would have to parse them for every n≥1.

## What this leaves open

An unrestricted recognizer may depend on all positions, even on an input admitting a sparse certificate. A parse with no independently replaceable blocks satisfies the bound automatically. Nothing here proves that a CFG for Q must expose sublinear support. In particular unbounded ambiguity alone does not provide low-support parses. This is a barrier to a uniform implementation of the comparison scheme with its tested positions identifiable, not a proof of non-context-freeness.

## Application to the all-count construction

The [general fixed-count proof](all-counts.md) still has sublinear support. With k=ω(n), ordinary comparisons cost at most 4k positions in total. The terminal box replacement adds at most 3·2^k+4k, and the six-block signed-sum alternative reads only 6·2^{k−2} positions. Thus O(2^k+k) positions suffice uniformly. This is o(n): for large k use n≥(k+1)!, and for bounded k the numerator stays bounded.

If a single PDA implementation identifies the tested gaps by its transitions, an output bit marking those gaps can be exposed on the input. Guess the bit at each marker in advance and verify it against the transition trace before the next marker or end of input. The language of marked accepting runs projected to decorated words is context-free. The density lemma therefore rules out such an implementation even with nondeterministic guesses, even if only one sparse accepting branch is required for each of infinitely many counts. This inference requires the selected positions to be identifiable with finite control and to suffice for soundness independently of changes elsewhere. It is not a lower bound against all PDAs for Q.
