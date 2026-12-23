# A fixed grammar cannot keep the leading rank loss bounded on equal gaps using equal comparisons

**[written proof, unaudited]** This is a necessary condition on arbitrary grammars inside Q. It uses pumping across marker counts. The shapes need not come from a single selected derivation scheme. The word sizes and the modulus in the application can be chosen after the marker count. The proof includes an integer step because rational corrections by themselves need not give grammatical powers.

## 1. Statement

Fix a binary CNF grammar G with L(G) ⊆ Q. Write a word starting at a marker as ∏ ab^{xᵢ} on m gaps. Use the actual protected chain decomposition of [parse-inequality.md §2](parse-inequality.md), keeping column locations. Thus

    x = c + P u,        u nonnegative integral.

All nonnegative integral reassignments give words in G. The matrix P has bounded entries, on one or two gaps per column. A **shape** retains the contracted binary marker tree, its grammar interfaces, and the local bases and available column lists, forgetting u. There is a fixed finite grammar of these shapes. We can also use independently assignable finite linear components on the marker chains.

Fix any integer d₀. Then m is bounded in terms of G,d₀ for shapes with the following properties:

1. There exists a signed integral solution c + Pz = 0. No claim is made that this solution gives a derivation.
2. Some sublist F of P has only singleton columns and paired columns with equal positive entries. There is a vector y strictly positive on all of F with Fy = 1, the vector of all ones.
3. The codimension d of span F in the m gap coordinates is at most d₀.

The signed zero condition is automatic on sufficiently divisible inputs for fixed m, as proved in §7. Section 6 allows unequal growth with bounded accumulated ratios. Section 7 applies the result to **every** parse, with no hypothesis on its column types.

## 2. A power from an orbit map of full rank

Let p be a prime divisor of m. Write V for the space of vectors constant on orbits of the shift by m/p. For every shape in the statement,

    span F + V ≠ ℝ^m.                                           (1)

Suppose equality held. Choose an integral matrix B with kernel V, for instance the shift difference. The integer columns of BF span the image of B over the reals. There exists a positive integer L with L times every column of BP integrally representable by BF. This follows by clearing finitely many rational preimages.

Start at the signed solution z. Increase its coordinates outside F by nonnegative multiples of L until they are nonnegative. Compensate their B-image by signed integer changes on F. We now have B(c+Pu)=0, with only the F coefficients possibly negative. There is a strictly positive rational solution of Fy=1, by rational linear equations and openness. Clear denominators to get a positive integral vector mapping to a constant. Add sufficiently many copies on F. Now all coefficients are nonnegative, the B-image is still zero, and each orbit has equal gap lengths. This gives an accepted p-th power. Notice L need not be bounded across shapes.

Equivalently, writing H for a matrix of basis rows of F^⊥, some nonzero linear combination of its rows sums to zero on every p-orbit. We will force this to fail for a pumped shape.

## 3. Finite control plus a fixed number of additive equations

We detail the language argument because neither arbitrary linear feasibility nor arbitrary signed integer feasibility on growing matrices is a finite-state test.

A shape is a finite-labeled ordered binary tree. Every node has two boundary gaps, numbered by the marker counts before and after its interval. The root's left boundary is gap zero, kept empty and omitted. At a binary node the two children share the split gap. Every internal gap is introduced once at a split, and the last gap at the root. Local data of a node contribute to its two boundary gaps. Bases and lists come from finitely many local choices by the protected-walk bounds, or by fixing finite linear decompositions of the unary-chain walks. The choice at one node can be realized independently given its two grammar endpoints. Thus one may generate all locally realizable choices with matching endpoints. Keeping extra occurrences is harmless. We use only choices for which every nonnegative reassignment is legal. The finite-state restrictions below can be implemented by augmenting node labels and checking parent and child labels.

**The positive constant test.** Normalize F columns by dividing by their nonzero entry. A nonnegative assignment giving every vertex total one is a fractional matching with singleton options. If such an assignment exists positive on a particular edge, one exists on that edge in half-integral weights. Maximize its coordinate in the compact feasible polytope and take an extreme point. Positive columns there are independent, else a small signed perturbation in both directions works. A component of the positive support is a tree, a tree with one singleton, or a connected graph with one odd cycle and no singleton. Indeed a connected component on v vertices has at least v−1 ordinary edges and at most v independent columns, and an even cycle is dependent. Leaf elimination gives integral values except possibly on an odd cycle, where solving consecutive sums gives halves. For a tree with a singleton start elimination away from the singleton.

Consequently positivity on **all** columns is equivalent to feasibility and separate half-integral feasibility with each one distinguished positive, by averaging. Existence of a half-integral solution is a finite tree test: guess 0,1,2 units per normalized column, accumulate boundary totals capped at 3 and require exactly 2 at every completed gap. With one distinguished column also require its positive use. To test that no column fails, mark one occurrence, complement the test on marked trees, project away the mark and complement again. These operations are finite by subset determinization of bottom-up tree states. Require ordinary feasibility as well.

**The row labels.** A marked vertex with a singleton has forced row value zero. Along a pair, row values negate. Thus each bipartite connected component with no singleton contributes one independent signed row. For fixed d≤d₀ label each gap by 0 or ±eⱼ for 1≤j≤d. Enforce that each signed class is nonempty (at least one of the two signs), connected ignoring sign, and that corresponding rows annihilate F. Test that there is no nonzero signed row supported entirely on zero-labeled vertices by guessing a scalar label in {−1,0,1} at every gap and complementing existence. Connectivity of a class is tested by excluding a partition into two nonempty parts with no edge between them. All guesses at gaps are propagated consistently through the two-boundary description. The resulting columns of H specify a basis as required.

**Signed integrality.** Put L₀=2 lcm(1,…,K), where K bounds entries. Every vector in span F divisible by L₀ has an integral preimage on F. This follows by solving on independent columns with the same leaf and odd-cycle calculation, then restoring the original column factors. Guess a residue 0≤uᵢ<L₀ for every column of P and require c+Pu=0 modulo L₀ at each gap, by the boundary test. It remains to enforce

    H(c+Pu+L₀ P t)=0                                  (2)

for signed integral t. This is equivalent to signed zero together with the residue test: given (2), cancel the parenthesized vector by an integral F preimage. Conversely take the residues of a signed solution.

Equation (2) uses d additive coordinates. Each local choice contributes its share of H(c+Pu) using its two endpoint labels. Allow arbitrary repetitions of the positive or negative vector L₀ H Pᵢ at the node for each local column. These repetitions can be generated by extra unary rules. All individual weight vectors are from a fixed finite alphabet.

We have thus obtained a context-free language of finite weighted letters with a projection to the sequence of columns of H in marker order. Output a gap label once at its introducing split in inorder, the last at the end, erasing other letters under projection. Use the tree states as nonterminals, with auxiliary output for the additive contributions and repetitions. Keep only derivations of total weight zero. This last filter need not preserve context-freeness. The next step uses the grammar **before** filtering.

## 4. A pump preserving all the additive equations

For a fixed finite weighted grammar as above, unbounded projected lengths among weight-zero derivations imply a family of projected words

    U₀ V₁^s U₁ V₂^s ⋯ V_b^s U_b,         s=0,1,2,…,

all from weight-zero derivations, with length m(s)=A+Bs, B>0. Here all pieces are fixed. To see it, repeatedly cut out a context between two equal variables on a descending path. One can choose bounded-size contexts by taking a deepest node whose subtree has a repetition on a path. Its child subtrees have bounded height. The remaining repetition-free tree also has bounded size. Record the counts of each of the finitely many removed context types, with the hole indicated. Parikh vectors, projected lengths and total weights add under these removals.

Take a sequence of strictly increasing projected lengths. Pass to the same remaining tree and same set of used context types, and choose two count vectors ordered coordinatewise by Dickson's lemma. Their difference is nonnegative, has zero weight and positive projected length. In the smaller **original** tree each required root variable occurs, since removal only discards nodes. Wrap occurrences by the indicated extra copies of the fixed contexts, s times their multiplicities in the difference. Use the original sites, even if nested, stacking copies of each type together. This gives the displayed family: each context contributes repeated fixed left and right flanks, with fixed multiplicity absorbed into the repeated word. The filter survives exactly.

## 5. Killing every possible orbit obstruction simultaneously

Suppose m is unbounded, and pass to fixed d and the family in §4. If d=0 then (1) already fails for m≥2. Otherwise choose a positive common multiple q of the nonempty repeated word lengths. For each column-label sequence H(s), the difference between it and its cyclic translate by q is supported on at most C positions for a fixed C: only the fixed pieces and at most q positions at the end of each repeated piece need be included. This bound holds for every linear combination g of the rows as well.

Choose more than C² different primes avoiding Bq. By the Chinese remainder theorem choose s arbitrarily large with every selected prime dividing A+Bs. In the common exceptional set of at most C positions some selected prime p has no two distinct positions in the same orbit of the shift m/p. Indeed a fixed pair cannot collide for two distinct primes since the two shift subgroups intersect trivially.

If g sums to zero on every p-orbit, its translate by q does too. Hence the difference has zero orbit sums and at most one possible nonzero per orbit. It vanishes identically. Thus g has period gcd(m,q), which divides m/p as p does not divide q. Now each orbit sum is p times one value, so g=0. This contradicts (1) for the actual shape giving this pumped word. The boundedness theorem follows.

## 6. Unequal growth

For a path of paired columns, traversing a column with entries u at the old vertex and v at the new one transports a row value by −u/v. Say the path has height at most B if the absolute value of the resulting product has numerator and denominator at most B in lowest terms. Use all simple paths, including single edges. The boundedness result of §1 still holds if the equal-entry requirement is replaced by a fixed bound B on these heights. In particular a bounded number of unequal edges per simple path suffices. Height here controls denominators as well as magnitudes.

We need only change §3. It is enough to give finite tests accepting all the desired shapes and possibly more, as long as every accepted shape has positive feasibility, correct row labels and signed zero. There is no need to test the path bound itself.

**A denominator bound for independent systems.** Take any independent column sublist of F. In each connected component choose a spanning tree and propagate the rational values λ from root value one using the rule above. By hypothesis these values lie in a fixed finite set of nonzero rationals. Scaling rows by λ makes each tree column a scalar times an oriented difference. The scalars belong to a fixed finite set excluding zero. By independence there is at most one extra column per component and if present its scaled entries have nonzero sum. To solve for a right hand side in the span, first solve for that extra coefficient by summing the scaled equations. Solve each tree coefficient by summing the remaining equations over one side of the tree edge and dividing by its scalar, with the appropriate sign. Thus on integral right hand sides all coefficient denominators divide a constant L₁ depending only on the finite sets. Indeed sums use a common denominator for the λ, then at most one division by an extra column sum, then at most one division by a tree scalar. The length of the tree path never enters the number of divisions.

In the compact polytope Fy=1, y≥0, each coordinate is at most one. Every extreme point has independent positive columns. So for each column there is a feasible assignment positive on it with values from {0,1/L₁,…,1}. Use that finite grid in the positive test. Even on extra shapes, passing it gives true strict positivity by averaging.

**Certifying a basis for the rows.** Guess a spanning forest on the pair graph of F and propagate the finite λ labels along its edges. We may include the corresponding negative values as well. This is a finite test: select edge occurrences, forbid disconnected endpoints of any unselected pair by excluding a separating two-color partition with no selected edge crossing, and forbid a selected edge whose endpoints remain connected when that occurrence alone is removed. Connectivity after removal uses the same partition test with a distinguished occurrence. For a component to supply a row, all its columns must be annihilated by λ. Guess zero or one component index in {1,…,d} at each vertex (meaning either the zero label or one of the d indices), constant on connected components. Require each positive index to occur and give a connected class, and all its columns to have zero scaled sum. For each zero-index component require at least one column of nonzero scaled sum. The latter can be checked by excluding a nonempty union of zero-index components with no such column. Output λ times the designated coordinate unit, or zero. These labels give exactly a basis of the annihilator: the tree fixes all values from one starting value, and a nonzero extra sum kills that freedom. The labels can be cleared to integers by a fixed common factor.

On accepted shapes use the selected tree plus any one nonzero-sum extra column per zero-index component to get a basis of span F. The denominator calculation applies to this particular basis even on extra shapes, since the finite potential labels are explicitly checked. Thus the residue test (2) with the common L₁, enlarged if needed, remains valid. The rest of the pumping argument is unchanged.

## 7. A dichotomy for every parse on long near-constant inputs

Fix G inside Q. For each m choose Dₘ divisible by all nonzero absolute minors of [P,c] over all shapes on m gaps, including the column of bases. If x=c+Pu is coordinatewise divisible by Dₘ then c belongs to span P. Otherwise P and c increase rank by one upon adjoining c. Select independent columns of P spanning it and a nonzero square minor after appending c. Replacing c by x leaves this determinant unchanged, hence divisible by Dₘ. To rule out equality take Dₘ **strictly larger** than all these absolute minors as well (for example twice their least common multiple). This proves c∈span P. Then x∈span P, and clearing a nonsingular minor of P gives an integral representation of x. Subtract the actual u to obtain a signed representation of c, hence signed zero.

Take x=Dₘ(N 1+z) with z from any fixed finite integral box for that m. For all sufficiently large N every shape occurring admits some sublist F of P with Fy=1 strictly positively. Indeed there are finitely many possible matrices for fixed m, their finitely generated cones are closed, and x/(DₘN)−c/(DₘN) tends to 1. Discard zero coefficients in any conical representation of 1. One may insist that F uses only columns occurring at order N in the given decomposition: choose a sufficiently small fixed positive threshold on multiplicity divided by DₘN. The discarded contributions are bounded by that threshold times the sum of column norms, and all cones missing 1 have positive distance from it. The retained cone thus contains 1, though a further deletion of zero coefficients may be needed. One may take F maximal by union of feasible supports and averaging.

For any d₀ and B, once m is sufficiently large, every such F in every parse satisfies at least one alternative:

* It loses more than d₀ independent directions, meaning m−rank F>d₀.
* It contains a simple path whose transported ratio has numerator or denominator greater than B in lowest terms.

Otherwise §§1–6 give a bound on m. Equivalently, on any sequence escaping both fixed length cutoffs, the maximum of codimension and maximal path height tends to infinity. In the equal-growth case the first alternative alone is necessary. For arbitrary growth, escaping by the second alternative requires unboundedly many unequal paired columns along one simple path as B increases, since all single-column ratios come from a fixed finite set.

This applies even to x with just one coordinate Dₘ larger than the rest, a primitive word for m≥2. It also applies when m is prime or a power of two: the many-prime contradiction occurs in a **different** shape produced by the fixed grammar. A proof based only on the number of prime divisors of the input would miss this conclusion.

## 8. Gap

Both alternatives remain possible. A sequence of independent paired comparisons can lose linear rank. A chain of unequal comparisons can have exponential height. The claim concerns a sublist admitting strictly positive constant leading lengths, not every sublist whose span contains an equal-halves vector. In particular the rank-one loss for the full active span on a generic near-square cannot be transferred to the constant leading face without proof. Even if the constant vector belongs to that span, it can lie on a boundary where many columns must be deleted.

**[computational]** [check_periodic_pump.py](../scripts/check_periodic_pump.py) checks 27,234 triples of nonzero ternary rows with zero prime-orbit sums, prime exponent and coprime translation through length ten. Every difference support contains an orbit collision. It also checks 20,736 signed-to-nonnegative lifts on weighted four-cycles. Neither check verifies the grammar encoding.
