# A linear number of independent comparisons at the middle scale, or unbounded ratios

**[written proof, unaudited]** We strengthen [periodic-pump.md](periodic-pump.md) using only finite-state tests before applying Parikh's theorem. For arbitrary grammars inside Q, a bound on accumulated ratios now forces **linear** rank loss, and we transfer that loss to actual parse multiplicities. We use P for the independently reassignable columns of a protected decomposition, without optional detours.

## 1. Linear bound for an exact leading face

Fix a binary CNF grammar G inside Q and a height bound B. Suppose a shape c+Pu has a sublist F admitting strictly positive weights with Fy=1, with all simple path heights of F at most B. Suppose also that

* P has full row rank and has a column basis with all simple path heights at most B,
* c+Pz=0 for some signed integral z.

Then there is α>0 depending only on G,B such that

    m−rank F ≥ αm

for m≥2. It suffices to assert this for all sufficiently large m. The restriction m≥2 excludes a word with no possible prime exponent.

**Proof.** We first give a finite-state relaxation containing these shapes. Require the finite-grid positive feasibility test of periodic-pump.md §6 on F. Use the same spanning forest test with finite nonzero λ potentials on F, but do not assign row indices yet. In each component, check whether there is an extra column with nonzero λ-scaled sum. Mark exactly one representative vertex in each component having no such column and none in the others. The tests are finite: a component missing a required mark can be witnessed by a nonempty union of components with neither mark nor nonzero sum. Two marks in one component, or a mark and a nonzero sum in one component, can be witnessed by distinguished sites and the connectivity test of §6. The number of marks is exactly d=m−rank F because λ propagates the only possible kernel direction on its tree.

For P require a basis certificate using the same forest and potential test, with a nonzero-sum extra column in **every** component. This is possible under the hypothesis by taking a spanning tree from each component of the stated basis. Indeed a full row rank basis has exactly as many columns as vertices in every component and contains a spanning tree and one extra column there. The test only needs these selected columns, not a path bound on the others. By the denominator argument of periodic-pump.md §6 there is a uniform L for this certificate such that all vectors divisible by L have integral preimages by P. Check c+Pu=0 modulo L by a local choice of residues. This is equivalent to signed zero because any remaining multiple of L can be cancelled integrally. These tests are finite and accept every shape under consideration.

Every accepted shape really has signed zero and the required positive leading weights. It also has the finite labels certifying the F rows and the finite-grid property, even if some untested path has larger height. For any **fixed** mark count d, lengths are bounded: give each of those d marked components a different row index, propagate the finite λ labels, and apply §§2,4,5 of periodic-pump.md. This works directly with zero auxiliary weights, since signed zero is already certified. No global integer filter is needed.

Now project the finite tree language to one letter per vertex, recording whether it is marked. As before the inorder output is context-free. The set of pairs (m,d) is semilinear by Parikh's theorem. No linear component can have a period with strictly positive first entry and zero second entry, since that would give unbounded lengths at one fixed d. The minimum positive ratio of second to first entry of periods with positive first entry gives d≥α₀m−C, with finitely many bases absorbed into C. If all lengths are bounded the asymptotic statement is immediate. Otherwise decrease the slope to obtain the assertion for large m. For the finitely many remaining m≥2, d=0 is impossible by periodic-pump.md §2, so the slope may be decreased again.

## 2. Transfer to actual parses

Take m=2n, a generic positive integral n-vector q as in [parse-inequality.md](parse-inequality.md), and a bounded integral perturbation z with unequal halves. Use

    x = D (N² 1 + N(q,q) + z).

Use the divisibility choice from periodic-pump.md §7 and clear the right inverses of all column subsets as in parse-inequality.md. D is fixed before N. The word is primitive for large N, since a period would preserve q and the half-turn fails. All estimates on N below may depend on m,q,D and the perturbation box. The coefficient α above does not.

In any parse write x=c+Pu and let F be the set of all columns of P that can occur with positive coefficient in some nonnegative representation of 1. There is such a representation by finite closed-cone distance as in periodic-pump.md §7. Averaging gives positive weights simultaneously on F.

Every multiplier outside F is O(N). Indeed for each excluded column there is a linear form l nonnegative on P, zero on 1, strictly positive on that column. To see it, describe the finitely generated cone by finitely many homogeneous inequalities (include both signs of equations). If none tight at 1 were positive on the column, one could subtract a sufficiently small positive multiple of that column and stay in the cone, contradicting exclusion. Now l·(x−c)=O(N) and all costs are nonnegative. The choices range over finite sets at fixed m.

Let M consist of columns whose actual multipliers are at least ηN. Choose η>0 sufficiently small. First 1 lies in span M by normalizing by DN² and using finite distances between 1 and candidate spans missing it. Subtract DN² 1 within that span, then divide by DN. The discarded part has norm bounded by η times a fixed sum of norms divided by D. The remaining residual and perturbation errors tend to zero. Choose η small compared with the distance of (q,q) from spans not containing the equal-halves space W. Thus W ⊆ span M.

The rank of M is m−1. Full rank would permit the bounded integral adjustment subtracting Dz on M, making an accepted square. Two deficient components would have to contain antipodes by W containment and would cross. Finally P itself has full rank: the signed-zero property implies x belongs to span P. If this were span M then Dz would also belong to span M, again permitting the square adjustment. All changes used here are at the actual protected interfaces.

Consequently, if F has bounded path heights and P has the bounded-height basis of §1, then

    dim ((span M + span F) / span F) ≥ αm − 1.

Choose independent representatives from M outside F. These are **at least αm−1 actual distinct columns of multiplicity Θ(N)** in one parse, independent modulo the entire leading face. They may be unary progressions or two-sided comparisons. They are necessary in every such parse, regardless of ambiguity.

In particular for each fixed B there is an α(G,B)>0 such that every parse on these inputs either contains a simple path of height greater than B in P or has the stated linear number of intermediate multiplicities. In the first alternative the path need not have all its multipliers at the leading scale. If all paired columns have equal entries, only the linear alternative is possible. The middle scale here arises even with a single changed gap in z, and even for marker counts with only one prime factor.

## 3. Missing step

A finite grammar can repeat a local comparison linearly often. The theorem does not bound how many such independent middle-scale columns can coexist. It also does not exclude long paths with unbounded rational ratios. Both would need control to derive a contradiction by this route.
