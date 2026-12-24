# Contracting paths may skip gaps and reverse their circular direction

**[written proof, unaudited]** We replace the leaf hypothesis of [two-flank-contraction.md](two-flank-contraction.md) by a condition on an arbitrary family of paths in the whole comparison graph. This includes nested comparisons that jump from one side of the tree to the other at every step. A gradual change of the leading weights allows ratios arbitrarily close to one for a fixed grammar.

## 1. Statement

Use P, M, F, y and the signed solution of [contracting-spine.md §1](contracting-spine.md) on the divisible near-squares. Orient any paired column of P from its larger entry u to its smaller entry v, writing d=u/v>1. A selected family consists of vertex-disjoint directed simple paths of such columns, including isolated vertices to cover all m gaps. Columns need not be large in the original derivation.

Fix B≥0. On each path and for each prime r≤K require a choice of sign such that the signed sum of the r-adic valuations of d on every contiguous subpath is at least −B. Here K bounds the column entries. Signs may vary between paths. In particular **any paths using integer d≥2 qualify**, with B=0.

There is β(G,B)>0 such that every qualifying family has at least βm paths for sufficiently large m. Equivalently it selects at most (1−β)m columns. The conclusion applies to all shapes satisfying the cited hypotheses. It is independent of the marker tree, the direction of each jump around the gap circle and the sizes of the intervals skipped.

## 2. Finding a repeatable piece of the path family

Mark one introducing node per path endpoint, including isolated vertices. Work inside an unmarked part as in [local-rank-pump.md §2](local-rank-pump.md). We will bound its height. On a descending chain of cuts whose intervening contexts stay in the part use the following finite records.

* Keep the grammar interface, the residues of the two internal signed partial totals modulo L from contracting-spine §8, and the two internal positive partial totals in bins of width η chosen below.
* At each boundary gap keep the subset of its incoming and outgoing selected incidences assigned inside the subtree. Keep also the total incidences there in the original graph, and whether the two boundary vertices are connected by selected edges inside. An absent boundary has no incidences.
* Record for each boundary whether it is one of the at most four ports of the unmarked part, and if so which one.

A sufficiently long chain gives equal cuts with the same size precautions as in two-flank-contraction §2. Write U for the upper cut and H for the lower. The context adds l>0 markers, split into left and right flanks of lengths a,b with l=a+b<n. A boundary either moves or is stationary. A moving boundary at either cut is not a port, by equality of the port labels. It therefore has both an incoming and an outgoing incidence, as does each internal vertex. A stationary boundary has no selected incidence in the context by equality of its two incidence records.

Consider only the selected edges assigned in the context. A moving boundary at U has the recorded inside incidences, and the corresponding boundary at H has their complement. All internal vertices have degree two. Thus each moving side contributes either two degree-one vertices, or a degree-zero and a degree-two vertex. The context has at least one selected edge, since a moving side contributes two incidences in total. The graph is acyclic. Consequently there are one or two paths with edges.

* With one path it connects the two ends of the same moving side. It visits all other positive-degree vertices, possibly sweeping back and forth between the flanks.
* With two paths both sides move. Joining the two U boundaries and separately the two H boundaries would make the U boundaries connected inside U. The recorded connectivity would then join the H boundaries inside H too, making a cycle with the context path there. The crossed matching is impossible by noncrossing. Hence each path joins the ends of its own flank. Neither path can visit a vertex strictly between the ends of the other flank, by separation by the other path. Both therefore visit their whole flank in order. Indeed a path starting at the first vertex and ending at the last of a linear interval cannot skip a vertex on its first step and later visit it without crossing on the return toward the last. Iterate on the suffix.

Inserting s copies at H thus extends one or two directed paths in series. Every new vertex strictly between the endpoints of an inserted flank has one incoming and one outgoing edge. The possible degree-two boundary on the nonconnecting side of a single path is visited once at each join. No cyclic component has been introduced. For a single moving side the sole path visits that flank in order.

## 3. Positive extension by varying the weights gradually

Use h=m+sl, prime p and t=h/p with the choices of two-flank-contraction §2. For fixed original tree and p, let s grow in the required progression. The start and end gaps of all nonempty insertions, called seams here, are distinct modulo t. Their other orbit positions all lie deep inside the insertions, beyond any fixed number of copies from either end. Indeed near each end of an inserted flank the only other nearby seam modulo t lies across a retained interval, in the opposite direction. This holds also for a single insertion.

Let ρ=max(v/u)<1 over allowed contractions, using any fixed upper bound below one. Set

    c=(1−ρ)/20,    τ₀=c/100,    η=τ₀ c/(10(K+1)).

Take rational constants. Number the new copies 1 through s in nesting order. Give copy i the number

    τᵢ=min(1/2, τ₀(1+c)^min(i−1,s−i)).

Keep the original leading weights on retained columns. On each extra copy use 1−τᵢ times its original leading weights. Drop all new terms touching a stationary gap. The total originally contributed there by the context is at most η by the matching partial totals. At another site this deletion costs at most Kη per copy. The stationary gap is unchanged.

At every interior site of the insertions, let R be the residual needed for total one. For **each** incident copy i,

    (1−2c)τᵢ ≤ R ≤ (1+2c)τᵢ.                                  (1)

At a site internal to a copy this follows directly. At a join the two original contributions sum to one within η, since the partial totals at the matching boundaries differ by at most η. Their scaling parameters differ by a factor at most 1+c. The error from the sum and deletion is at most (2K+1)η in addition to the relative change, which proves (1). At a seam the current total differs from one by at most τ₀+(K+1)η≤2τ₀ by the same calculation with one retained piece.

Change the target at each seam and its whole orbit by a parameter in [−5τ₀,5τ₀]. Interior sites affected by this change have τᵢ=1/2 on all incident copies. Thus at every interior site the new residual R' lies between (1−3c)τᵢ and (1+3c)τᵢ for each incident copy.

Solve along the new directed paths. At a seam with a selected outgoing edge in the insertion prescribe extra contribution cτ₀ on its source end, independent of incoming contributions. At each interior site assign to its outgoing edge the amount R' minus the extra incoming contribution, measured at the source. It is strictly positive and at most (1+3c)τᵢ for each incident copy i. Indeed the incoming amount from an edge in copy i is at most ρ(1+3c)τᵢ, and ρ(1+3c)<1−3c. The amount sent along an edge means adding that amount divided by its source entry to its coefficient. A seam visited internally by a path just resets the outgoing prescription.

Now set the new parameter at each seam equal to its computed total minus one. Its absolute value is at most

    2τ₀ + ρ(1+3c)τ₀ + cτ₀ < 5τ₀.

This affine map of the box into itself has a fixed point by Brouwer, and a rational one by rational linear feasibility. At this point the positive support includes every new selected edge, and its image has period t. This argument needs contraction only in the directed path order. There is no separation requirement on consecutive modified sites in that order.

## 4. Recurrence, including a path crossing between flanks

For each path through one context copy write A for the product of −d along it in the directed order. Thus |A|>1. On a flank of positive length a use multiplier R=A if advancing one copy in circular order follows that path's copy order, and R=1/A otherwise. When there is one path visiting both flanks, the two multipliers are reciprocal. With two paths use the path belonging to that flank.

Write R=C/D reduced, D>0. For a row g annihilating the new selected edges over the rationals or ℚ/ℤ, w=Lg satisfies

    D w_{i+a} = C wᵢ

throughout the repeated flank except in a bounded end region. Indeed any two corresponding interior positions one copy apart are separated in directed order by exactly a cyclic rotation of the path through one copy. At a join visited as a degree-two vertex on the other flank, use the same choice of its incident copy throughout. The rotation still consists of a suffix and a prefix of one directed subpath of the original family. The denominator proof of contracting-spine §8 therefore applies, reversing the displayed equality for backward copy order. It uses no valuation assumption across unrelated paths.

For orbit-sum-zero rows the product of the one or two shift factors D S^a−C kills w globally by two-flank-contraction §4. In particular over the rationals the row is zero. For g in ℚ/ℤ annihilating all enlarged P columns with zero orbit sums, suppose w≠0. The same argument there gives a nonzero row over a field of arbitrarily large prime order q satisfying **each** shift relation globally. More precisely choose any finite lower bound on q before taking p sufficiently large, then choose s large. A fixed p excludes all q up to that bound. The shift-polynomial argument applies unchanged to reciprocals since the factors are primitive and |C|≠D.

If one path visits both nonempty flanks, the two shift relations raised to the opposite flank lengths imply A^(a+b)=1 in this field. Exclude primes dividing the numerator or denominator of A or of A^(a+b)−1. This is a contradiction even without using the original normal.

In all other cases each flank is traversed consecutively by its own path. The row has no zero entries by the shift relations and propagation on a whole flank. Apply two-flank-contraction §5 for two insertions, or contracting-spine §5 for one. The proof uses only nonzero rational multipliers of absolute value different from one, with their numerator and denominator primes and the primes killing R^m−1 excluded. It permits opposite orientations on the two paths. This again contradicts the prime choice.

Thus Lg=0. The copied signed assignment has residual divisible by L at every gap. Apply the integral character argument of contracting-spine §6 and the positive extension of §3 to obtain an accepted power. This proves that the equal cuts cannot occur.

## 5. Counting

In a part with a hole apply the chain bound first along the spine to the hole and separately in each hanging subtree. With no hole use any descending path. A stationary missing gap simply has all its partial totals zero. As in two-flank-contraction §6 the binary tree then has size O(number of marked nodes + 1), which proves the linear path-count bound.

**Scope.** The conclusion concerns disjoint directed paths. A collection can still use many comparisons by branching, by changing which end has the larger coefficient along the path, or by using equal comparisons. A long increasing path in an arbitrary graph need not be an interval of marker leaves. The proof treats such paths jointly but does not force any individual path to have bounded length.

**[computational]** [check_turning_paths.py](../scripts/check_turning_paths.py) checks 21 two-path and 120 single turning configurations with up to nine sites, plus 2,560 rational taper inequalities. It does not check the infinite argument.
