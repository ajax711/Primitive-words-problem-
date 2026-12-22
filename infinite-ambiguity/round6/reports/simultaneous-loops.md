# What inverse coding forces in a single parse

**[Written proof, conditional on the paired pumping lemma](uniform-pairs.md)** Assume a binary CNF grammar G generates exactly Q. No restriction is placed on its ambiguity. A loop at A is a derivation A ⇒* L A R with specified terminal flanks L,R. Its two phases need not agree. Say a primitive word U occurs as a period at A if L and R are positive powers of possibly different cyclic rotations of U.

We obtain two necessary conditions.

1. For **every** primitive U, there are words with arbitrarily many sites in every parse admitting U as a period. On a suitable infinite family the number of such sites is linear in input length, with a constant allowed to depend on U. Consequently some single useful variable admits at least a constant fraction of all binary primitive necklaces at infinitely many lengths.
2. There is an **infinite** sequence of distinct primitive periods of strictly increasing lengths with the following property. For each fixed initial segment, arbitrarily long words have a linear number of corresponding sites **for each period simultaneously, in every parse of the same word**. These sites can be chosen distinct. They support independent insertions using actual G productions. Furthermore, after passing to a subsequence and suitable parses, one variable occurs linearly often and admits all the periods of the infinite subsequence. At each occurrence one can independently insert any finite sequence of its loops.

A site here means a variable occurrence. Simultaneous insertion uses fresh copies of the loop contexts. We do not assume one can delete overlapping paths independently.

## 1. Lifting a loop back through a code

Fix a binary uniquely decipherable code h with nonempty codewords h(a), h(b). Make a nondeterministic finite decoder whose state is the proper codeword prefix read so far. On completion of a codeword one may output its letter and reset to the empty prefix. When this is also a proper prefix of a longer codeword one may instead continue without output. Require the initial and final states to be empty.

For an arbitrary CNF grammar F the usual product construction gives a grammar for the decoded outputs of valid coded inputs in L(F). Its variables are triples (p,A,q) recording the decoder states at both ends of a subtree. Terminal rules emit one letter or the empty string. Binary rules split through the common state of the children. Each parse of a coded word has such a decoration. Conversely the states of any product parse reconstruct an accepted input by choosing the original terminal rules. The initial variable uses the two empty states.

For clarity, we need a particular direction of parse transport across CNF conversion. In the decorated tree for a nonempty output, discard all empty-output subtrees. Contract chains of vertices with one surviving child, retaining the **bottom** vertex of each chain. This produces a binary tree of genuine original variable occurrences. To get one fixed finite CNF grammar for all these trees, keep the binary rules but allow each child triple to be replaced by any triple reachable by a chain of one-child steps, with a nullable sibling at each step. Retain the one-letter rules. For the start use a fresh symbol copying the rules of every triple reachable from the original start in this manner. Equivalently a parse may start at any such triple. Every contracted tree is admitted and every shortcut can be expanded, so the language is exact. The fresh root never occurs below itself and cannot be the top of a loop.

A loop on a path of the contracted tree with flanks b^u and b^v, u,v>0, gives a path in the *given* input parse with equal original variables at its ends. The decoder states agree separately at the two left cuts and at the two right cuts. Thus on each flank a closed decoder walk outputs only b's. For a walk from state z back to z, reading a flank F₀ and outputting b^t,
```
                       z F₀ = h(b)^t z
```
as strings. Since t>0, z is a prefix of h(b) (it is the unfinished prefix at the start of the first emitted b). Consequently F₀ is a cyclic rotation of h(b) raised to power t. This also covers a cut exactly on a code boundary. Distinct retained nodes in this one contracted tree map to distinct original occurrences.

## 2. Arbitrary periods

Given U, choose a letter x different from its first letter, and denote the other letter by y. Take
```
                h(b)=U,       h(a)=x^m y^m,       m>|U|.
```
This is a prefix code. In a cyclic coded word containing h(a), the transitions x to y having at least m consecutive x's before and m consecutive y's after them occur exactly at the middles of copies of h(a). Indeed U begins in y. In a string of U's every x-run has length less than m. At a join to a marker it may extend the marker's initial x-run, but this creates no other such transition. The final y-run of a marker cannot extend an x-run. These statements also hold for unary U (then U=y for primitive U).

A nontrivial root shift must preserve this nonempty set of transitions, and hence the starts of the a-codewords. Cutting at one such start, each copy is a sequence of complete codewords: an interval between two such starts is one a-codeword followed by whole b-codewords. Equal copies decode equally. Thus primitivity is reflected and preserved on words containing a. In particular
```
                h^{-1}(Q) ∩ (ab*)⁺ = Q ∩ (ab*)⁺ .
```
We may restrict the decoded grammar to outputs starting with a, by tracking finite states in its variables, or apply the paired lemma directly when the whole preimage is contained in Q. The latter always holds because h maps powers to powers.

Let D be the modulus for the resulting contracted grammar in [uniform-pairs.md](uniform-pairs.md). Fix a sufficiently large N≥D. The primitive lists with one gap N+D and n−1 gaps N give inputs for all sufficiently large n. Any given original parse contracts to a parse to which the lemma applies. There are at least c n disjoint gap pairs, each providing at least c N loops, with distinct top vertices. Lifting gives the claimed sites. As |h(w)| is at most a fixed multiple of nN, the bound is linear in coded input length. There are finitely many variables of G, so at each length some variable serves at least a 1/|V(G)| fraction of all primitive necklaces. One variable does so infinitely often.

## 3. Simultaneous periods

Write H₀ for the identity. Recursively, let Fᵢ be a contracted grammar obtained directly from G for the code Hᵢ. We only need its preimage on words starting with a. Write Dᵢ,cᵢ,nᵢ,Nᵢ for its constants in uniform-pairs.md. Choose an integer Mᵢ≥max(Dᵢ,Nᵢ,2) and put
```
           fᵢ(a)=a b^{Mᵢ+Dᵢ},   fᵢ(b)=a b^{Mᵢ},
           Hᵢ₊₁=Hᵢ ∘ fᵢ .
```
These codes are uniquely decipherable (use successive a's as boundaries), though not prefix codes. Each fᵢ preserves and reflects primitivity on all nonempty words. Any power in its image must start each copy at a marker, and each complete copy decodes uniquely. This also proves the same facts for all Hᵢ by composition. The periods Uᵢ=Hᵢ(b) are primitive with strictly increasing lengths. This construction first fixes one infinite sequence, without changing its early terms to suit later depths.

Fix k≥1. For arbitrarily large t use the single primitive word
```
                           W = Hₖ(a b^t).
```
For every i<k its decoding under Hᵢ has the form fᵢ(z), for z=fᵢ₊₁⋯fₖ₋₁(a b^t), with the empty composition allowed. It has |z|≥t+1 markers and every gap has length Mᵢ or Mᵢ+Dᵢ. Thus all the hypotheses for Fᵢ hold at once when t is sufficiently large. On an arbitrary **one** G-parse of W do the k contractions separately. For each i the lemma supplies at least cᵢ² Mᵢ |z| sites. This is at least δᵢ |W| where δᵢ=cᵢ² Mᵢ/max(|Hᵢ₊₁(a)|,|Hᵢ₊₁(b)|)>0. Importantly δᵢ is independent of k and t. The lifted loops for each level use only finitely many possible terminal flank pairs, since u,v are bounded in Fᵢ.

Taking δ=min_{i<k} δᵢ, greedily keep floor(δ |W|/(2k)) sites per level, always avoiding previously chosen nodes. Insertions at these occurrences are independent: replace a subtree rooted at A by the desired loop context around that entire subtree, working from the bottom up. Even if an original path used to *obtain* a loop passes through other chosen nodes, its fresh copy uses the original off-path derivations unchanged. This establishes simultaneous insertion, without a claim about simultaneous contraction.

For the last assertion choose one parse at each increasing depth, with t tending to infinity. Before discarding overlapping sites, for each level i some variable accounts for at least δᵢ |W|/|V(G)| sites. By successive infinite pigeonhole and a diagonal subsequence, for each i this variable can be fixed on a tail. Some variable A is chosen at infinitely many levels I. Taking the least such level shows that A occurs at a positive density independent of the later depth along the subsequence. For every i in I there is a concrete A-loop with period Uᵢ. All those loops are grammar rules composed into contexts and can be used at every A-site, with no decoder constraint needed in G. The assertion allows any finite choice at each of finitely many sites.

## 4. A necessary restriction on the phases

For any occurrence of A in a parse of w=xyz (the occurrence yields y), a loop cannot have its left flank a positive power of yzx and its right flank a positive power of zxy. Otherwise insertion gives
```
           x (yzx)^r y (zxy)^s z = (xyz)^{r+s+1}.
```
The same prohibition holds for a single nonempty flank of the indicated form with the other empty. This is an exact substitution argument, not a length estimate. It is tempting to apply it to the periods in §3, but those periods are shorter than W and their phases need not agree with the cuts of another occurrence.

## 5. Status

The conclusions are necessary conditions. Density of sites, and the ability to reuse loops from unrelated words, do not by themselves imply an aligned forbidden insertion. The constants for deep levels need not be bounded below uniformly. No claim is made about duplicating the same yield or bounding the ambiguity of G.
