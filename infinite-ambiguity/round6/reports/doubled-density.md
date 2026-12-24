# Exponential scarcity on random doubled inputs near equal lengths

**[written proof, unaudited]** We turn [cycle-window.md](cycle-window.md) into a bound across inputs. The second half of a random list here is an exact copy of the first before adding a defect. The ratio of largest to smallest gaps may be arbitrarily close to one. The restriction to shapes able to come close enough to the constant direction is important.

## 1. Statement

Fix a binary CNF grammar inside Q and 0<δ<1/4. Use m=2n gaps, an integer T and independent uniform integers Y₁,…,Yₙ in [T(1−δ),T(1+δ)]. Before sampling choose an arbitrary integral vector Z of length m with ||Z||∞≤δT/16. Put

    X = (Y,Y) + Z.

There exist ε,γ,κ>0 depending only on G,δ such that the following holds for all sufficiently large n and T sufficiently large depending on n. Fix a protected shape c+Pu satisfying

* P has full row rank and contains a rank m−1 sublist M with antisymmetric normal,
* some vector in the cone of P has maximum distance at most ε from 1.

Then

    Pr[ X differs from some c+Pu in [0,2T]^m, u≥0 integral, in at most γm gaps ]
        ≤ exp(−κm).

There is **no signed-zero assumption** here. Take, for instance, ε=δ/2048. Every shape from the divisible two-scale near-square experiment in linear-middle §2 meets both hypotheses. No common divisibility is imposed on the new random input. The result holds simultaneously for any prescribed list of at most exp(κm/2) shapes with failure probability at most exp(−κm/2) by a union bound.

## 2. Two changes to the window proof

Take α=δ/8. In cycle-window use q₀=K, b=1 and test (U) with exponent one at every prime in the finite tests. This is possible because we need a prime modulus of order at least two only. Then L=1 and the character argument proves there is **no** nonzero character annihilating the enlarged columns and orbit indicators. Their lattice is the whole integer lattice and the signed assignment with output in V exists for any bases. No signed boundary data need to be recorded. In the modular outcome each actual output x now satisfies w·(x−c)=0.

For the real argument take y≥0 rational with ||Py−1||∞≤2ε, possible by approximation. In robust-cone §2 the local reference r_A is still below two, so all support functions are nonnegative and have the same Lipschitz bound. On a window passing the internal box test, at an internal row g one can choose internal target 1+α sign(g) with port totals at most two. This yields support at least (α−2ε)||g||₁, also on smaller windows. The stationary deletion argument uses at most 4K in place of 3K for the lost support. Use λ=α/4 for (1) there. The function and orbit estimates are unchanged. In §6 the final reference vector r differs from one by at most

    2ε + (1+2K)η,

where η is the partial-total bin width. Indeed at each new join the copied totals agree up to η with an original completed gap total, which itself is within 2ε of one. Take η so small this display is strictly below λ/8. The projected cone is again full, proving the same good-window bound. The sparse modular argument used only the first hypothesis of §1 here.

At failure of a real box the separating row g still has nonnegative port values, Pᵀg≥0 and

    g·1 + ∑_{ports} gᵢ < α ∑_{internal} |gᵢ|.

Although g·1 need not be nonnegative, the approximate reference gives g·1≥−2ε||g||₁. Normalize the internal mass to one. This is allowed because a row supported solely at ports with nonnegative values cannot separate. Then the port mass is at most (α+2ε)/(1−2ε)≤2α. Thus we still have a linear number of bounded pieces with these real witnesses or the stated modular witnesses. The constants are independent of T and the shape.

## 3. Dependence between halves

Internal sets of node-disjoint parts cannot have alternating sites on the circle. To see this take two such parts. All occurrences of each internal site of the first are within it. The second lies in one connected component of the complementary marker tree, either above the first part or below its hole. Its internal sites are confined to the corresponding closed complementary arc between ports of the first. That arc has no internal site of the first. The same applies with the roles reversed.

Consequently at most one part has two internal sites at antipodal positions, since two distinct antipodal pairs alternate. Discard it. Within each remaining part all internal variables Y are independent. Distinct parts have disjoint internal sites. Their internal phase sets after identifying antipodes have conflict graph of maximum degree at most N, where N bounds sites per part. Each internal gap has at most one opposite partner. Greedily keep at least a 1/(N+1) fraction with pairwise disjoint internal phase sets. Port variables need not be independent.

## 4. A linear number of violations

In a real part take the event that at every internal site with nonzero g the normalized deviation Y/T−1 has sign opposite to g and magnitude at least δ/2. For sufficiently large T this has probability at least 5^(−N). For **any** replacement values at the ports in [0,2T], write X' for the resulting vector, keeping the internal sites unchanged. The sharper separation inequality of §2 gives

    g·X'/T ≤ g·1 + ∑_{ports} gᵢ − δ/2 + δ/16
            < α − δ/2 + δ/16 < −δ/4.

For fixed m all bases have a common bound, so for large T this gives g·(X'−c)<0. It is impossible for a represented list. Thus repairing the violation under the size restriction requires changing at least one internal position. The upper bound on replacement lengths matters because the same port may be shared by many parts.

In a modular part the congruence uses internal variables only. Conditional on the other variables, one unit coefficient leaves membership probability at most 1/q+1/|[T(1−δ),T(1+δ)]∩ℤ|. For large T the probability of violation is at least 1/3.

These events are independent after §3, since only internal variables determine them. There are at least cm trials for a constant c>0. Put a=min(5^(−N),1/3). The probability of fewer than acm/2 violations is at most exp(−acm/8) by the multiplicative Chernoff bound. Each successful event forces a change at a distinct internal gap. Taking γ=ac/4 and κ=ac/8 proves §1.

## 5. An application to primitive inputs

For fixed m choose an integer D clearing the right inverses of all column sublists as in linear-middle §2, large enough that for every shape and every primitive integral normal f to a candidate rank m−1 sublist, D>|f·c|. Use Z=D e₁. For large T the input is always primitive. Indeed a proper cyclic period of a gap list would also preserve its difference with its half-turn, here supported on exactly two antipodes with different signs, which has no nontrivial period.

With probability tending to one as T tends to infinity at fixed m, **every** parse of this input satisfies the rank hypothesis of §1, even though Y has no divisibility constraint. Here is a direct proof. Take M to consist of columns with actual multiplicity at least √T. The distance from (Y,Y) to its span is O(√T) uniformly over shapes. For every candidate span missing the identical-halves space, choose a row annihilating the span and nonzero on that space. Conditioning on all variables but one with nonzero coefficient, the probability of this distance bound is O(1/√T). There are finitely many spans. Thus with high probability every such M spans the identical-halves space or more.

Full rank would permit the bounded integral adjustment subtracting Z on M. The same holds whenever Z belongs to span M, by the choice of D. Both give an accepted square. Two deficient components of M are impossible by noncrossing of antipodal pairs in their supports, so M has rank m−1 and antisymmetric normal f with f₁≠0. If P had the same rank then f·c=D f₁, contrary to the bound on D. This proves the rank assertion.

Consequently any grammar generating Q either uses exponentially many shapes satisfying the cone hypothesis to cover a positive fraction of this experiment, or must use shapes whose cones miss the entire ε-neighborhood of one for most inputs. Quantitatively, for any prescribed collection of at most exp(κm/2) shapes, with probability at least 1−exp(−κm/2)−o_T(1) every parse from the collection misses that neighborhood. The error term tends to zero at fixed m. Shapes can have that exclusion while still covering some of the larger δ-neighborhood. This is the remaining restriction on the coverage conclusion.

**[written proof, unaudited]** In particular it would be incorrect to infer unbounded ambiguity from a counting statement across different inputs, or to assume the rank assertion supplies the cone hypothesis.

**[computational]** [check_doubled_density.py](../scripts/check_doubled_density.py) checks 1,022 primitive doubled lists with a single defect, 36,297 nonalternating pairs and 3,720 bounded port inequalities.
