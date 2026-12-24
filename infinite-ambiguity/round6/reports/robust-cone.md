# A uniform box obstruction with no comparison-graph hypothesis

**[written proof, unaudited]** We replace all the path, degree and ratio hypotheses of [branching-contraction.md](branching-contraction.md) by a geometric question about the whole positive cone. There is an arithmetic alternative. The argument works by recording approximate functions of two real variables at cuts, then absorbing the accumulated error inside a strict inequality.

## 1. Statement

Use any protected shape c+Pu of a fixed binary CNF grammar inside Q as in [periodic-pump.md](periodic-pump.md). Assume a signed integral solution c+Pz=0. At a subtree cut record the ordered pair of partial boundary totals of this signed solution, including the bases. Use zero for a missing gap. No rank or antisymmetry assumption is needed.

Fix 0<α≤1 and an integer H≥1. Suppose that outside a set E of gaps the cone of P allows independent changes of size α at the constant list. Precisely,

    1 + x ∈ cone(P)   whenever   x|E = 0 and ||x||∞ ≤ α.

For **any** set of at most H signed records, let e count the cuts outside that set. There is β(G,α,H)>0 such that for sufficiently large m

    |E| + e ≥ βm.

The set of records may depend on the parse. No bound on their magnitudes is needed. The box is a simultaneous requirement. A solution for one target need not agree in any coefficient with a solution for a different target.

In the divisible near-square application signed zero is automatic. In particular every parse either has many exceptional signed partial totals or its cone cannot contain the stated box even after fixing a small linear number of coordinates at one. This does not imply a rank bound. A cone can have a very narrow interior.

## 2. A local support inequality

Choose rational y≥0 with Py=1. For a set A of column occurrences let P_A denote the restriction to those columns, and write r_A=P_A y_A. For a real row g on gaps define

    C_A(g) = max g·(P_A u − r_A)
             over u≥0 with P_A u ≤ 2 coordinatewise.

The maximum exists because every column has a positive integer entry. This function is nonnegative, positively homogeneous, and changes by at most 2||Δg||₁ when its argument changes. For disjoint column lists C_{A∪B}≤C_A+C_B since a feasible vector restricts to feasible vectors. The box in §1 implies

    C_P(g) ≥ α ∑_{i outside E} |gᵢ|.

Consider an interval along a descending chain of cuts, meaning the tree context between its ends. A gap internal to it occurs nowhere else. If there are no E gaps internally, its column set A satisfies C_A(g)≥α||g||₁ on rows supported internally. This follows by restriction from the full shape. It will suffice to have this inequality with λ=α/2 after a possible deletion described next.

## 3. Long chains and a stationary gap

Mark the introducing nodes for E and the cuts having exceptional signed records. On any long chain with the context between its extremes free of marks we can take arbitrarily many cuts with both boundaries changing between consecutive chosen cuts, or arbitrarily many with one boundary fixed throughout. Indeed the two endpoint indices are monotone. If neither has a constant run of R cuts, sampling every R cuts makes both change. We may restrict the cuts to intervals of size at least four with complement of size at least four.

When both move use §2 directly on the entire chosen window. With one fixed gap h we will delete all columns touching h from the window for the real argument only. We claim there is still an arbitrarily long subwindow with the inequality

    C_A(g) ≥ λ||g||₁    for every internally supported g,             (1)

where A now excludes the deleted columns. For an absent h there is nothing to delete.

Indeed split the chain into disjoint consecutive contexts, allowing touching end cuts. If each fails (1), choose a witnessing internal row of norm one for each and add these rows. Their supports are disjoint. In the full maximization the portion on columns not touching h contributes at most the sum of the failing bounds, by restriction. The portion touching h contributes at most 3K, where K bounds column entries. Its total contribution off h before subtracting the baseline is at most 2K, and the baseline contributes at most K, since each pair has just one other endpoint. No column outside the contexts meets an internal support. Thus more than 6K/α failing windows contradict §2. Starting with that many long windows proves the claim.

In what follows take a window satisfying (1). Its moving boundaries number one or two. The stationary gap, if any, is ignored in the real functions below. Its original y totals are still recorded.

## 4. Functions at the cuts

For each candidate cut within this window let T be the portion below the cut down to the window's bottom, using only columns in A. Write x for values at its moving upper boundaries and set all bottom values to zero. Define

    Φ_T(x) = inf [ C_T(g) − λ ||g_internal||₁ ]

over all internal labels, where C_T uses the retained column occurrences of T. Take cuts strictly above the bottom with all moving upper boundaries distinct from the bottom ones. These functions are finite, positively homogeneous and 2-Lipschitz in the 1-norm. For the lower bound extend g by zero to the rest of the window, retaining x at the join. Inequality (1) and subadditivity show the objective is at least −2||x||₁, since the complementary piece sees only x. The zero internal choice gives the upper bound 2||x||₁. If the upper cut is the window top, omit it from the candidate cuts so the extension has zero outside values. The Lipschitz bound follows by varying x at fixed internal labels and taking infima.

For any η>0 there are finitely many classes of these functions such that members in a class differ by at most η||x||₁. Sample a sufficiently fine finite net of the unit 1-sphere and round the sampled values to a sufficiently fine grid. The bounds above justify this test even if the infimum is not achieved. This is pigeonholing actual cuts, with no assertion that a grammar computes the functions.

Pick equal records at an upper and lower cut, including interface, signed totals, function class with η=λ/2, and both original y partial totals in bins of width δ, where δ<λ/(100(K+2)). Let D be the context between them with the retained columns. Write Φ and Ψ for the upper and lower functions. For any row on D with moving outside values x and moving inside values w,

    C_D(g) ≥ λ(||g_internal||₁+||w||₁) + Φ(x) − Ψ(w).                (2)

To see this, glue to an arbitrarily near optimal labeling below the lower cut and use subadditivity. The lower moving sites become internal. No stationary coordinate is charged. Thus we can replace Ψ(w) by Φ(w) in (2) at the cost of at most (λ/2)||w||₁.

## 5. Controlling all orbit-zero rows after insertion

Insert s copies of D immediately above the lower cut. The signed solution copies exactly, using **all** columns, by equality of the signed totals. Let l>0 be the increment length. Take a prime p>l and arbitrarily large s with t=(m+sl)/p integral. Let V be the space of lists of period t. Consider real rows g with zero sums on these orbits, i.e. g perpendicular to V.

Let x₀,…,x_s be the ordered moving boundary labels between copies, and write C for the sum of the s individual support functions on these copies at g. For any 0≤i<j≤s, summing (2) on copies i+1 through j gives

    (λ/2) ||g strictly inside this run||₁
        ≤ C + 2(||xᵢ||₁+||xⱼ||₁).                                  (3)

Here the run includes both repeated flanks when present. Its strict interior includes all intermediate moving joins. The bound uses telescoping, nonnegativity of the other support functions and the size bound on Φ.

For any fixed integer R, remove the first and last R copies and treat the original retained sites and all removed positions including the exposed boundaries as a set Z. For s sufficiently large, reduction modulo t is injective on Z. With one flank this set lies in one fixed-length circular interval. With two flanks of per-copy lengths a,b it lies in two fixed-length neighborhoods separated by sa plus a fixed offset. The ratio sa/t tends to pa/l, a noninteger since 0<a<l and p>l. This proves injectivity as in [two-flank-contraction.md §2](two-flank-contraction.md).

Consequently ||g|Z||₁≤||g outside Z||₁ by zero orbit sums. For each k=1,…,R apply (3) with i=k,j=s−k. The strict interior includes every site outside Z, whose mass is at least half the total. The moving boundary sites in these R inequalities are all distinct. Averaging gives

    (λ/4)||g||₁ ≤ C + (2/R)||g||₁.

Choose R≥16/λ. Thus C≥(λ/8)||g||₁. No estimate on path products or arithmetic denominators enters this argument.

## 6. From a support bound to an accepted power

Keep the original y weights on retained occurrences. Use the same weights on every extra copy except for the deleted stationary columns, which initially have zero weight there. The resulting gap vector r differs from 1 by at most (1+2K)δ in maximum norm. Indeed a join has a mismatch of at most δ by the recorded partial totals. In the stationary case the original contribution of D to h is at most δ by subtraction of nested totals, so dropping those terms changes other contributions by at most Kδ per incident copy. The stationary gap itself is unchanged.

Permit the extra copies independently to use any nonnegative coefficients on the retained local columns with local totals at most two, keeping the exterior frozen. The support function of the possible changes from r is exactly C. The bound in §5 implies that the resulting convex compact set of gap vectors projects onto a neighborhood of zero in the quotient by V. In detail for each nonzero g perpendicular to V its maximum evaluation is

    g·r + C ≥ (λ/8 − (1+2K)δ)||g||₁ > 0,

since g·1=0. Separation in the quotient proves the claim.

The projected cone of all enlarged columns is therefore the whole quotient. One can give every column strictly positive rational weight and attain V. Start with one on each column and represent the negative of its projection by a nonnegative rational combination using rational linear feasibility. Clear denominators. Adding enough copies of this positive integer assignment to the copied signed zero solution yields an accepted p-th power. This contradiction proves that the chains in §3 are bounded.

Finally the marked-node decomposition of [local-rank-pump.md §6](local-rank-pump.md) has O(|E|+e+1) parts. Apply the chain bound on the spine to a hole and separately in each hanging subtree. Binary branching gives bounded size for each part, proving §1.

## 7. A local form and its limitation

The same proof excludes a long chain contained in a single part on which the inequality in §2 holds for internal rows, provided signed cut records come from a fixed-size set. The stationary argument uses only those internal tests and the total available at h. Thus for bounded signed records, every sufficiently large part admits a nonzero internal row g with C_P(g)<α||g||₁. Here the local maximization may be larger than the global one, which preserves the strict inequality in the asserted direction.

**Remaining gap.** The signed records need not be bounded in number, and the failure of a fixed-radius box can reflect a very small margin at an interior point. Neither alternative alone contradicts coverage of all primitive words. The proof does not decide the conjecture.

**[computational]** [check_robust_cone.py](../scripts/check_robust_cone.py) uses SciPy for 100 capacity splits and 25 cut inequalities with a dualized inner linear program. It also checks 80 orbit neighborhoods. Floating-point checks provide examples only.
