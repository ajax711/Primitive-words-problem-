# A single code forcing simultaneous loop access

**[Written proof, conditional on the paired pumping argument]** Suppose a binary CNF grammar G generates exactly the primitive words Q. There exist one fixed injective nonerasing binary morphism H preserving and reflecting primitivity and a constant δ>0 with the following property.

For **all** W,U ∈ Q, every parse of H(W) has at least δ|H(W)| distinct variable occurrences at which the grammar admits a loop
```
                  A ⇒* L^r A R^s,     r,s ≥ 1,
```
where L,R are possibly different rotations of H(U). This includes U=W. Neither the code nor the density bound depends on W,U or the parse.

Stronger still, partition the target periods H(U) into finitely many classes independent of the source parse. On each parse there is a disjoint allocation of at least δ|H(W)| sites per class (reducing δ as necessary). Each site in that class accepts **every** target period of the class. One can insert any finite sequence of these contexts at each site, independently at all allocated sites. All resulting words must be primitive. The contexts are available from the grammar, not necessarily already present in the given tree. No hypothesis on ambiguity, sparsity, or a particular parsing algorithm is used.

The proof uses [uniform-pairs.md](uniform-pairs.md) §§1–3 and the parse transport in [simultaneous-loops.md](simultaneous-loops.md) §1. The key distinction from a separate pumping argument for each U is that a finite minimization over codes lets us keep every required class when passing to smaller coded languages.

## 1. Stabilizing a finite set

Call a morphism admissible if it is injective, nonerasing, and maps primitive words to primitive words. Reflection is automatic since powers map to powers. Admissible morphisms contain the identity and are closed under composition. Given a primitive binary string Z let C(Z) be the subset of variables of the **original G** admitting a loop as in the statement for some rotations of Z. Define
```
                  P(h) = { C(h(U)) : U ∈ Q }.
```
All P(h) lie in one finite set of possibilities, even though the number of states for decoding h need not be bounded. For admissible f, P(h ∘ f) ⊆ P(h). Choose h₀ minimizing the cardinality of P(h) among admissible h. Then P(h₀ ∘ f)=P(h₀) for every admissible f. Denote this common set by P. Work only with extensions of h₀ below. We do not assume up front that the empty class of variables is absent.

## 2. Forcing one member of P

Fix a current code h and J∈P. Choose V∈Q with C(h(V))=J. Use the prefix code g with g(b)=V, g(a)=x^m y^m, where y starts V, x is the other letter, and m>|V|. The marker-transition argument in simultaneous-loops.md §2 proves admissibility on words containing a. On unary b-words this follows from primitivity of V.

Decode h ∘ g in G by the product and contraction construction. This gives a fixed CNF grammar F for Q. Let D,c,n₀,N₀ be its paired pumping constants. Fix M≥max(D,N₀,2) and set
```
               f(a)=a b^{M+D},        f(b)=a b^M .
```
This code is admissible by marker alignment and distinct gap sizes. Put h'=h ∘ g ∘ f.

For any Z∈Q of length at least n₀, take **any** original parse of h'(Z). Its contraction gives an F-parse of f(Z), with |Z| gaps between M and 2M, congruent modulo D. The paired pumping lemma gives at least c²M|Z| distinct loop tops in that contracted tree. Each lifts to a distinct original occurrence with both terminal flanks positive powers of rotations of h(g(b))=h(V). Hence these sites have labels in J. In particular J cannot be empty. Writing B=max(|h'(a)|,|h'(b)|), the number of sites is at least
```
                          (c²M/B) |h'(Z)|.
```
The fraction can be small, but is independent of every later extension: substitute any further coded primitive word for Z. The length threshold is preserved because the extensions are nonerasing. These occurrences even come with actual two-sided paths in the source parse for the chosen representative h(V).

## 3. Forcing all classes

Run §2 once for each J∈P, starting at h₀ and updating the current code each time. The equality of the sets P guarantees each next representative. Let h* be the last code, η the minimum of the finitely many positive density bounds and n* the largest threshold. Then every G-parse of h*(Z) for Z∈Q of length ≥n* has at least η|h*(Z)| sites labeled in J for **each** J∈P. Each bound holds on this same tree, even though the contractions establishing them can be different.

Put k=|P|. Extend h* once more by an admissible code of the form a↦ab^{t+1}, b↦ab^t with t≥max(n*,4k/η). Call the result H. Now every W∈Q, including either single letter, meets all thresholds after this inner encoding. Moreover |H(W)|≥4k/η. Greedily select floor(η|H(W)|/(2k)) distinct still unused sites for each J. At each step fewer than η|H(W)| sites have been exhausted, and the number chosen per class is at least η|H(W)|/(4k).

Partition targets by C(H(U)). This is exactly P. At a selected occurrence for J, its variable belongs to C(H(U)) for **every** target of that class by the definition of equality of sets. For each variable and target choose one witnessing context. Replace subtrees by these contexts around the existing subtrees from the bottom up, using fresh copies of the off-path trees. This permits any finite insertion list, including at nested sites. No identification of equal yields among different derivations is used.

## 4. An exact constraint on the cuts

For a target T of length m, write Tᵢ for the cyclic reading starting at cut i modulo m. Define R_A(T) ⊆ (ℤ/m)² by membership of (i,j) when A admits a loop with flanks Tᵢ^r, Tⱼ^s for positive r,s. The following three properties must coexist:

1. For each T=H(U), every parse of T has at least δm sites with R_A(T) nonempty.
2. At every such site spanning cuts (i,j) on T we have (i,j) ∉ R_A(T). Indeed if T=xyz with y the yield, the insertion would give x(yzx)^r y(zxy)^s z = T^{r+s+1}.
3. The same exclusion applies to every composition of loops at that variable. In fact no variable occurring in the parse may replace its yield y by a longer path from i to j around T that adds a whole positive number of turns. Any such substitution gives a power even if the longer derivation does not contain the old subtree.

This leaves an alignment problem. Knowing only that a relation is nonempty at many sites does not put those sites in the relation. In particular the density estimate counts variable occurrences, not pairs in a relation of size m². This theorem gives a necessary condition for Q to be context-free. It does not show that the three properties conflict.
