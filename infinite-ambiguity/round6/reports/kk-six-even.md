# Restrictions at six prime factors, including even counts

**[Written proof, partial]** Suppose a squarefree product n of six primes has a failing primitive flag with positive constant leading row. Write d for the least period of its full comparison signs as in [kk210.md](kk210.md). Then only the following remain possible:

* d=2,
* d has two prime divisors and d≠6,
* d is even with three prime divisors.

Here [kk-five.md](kk-five.md) supplies the proper-divisor hypothesis for the leading-row reduction. The odd-count theorem [kk-six-odd.md](kk-six-odd.md) already excludes n odd. The result below concerns the unresolved even counts. Use the same projection tests, edge coefficients and witnesses as in the odd-count proof.

## At least four visible directions

No hidden direction or just one odd hidden direction is handled by kk210.md §3. With two hidden directions apply §5 and [kk-four.md](kk-four.md), since the visible matching uses at most eight sites, d≥210 and m=n/d≥6. For a hidden half-turn alone use kk210.md §6. The union of two choices has at most twenty sites, less than d, and lifting all starts to even positions works as before. The single forced prime argument requires no bound on the number of unforced primes.

For multiple forced primes use the correction in §6. We have signs on a quotient e dividing d with at most three primes, agreeing with the actual signs away from the exceptional class a modulo e. Whenever e is composite and one direction has no witness avoiding a, change a to make that direction invariant, then divide out the direction. Agreement off the new exceptional class persists. For a prime quotient, or the constant case using any prime of d, apply the last uniform-class argument of §6. Otherwise there are witnesses for all directions avoiding a. Project at b=e on their at most six starts. They leave a spare vertex since e≥15, and can be lifted independently with at most sixteen phase exclusions, n/e≥30. The nonzero half-turn difference Y supported on the single edge and its antipode prevents any blocker as in [kk2310.md](kk2310.md). For an odd q dividing n/e, D_q Y is nonzero and supported in the edge space at a modulo e. For two use Y. The combined edge starts omit a residue.

## Three visible odd primes

Apply the support proof in kk-six-odd.md for k=3. We spell out the kernel qualification for even n. On any set of allowed edge starts omitting one residue modulo d the representation is unique. In comparing two tests or their mixed differences it suffices that the union omit a residue. Ordinary tests use at most six sites each with d≥105. A test at e=d/u uses at most 4u sites with e≥15. Each uniform test modulo w uses d/w≤d/3 sites. All the pairwise unions used in that argument therefore omit a residue. When a visible shift is applied, the uniform class or e-test used for that visible blocker is invariant under the shift. The ordinary support and its translate together occupy at most twelve sites, leaving room even after adding the other test. Hence the coefficient comparisons still hold. Three hidden primes give at least thirty phases, enough for lifting three comparisons.

This yields two commuting hidden blockers, each varying on at least two layers. Apply the three-chord argument of kk2310.md with the arbitrary-size extension in [kk-five-odd.md](kk-five-odd.md), including the diameter argument when one of the two orders is even. Lift the visible comparisons.

## One visible odd prime

As in kk-six-odd.md, there are d pairwise commuting blockers, so d=3 or 5. For d=5 place all five arcs in increasing order. The last four orders are at least 3,7,11,13 respectively, with at least 2·3·7·11 possible translates each. At step i the excluded fraction is at most 2(i−1)(1/t+1/L)<1 for order t and L available translates.

For d=3 we use the following interval observation on a grid of orders b<c. Any open interval of length greater than 1/b+1/c connects the grid. Indeed the c-point rows can be ordered by translations of 1/b. Successive rows share a column since the interval overlaps its translate in an interval longer than 1/c. Every b-point column occurs too. Thus an additive difference nonzero somewhere on this grid is nonzero at some start inside the interval.

If order two is outside the three blockers a<b<c, fix a diameter witness. Place the other outside order r in one open semicircle, since 1/2−1/r≥3/10>1/b+1/c for r≥5,b≥7,c≥11. Use the interval observation and additivity on the b,c grid. Place the three blocker arcs by the last counting argument of kk-six-odd.md.

Otherwise write the blockers as 2,b,c with b<c and the other orders as r>s. Fix a generator witness for s. Place the diameter strictly before its start within distance 1/(bc). In that semicircle place a b-arc after the s-arc. This works since
```
1/(bc)+1/s+1/b+1/(2c) < 1/2,
```
as is seen by taking the smallest sorted triple 5,7,11 for each possible rank of s. In the opposite semicircle place an r-witness by the interval observation. We have 1/2−1/r≥1/2−1/7>1/5+1/7≥1/b+1/c.

In this latter semicircle the larger gap beside the r-arc has length at least (1/2−1/r)/2. This exceeds 1/c+1/(2b) if c≥11. Indeed for r≥11 use b≥5, and for r=7 both b,c≥11. Thus a c-arc fits. The exception b=5,c=7 has r≥13. At least three consecutive c-starts at spacing 1/10 give arcs strictly inside the semicircle since 1/2−1/7>3/10. If the r-arc misses either outer closed arc, use it. If it meets both, it lies strictly inside the middle arc: relative to the first start its start is at least 2/10−1/13>1/10 and its end is at most 1/7+1/13<1/10+1/7. This nested pair is also compatible. Lift the visible comparisons.

## Six visible sites (d=6)

All four hidden primes are odd, at least five. Apply the six-site tests of kk2310.md with four available hidden blockers. The odd orbit sums give coefficient uniqueness across tests and for mixed differences as there. If two hidden supports are disjoint, use their commuting orders and choose generator mismatches on different layers. The four-chord proof in kk-six-odd.md applies (only odd hidden orders are needed here).

For intersecting supports use [six_layers.py](../scripts/six_layers.py), run by `python3 scripts/six_layers.py`. It reuses the 588 sign lists and necessary support restrictions in [six_support.py](../scripts/six_support.py). Assign tests to at most four hidden primes, intersecting allowed sets when reusing one. Prune only empty or pairwise-disjoint supports. There are twelve surviving assignments after the visible blocker choices, all with four hidden orders.

For each assignment the script finds an ordering p,q,r,s of the four hidden primes with the following properties. Denote the computed upper bounds on their coefficient supports by P,Q,R,S and write V(I)=I∪(I+1) modulo six.
```
(P ∩ Q) ∩ (R ∪ S) = ∅,
P ∩ R and Q ∩ S are singletons,
there are distinct i in V(P ∩ R) outside V(P ∩ Q)
              and j in V(Q ∩ S) outside V(P ∩ Q).
```
The mixed differences have edge coefficients supported in the corresponding intersections by commutation. If any two orders have zero mixed difference we are already done as above. Otherwise D_p D_r X has a nonzero coefficient at its only possible edge class and hence is nonzero on both endpoint layers. Thus Y_p is nonzero somewhere on layer i. Likewise Y_q varies from zero on j. On both layers D_p D_q X vanishes, so the chosen generator mismatches there translate freely by the other order. Finally D_p D_q D_r X and D_p D_q D_s X vanish by the empty triple intersections. This gives exactly the additive identities on both remaining grids needed in kk-five.md, even though D_p D_q X itself need not vanish globally. Distinct layers exclude integral start separation. Use the four-chord argument and lift the two visible witnesses as in kk210.md §3.
