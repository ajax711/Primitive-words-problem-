# A single inequality for all repetitions available in a near-square parse

**[written proof]** Let G be any binary CNF grammar with L(G) contained in Q. We use the geometry of [the finite-ambiguity proof](../../../finitely-ambiguous/PROOF.md) §§4–5. There the half-spaces describe independent linear pieces. Here the object is the **whole parse**, including possible detours through grammar variables absent from its chosen paths. We show that its coarse record of reachable cycles determines a unique oriented inequality. In particular different linear pieces sharing this record cannot use different inequalities. There is no ambiguity hypothesis.

## 1. Statement

Use 2n markers, with gap vector x in the word ∏ᵢ ab^{xᵢ}. Put W={(q,q)} and call f antisymmetric if fᵢ₊ₙ=−fᵢ. For each n≥2 there is a modulus D>0 and a finite union of proper rational hyperplanes to avoid in choosing a positive integer vector q of length n. One may choose distinct coordinates with ratio of largest to smallest arbitrarily close to one. For each such q and fixed integer bound B≥1 consider
```
              x = D (N(q,q) + z),        z ∈ ℤ^{2n},  ||z||∞ ≤ B.
```
Take N sufficiently large depending on q,B. Every difference between halves is tested, since z can have either sign. A vector here with unequal halves gives a primitive word for large N: a proper cyclic period of the marker list must preserve the distinct leading labels, so the only candidate proper divisor is n.

For each parse form the finite set P of available increments in §2. Its directions have one or two positive entries. It records no multiplicities or actual gap lengths. Then:

1. The cone of antisymmetric f satisfying f·p≥0 for every p∈P is **exactly one ray**, including zero. Normalize its generator f to primitive integral coordinates. Then f·z>0.
2. Every actual repeatable b-only context preserving the empty leading gap at a marker-bearing node satisfies the same inequality. In particular a chain between gaps i,j with fᵢ<0<fⱼ allows no loop with flank lengths u,v satisfying |fᵢ|u>fⱼv. If the opposite endpoint has nonpositive weight, no such loop can increase gap i at all. The restrictions include detours around cycles that the parse did not use.
3. For the same q,N every z' in the box with f·z'>0 has a parse with exactly the same P, the same marker tree and the same chain endpoints. The opposite closed half-space has none with that P. Thus on this box membership for a realized P is exactly one strict inequality.
4. If two realized records satisfy P⊆P', their oriented inequalities coincide, even for different generic q. In particular records for opposite defects z and −z cannot be comparable.

The bound B is arbitrary but fixed before the threshold for N. The dimension 2n, D and the list of excluded hyperplanes are fixed before B.

## 2. Recording cycles without recording their uses

As in [graph-diversity.md](graph-diversity.md) §1 keep the a leaves and their ancestors. There are at most 4n−1 chains of one-child steps, including empty chains. A chain covering markers i+1 through j adds b's to gaps i,j. At i=0 disallow all left attachments, so no leading b's occur. Each step is an edge between grammar variables, with a choice of side and a sibling deriving only b's. Use the directed graph of all such edges, with the indicated restriction when i=0. By unary regularity fix for each edge a finite decomposition of its possible positive lengths into singletons and progressions ℓ+dℕ, d>0. Split the edge into these types. Use the least length as its base. Fix a type consistent with each actual step.

For each chain record the strongly connected components visited by its walk and which progression types occur on steps between different components. Form P by taking the union over chains of the following columns placed on their respective gaps:

* the base totals of every simple directed cycle in any visited component,
* the singleton increment d on the specified side of every progression edge internal to a visited component,
* that same increment for each recorded progression type between components.

All columns on two vertices are noncrossing by laminarity of marker intervals. P can include a cycle not traversed, or a progression on an untraversed edge. Such a column need not be insertable alone. We treat that distinction in §4.

We also need an exact smaller representation of the actual parse. On each walk protect the first visit to every visited vertex and one occurrence of every used edge type (protect both its endpoints and the step). On each stretch between protected occurrences erase simple cycles until a simple path remains. Keep protected steps intact. The residual walk is bounded in size in terms of G since the numbers of protected occurrences and vertices are bounded. All sites needed to reinstall any erased cycle are still visited. Use base lengths on the residual walk. Every erased cycle contributes its base column. Pool all excess progression units by edge type, including those from erased steps, on the protected occurrence of that type. Thus
```
                      x = b + Σ_{p∈S} uₚ p,      S ⊆ P.
```
Here b ranges over a finite set for fixed n, S lists erased cycle types and used progression increments with duplicates merged, and uₚ are nonnegative integers. **Every** nonnegative reassignment is legal with exactly the same P. The residual walk retains every visited vertex and used type. Erased simple cycles can be inserted at their retained starting vertices with base lengths. For duplicate columns one may use any one of their retained realizations. This construction keeps chain endpoints and the entire branching tree fixed.

## 3. Large directions leave at most one equation

For fixed n the universe of columns is finite. Avoid in W the spans of all column subsets whose spans do not contain W, meaning avoid their intersections with W by excluding a containing proper hyperplane for each. Also exclude ties in q. The rational choices claimed in §1 follow by density and scaling.

Call a column active if uₚ≥ηDN, for some sufficiently small η>0 depending on q and the finite universe. Let F be the active set. Then W⊆span F for large N. Indeed (q,q) has a positive distance to each of the finitely many spans not containing W. In x/(DN) the inactive contribution is bounded by η times the sum of column norms, and the residual and perturbation terms tend to zero. Choose η to make that bound smaller than half the minimum distance.

The rank is at least 2n−1 by Lemma 4.2 of the finite-ambiguity proof. For completeness, draw edges for paired columns and loops for singleton columns of F. A connected component loses at most one dimension by its spanning tree equations. In a deficient component a nonzero left null vector is nonzero everywhere on the component. Extended by zero it is antisymmetric because W⊆span F. Thus the component contains the antipode of every one of its vertices. Two such disjoint connected components would cross.

All lattice choices below can be made before q,B. For every possible F fix a rational linear right inverse on its span using independent columns. Choose L clearing their denominators. Every vector in span F with coordinates divisible by L has integral preimages bounded by a fixed constant times its norm. Take D divisible by L. If F has full rank, change the active multiplicities to subtract Dz and produce a square. This costs boundedly many units for fixed D,B, impossible by soundness. Thus the rank is 2n−1. Take a primitive integral normal f to span F. There are only finitely many candidates up to sign. If f·z=0 the same correction works. Orient f by f·z>0.

## 4. Unused cycles must respect the same sign

For each possible visited component and starting vertex in it, if some recorded internal column has negative f-value, there is a closed walk at that vertex with negative f-value. Travel to the offending cycle, repeat it, and return. For an offending internal progression edge travel to it, use a sufficiently large length, then return. These walks use only b-yielding siblings. For a negative recorded progression between components simply add a single progression unit on its protected occurrence. In all cases there is a fixed realizable vector v with f·v<0, addable any number of times independently of active reassignments. Choose witnesses in advance for the finitely many normals, placements, components and vertices.

Require D divisible by L |f·v| for all these witnesses. Add v exactly D(f·z)/|f·v| times. The new displacement from D N(q,q) lies in span F and is divisible coordinatewise by L. Cancel it with the active columns as before. All costs depend on the fixed data and B, not N. The resulting square proves that no negative column is possible. Any closed b-only walk at an actual chain vertex decomposes into simple cycles and internal progression units, proving the loop restriction. At the initial boundary this concerns walks preserving the empty leading gap.

For uniqueness, choose the two primitive normals of every possible rank-(2n−1) active set, as well as a finite generating set of the cone of antisymmetric nonnegative-on-P forms for each possible P (include both signs of lineality generators). Rational polyhedral cones admit such finite sets. For any one of these cone generators g,
```
                  0 ≤ Σ uₚ (g·p) = D g·z − g·b.
```
The right side stays bounded as N grows. Since the choices are finite, every such g annihilates every active column for sufficiently large N. Thus g is proportional to f. Some p in S has f·p>0, since D f·z ≥ D and we require D>max |f·b| over the finite possible normals and bases. Hence the cone contains f and cannot contain −f. This also proves the inclusion assertion of §1 by reversing inclusion of the dual cones.

## 5. Realizing every positive displacement

Choose p₀ in S with a₀=f·p₀>0. For every other column with aₚ=f·p>0 reduce its multiplier modulo L a₀. Keep all zero-value columns unchanged. Let rₚ be the resulting residues for positive columns other than p₀. To reach z' set the new p₀ multiplier to
```
           (D f·z' − f·b − Σ rₚ aₚ) / a₀.
```
This differs from the original multiplier by a multiple of L if D is divisible by L a₀. Require also D larger than |f·b|+Σ L a₀ aₚ, uniformly over the finite possibilities. Then the multiplier is positive whenever f·z'>0. Every alteration is divisible by L. All positive-value multipliers before and after the change are bounded in terms of B,D and the finite data, by nonnegativity and the displayed identity in §4 with g=f. Thus none is active for large N.

The remaining error relative to D(N(q,q)+z') is bounded, lies in span F and is divisible coordinatewise by L. Correct it by the active columns. Section 2 realizes the resulting nonnegative multipliers with the same P. The sign necessity already proved applies to any parse with that P. All requirements on D are finite divisibilities and lower bounds fixed before taking N large.

## 6. A path of actual extremal loops between the two defects

Take z=eᵢ. Then fᵢ>0 and its antipodal coefficient is negative. The deficient component of F is exactly the support of f, by the tree equations. It contains both positions. Join them by a simple path in this component. Each path edge is an active two-sided column, and the signs alternate along the path. In particular its length is odd. The path may pass through other positions.

**Every edge on this path is witnessed by linearly many actual bounded loops of extremal slope in the original parse.** Here linear means in N with the remaining data fixed. To see this, each active two-sided column came from at least ηDN erased cycles counted with multiplicity. There are boundedly many chains, so one chain on those endpoints has linearly many steps. On that chain the total signed contribution of the original walk is bounded above independently of N: all other chains are bounded below by the signed weights of their bounded residual walks, and the total is D f·z. This reasoning applies separately to every chain.

Group the original steps in disjoint consecutive batches of h steps, where h is the number of grammar variables. Each full batch contains a contiguous simple cycle. These are actual ancestor paths with their original siblings. Their signed contributions are nonnegative integers by §4. Removing all chosen cycles leaves a walk whose signed contribution is bounded below, since all its cycles are nonnegative, progression increments on retained steps are nonnegative, and a simple path has bounded base weight. Thus only boundedly many chosen cycles have positive value. All remaining ones have value zero. Since both endpoint weights are nonzero and opposite, each such cycle increases both gaps and realizes equality in the slope bound. A progression on the negative side is impossible by §4, and on the positive side a nonzero excess would make the cycle strictly positive. Thus their lengths are bounded by h times the maximal base length, independently of n. Their ratio is extreme even among walks through unused vertices of the same strongly connected component. Indeed a better ratio there would give a negative detour.

Moreover **every pure b-subtree in the negative defect gap has bounded yield**, independently of n. It lies in a sibling of a one-child step, and any unbounded progression type on that side would give a negative singleton column. The chosen type is therefore a singleton with length bounded by the fixed unary decomposition. This holds even on chains outside the connecting path.

The path conclusion localizes the constraint in the surrounding derivation. A long negative gap cannot be supplied by an independent unary subtree while a comparison is made elsewhere. The argument does not say the two antipodes are joined by a single loop.

### Why a direct edge is too much to ask

For four markers take the gap vectors
```
                   (u+t, u+v, w, w+v),       u,v,w,t ≥ 1.
```
The functional (1,−1,−1,1) evaluates to t, excluding every power because any proper root divides the four markers into equal halves. A grammar can concatenate a b^t, the matched segment b^u a b^u, and the wrapped segment b^v (a b^w a b^w) b^v. Use separate variables for each recursion and fresh auxiliaries for binarization. The only two-sided b-loop pairs are 1–2, 2–4 and 4–3. For any q₂>q₁ choose u=w=DNq₁, v=DN(q₂−q₁), t=D. This is precisely the one-defect input at position 1, yet the path to 3 needs three edges. The outer and inner comparisons cooperate to protect the word.

**[computational]** For all 10,000 choices of u,v,w,t from 1 through 10, the binary word passed the test that it does not occur inside its doubled word with the first and last letters removed. This checks the example only.

## 7. What remains

If L(G)=Q, the realized records must cover every nonzero mismatch direction. The finite-ambiguity argument already treats overlap among half-spaces. The extra constraint here is that one sign governs the full set of available cycle detours on each parse. In particular a negatively weighted endpoint paired with a positive one forces every tight two-sided cycle there to have the maximum allowed ratio of negative-side to positive-side growth. A grammar can choose incomparable records for different mismatches. We do not yet have a contradiction between those choices and coverage at other marker counts.
