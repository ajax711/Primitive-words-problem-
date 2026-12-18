# How many source lengths does a power force?

**[written proof]** Round 9's [cross-length report](r9_residue.md) left open whether the enlarged closure can buy anything beyond one source length. For bounded target lengths the saving can be arbitrarily large, even allowing **all** substitutions at a common nonterminal, iterated without limit. With no target bound, the assertion that one source always suffices for a power is equivalent to CL5. This distinction prevents a finite search from being read as a general obstruction.

## 1. Definitions

Write T = {1y0y : y binary}, Q for primitive nonempty binary words, and call a word a power if it is u^e with u nonempty and e ≥ 2. T ⊆ Q by r9_residue §0. Use strict Chomsky normal form (CNF), binary productions and terminal leaves, start symbol absent from right sides. This loses no possible CFL separator T ⊆ L ⊆ Q, since such a language excludes the empty word and CNF conversion preserves its language. CL5 asserts that there is no such separator.

For any collection of parse trees, retain exactly the productions occurring in them. Call the resulting start language their closure. This is precisely arbitrary successive same-label subtree grafting [written proof, r9_residue §3]. Indeed for any target tree, start with a source using its root production, then replace the child subtrees by source subtrees using the required child productions, and continue downwards. Grafts preserve the production set. This works for a single source tree and for infinite collections. It need not describe just one application of Lemma R*.

## 2. Finite adversarial witnesses [written proof]

Fix any odd prime q and any cutoff N ≥ 2q. There is a CNF grammar G covering T such that:

* The only power of length ≤ N in G is (10)^q.
* Its derivation by grafting T-source trees needs **at least q different source lengths**, even if arbitrary parses of all T-words are available. These q lengths suffice.
* The other q−1 source lengths besides 2q can all exceed any preassigned bound, or can all lie below N if N ≥ 4q. In the first version there is no bound on source length as a function of target length alone in the class of all grammars.

Construction. Index positions starting at zero. Use q−1 nonterminals A_i, each with productions to either bit, for i = 1,…,q−1. Use the following start alternatives.

1. A template of length 2q with a fixed 1 at zero, A_i at 2i and zero at every odd position. Its only T member is 1 followed by 2q−1 zeros. Indeed every even site 2i other than zero is paired in T with an odd site modulo 2q, since q is odd.
2. For each i choose a different even length 2h_i > 2q. Use the all-ones string of that length except for a zero at h_i and the variable A_i at position 1. Its only T member takes A_i = 1, since position 1+h_i is a fixed one. For the bounded version choose h_i = q+i. Either version of this template is primitive. A single zero precludes a power. Two zeros would force a square with antipodal zeros, whereas positions 1 and h_i are not antipodal.
3. Include all T-words up to N by finite alternatives, and all words longer than N by a regular alternative, using private auxiliary symbols. The two template families have separate binary trees of productions whose internal labels below the start and all fixed leaves are private. Only the A_i are shared. CNF can be achieved by first making the auxiliary grammar separately, copying its start productions to the common start, and building each template on its own ordered full binary tree. Thus no other branch can create a new template combination or supply an A_i leaf.

In the first template, a period of a power would translate its nonempty set of ones to itself. It must be even. In the group of even positions, of prime order q, every nonzero translation generates the group. Thus all even positions must be ones. This is exactly (10)^q and it is obtained by taking all the A_i = 1. It requires the first template root from a T source of length 2q and the production A_i → 1 for every i, each available on T only at length 2h_i. Conversely take these q T parses and graft the leaves. This proves all assertions. One may T-trim by retaining one template parse for each designated source and picking arbitrary parses elsewhere. The lower bound survives and the displayed power remains.

For a fixed k the required number of source words never exceeds k³+2k once a target is in the closure, because one source per used production suffices. No sharp dependence on k is claimed.

## 3. Removing the cutoff changes the problem [written proof]

For a positive integer k let E_k be the union of **all** primitive-only binary CNF languages on labels 1,…,k with start 1 (unused labels allowed). This is a finite union, since there are at most 2^(k³+2k) rule sets. Thus E_k is a CFL inside Q. This definition does not presume that primitive-only grammars can be recognized algorithmically.

A binary word w lies outside E_k iff every ordered full binary parse of w labelled from this palette with start 1 and no other 1 has a power in its **own single-tree closure**. In one direction the induced productions form a grammar generating w. In the other, any parse in a primitive-only grammar has primitive-only closure. Consequently the following are equivalent.

1. CL5.
2. For every k there exists **one** w in T such that every allowed k-label tree for w self-grafts to some power.
3. For every k there is a bound B such that some w in T of length at most B forces a power of length at most B from every such tree.

Indeed CL5 excludes T ⊆ E_k. Conversely a separator on k labels would contradict 2. For fixed w there are finitely many trees, so the lengths of their shortest powers have a finite common upper bound whenever 2 holds. The witness power can vary by tree. When concerned about vacuous small palettes, k ≥ 2 suffices.

There is a concrete semidecision procedure at each k. Increase B, enumerate the indicated source trees, enumerate the powers up to B and check membership by ordinary CNF parsing. Halt when one w defeats every tree. If CL5 holds, this halts for every k, so a computable bound then exists. No termination proof independent of CL5 is supplied.

A strengthening costs no extra hypothesis. For any **finite** list of binary strings r let h_r map each bit c to c followed by r. It sends T into T, since h_r(1y0y) = 1 r h_r(y) 0 r h_r(y), and sends powers to powers. Under CL5 there is a single w making every h_r(w) outside E_k. Otherwise the finite union of the inverse images h_r⁻¹(E_k) would be a CFL separator. Include the empty r for w itself, and add any finite subset of T to the union to require w arbitrarily long.

## 4. Exact gap [assessment]

The missing statement is item 2 for unbounded k, **equivalent** to CL5, which suffices for Q non-CF. The family in §2 only defeats attempts to replace arbitrary grafting by a bounded number of lengths while retaining the same target cutoff. In particular it cannot refute item 2, because longer words in the regular alternative can supply powers. Conversely a general proof that some finite test always succeeds at each k would already settle CL5.

Two qualifications to the merged reports matter. The lower bound Θ(log k) for the stated prefix grammar sizes in r9_residue §5 does not imply Ω(k). And the substitution L = Q in r9_outside's MON argument uses the entire conditional assertion for hypothetical CFL separators. This substitution alone neither makes T dispensable in proving that assertion nor establishes impossibility of a monotone approach. None of the equivalences above relies on that inference.
