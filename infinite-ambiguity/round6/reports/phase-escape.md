# A fixed offset can defeat arbitrary simultaneous insertion

**[Written proof]** The insertion conclusion in [common-code.md](common-code.md), viewed just as a rule for modifying words, is compatible with primitivity. In fact one can offer all targets at every selected site, with a single common variable and a regular choice of left and right flanks independently. The construction below does **not** give a context-free language covering all the source words.

Encode the binary letters by H(a)=a b^{10}, H(b)=a b^{11}. Complete copies of a power must align at markers, so the code preserves and reflects primitivity. In every encoded source H(W), W∈Q, select the second b of every gap. This gives at least |H(W)|/12 disjoint sites of length one. For each binary nonempty U define Rₜ(U) to be the rotation of H(U) starting just after t of the b's in its first gap, for t=4 or 8.

At any site put a variable A initially yielding b. Offer all the loops
```
                  A ⇒* R₈(U) A R₄(V)
```
with U,V arbitrary nonempty binary strings. In particular U and V may be independent repetitions of the same primitive word. Since Rₜ(U^r)=Rₜ(U)^r, these include every required period target. The two sets of flanks are regular: for t fixed they are
```
     (b^{10−t} | b^{11−t}) (a b^{10} | a b^{11})* a b^t .
```
One recursive rule using two regular flank grammars and the base rule A→b suffices. Iteration leaves the same form of flank pair since Rₜ(U)Rₜ(V)=Rₜ(UV). Iteration in the reverse order on the right causes no restriction. All choices at all sites are independent.

### Decoding after insertions

For an original gap x in {10,11} with a nonempty stack of insertions, let y and z be the first gap lengths in the resulting left and right target strings before rotation. The original b-run is replaced by
```
                 b R₈(U) b R₄(V) b^{x−2}.
```
Reading from the original marker, the new list of gaps is
```
             y−7,  ordinary*,  z+5,  ordinary*,  x+2.
```
Here every ordinary gap has length 10 or 11. The three exceptional ranges are {3,4}, {15,16}, {12,13}, respectively. In particular the closing gap recovers x. With no insertion the old gap stays ordinary.

If the resulting binary word is a power, shifting by a root preserves its cyclic markers and induces a nonidentity rotation of the gap list. If there are no insertions this is already impossible. Otherwise the rotation preserves the opening positions and hence the paired closing positions (take the next closing gap). Start at any opening and go around the circle. Discard each opening through its middle and up to its closing, keeping just the closing length minus two. Keep all ordinary gaps outside these intervals. This recovers the original cyclic gap list. The induced rotation preserves that list and moves the chosen opening to a different opening, hence acts nontrivially on the recovered positions. This contradicts primitivity of W.

### What the construction tests

Even arbitrary compositions of mutually transplantable loops at linearly many sites need not produce a power. If the sources are restricted to any context-free subset of Q, substitution here is itself context-free and sound. For unrestricted sources the untouched outputs, identified by the regular condition that every gap be ordinary, are exactly H(Q). Context-freeness of this full construction would already imply context-freeness of Q by intersection and inverse morphism.

The available loops at the selected sites in this example are external to the initial source derivations. In a hypothetical grammar for Q, some loops must also be witnessed by actual ancestor paths of the original parse, with both ends aligned to the same decoder states. The local example does not model those paths across all possible codes. It rules out an argument relying only on the freedom of insertion in a single code.

**[Finite check]** [check_phase_escape.py](../scripts/check_phase_escape.py) tested 306,730 configurations. Sources are all primitive words of lengths 1–3. Each site independently takes no insertion or two targets of lengths 1–2. The script constructs binary rotations directly, checks recovery and tests primitivity by searching in the doubled word. It also checks the concatenation identity on the short targets.

### Matching any prescribed local radius

For any positive integer d apply the morphism a↦a, b↦b^d to the entire construction. A power in the image would give a repeated gap list, which after division by d gives a power before scaling. The selected site now yields b^d. Its two cuts have at least d letters b on either side, as do the cuts of the two scaled rotations on their respective circles. The density is at least 1/(11d+1). Thus even the local agreement and short circular factor counts in [nested-alignment.md](nested-alignment.md) §4 can be met for any one prescribed radius. This scaling changes the code with d and does not provide the nested actual paths of that theorem.
