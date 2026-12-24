# A uniform local alternative between real inequalities and integer congruences

**[written proof, unaudited]** We eliminate the third alternative of [modular-interior.md](modular-interior.md). The order of choosing constants matters. First pump along the ordered vertices of a long cycle itself, treating only small primes by finite tests. This bounds the length of every cycle inside a window with no local obstructions. Only then enlarge the prime cutoff for the forest argument.

## 1. Statement

Use the hypotheses on a near-square shape c+Pu from [stationary-debt.md §1](stationary-debt.md), including 1 in the cone of P. Fix 0<α≤1 and any integer R≥2. There exist N and β>0 depending only on G,α,R such that at least one of the following holds for every sufficiently long such shape.

* At least βm linearly independent rational rows g satisfy

      Pᵀg ≥ 0,     0 ≤ g·1 < α ||g||₁.

  Each is supported on at most N sites. They may share port sites but have disjoint nonempty internal supports occurring in no other row.
* For one prime power Q with R≤Q≤N there are at least βm rows w modulo Q annihilating P, each having at least one unit entry and with pairwise disjoint supports of size at most N. Every output x of this shape satisfies w·x=0 modulo Q by signed zero.

The first rows can be taken from a fixed finite collection up to placement. There is no graph restriction, no hypothesis on signed partial sums and no bound assumed on the prime factors of any determinant. The constants are not uniform in α or R.

## 2. A good window

Take K≥2 bounding entries, q₀=max(K,R), and choose b with 2^b≥R. A window is a subtree or a subtree with one hole. For the proof call it good if all three conditions hold.

1. Every internal target in [1−α,1+α] is attainable by nonnegative columns there with port loads at most two.
2. For every prime q≤q₀ the test (U) of modular-interior §3 holds at exponent b. In particular no internal row annihilating the window modulo q^b has an entry prime to q.
3. For every prime q>q₀ no nonzero internal row modulo q annihilates the window.

Internal rows are extended by zeros at ports. Each condition passes to a smaller window contained in the first. For the first one, prescribe ones on the other internal sites and restrict the solution. A smaller window's internal gaps cannot be ports of the larger one if all their occurrences are internal to the smaller window. For precision, here a port is a gap at the root or hole boundary even if no exterior column uses it. Its occurrences in the bags continue across that cut, or it is the outermost boundary of the whole marker tree. Thus a gap internal in the smaller window is internal in the larger. For the other conditions extend by zero.

We prove a uniform size bound. The infinitely many tests in condition 3 are **never** put into a finite state.

## 3. Long cycles inside a good window

There exists T=T(G,α,R) such that every simple cycle of paired columns assigned entirely in a good window has length at most T. Length two from parallel edges is harmless. Consider a longer cycle on gap indices

    i₀ < i₁ < ⋯ < i_{d−1}.

By noncrossing its edges join consecutive listed sites and close from the last to the first. Indeed any chord separating other cycle sites on both sides would require the rest of the simple cycle to cross it. In the marker tree the closing column is assigned to the node with interval (i₀,i_{d−1}]. The other d−1 edge nodes partition that interval into consecutive marker subtrees. Truncating at these edge nodes gives a full binary tree with d−1 leaves, every node having both boundary gaps on the cycle. All its nodes belong to the window by connectedness of a tree part containing the edge nodes. A hole could be below one of the truncated leaves.

If d is unbounded, take a long descending chain in this truncated tree. If it turns away from the hole use a long portion before or after that turn, so the intervening contexts never contain the hole. Apply the real construction of robust-cone §§2–6 on the window, using condition 1. Keep test (U) on the entire window for q≤q₀, and signed partial residues modulo

    L = ∏_{q≤q₀ prime} q^(b−1).

The chain arguments apply to these selected cuts without requiring every intermediate marker edge to be a cycle edge. Restrict size ranges as in prime-forests §2 to ensure l<n/4. The number of records and the required chain length depend only on the stated constants. Obtain equal upper and lower cuts. In particular the ends of each nonempty inserted flank are joined by a chain of consecutive cycle edges **in the context**. Every intervening edge node is included with its entire subtree since it is in a shed flank. No hole occurs in such a subtree.

Insert s copies, h=m+sl divisible by a sufficiently large prime p, s divisible by p−1 and arbitrarily large, as in prime-forests §2. The real quotient conclusion holds and the signed assignment copies modulo L. As in modular-interior §4, preservation of (U) at every insertion length excludes character components of order ≥q^b for q≤q₀.

### Large primes on this particular pump

Suppose an annihilating character on enlarged P and orbit indicators has a nonzero component at a prime q>q₀. Reduce a multiple to a nonzero field row z. All pair ratios are units.

In a copy of a flank consider the open gap interval between two consecutive cycle vertices. A path from one of these interior gaps to anywhere outside the closed interval must first hit an endpoint, by the cycle edge. Moreover every column incident to an interior gap is in the edge subtree. Hence either the vertex connects within this interval to an endpoint or its entire original component lies strictly inside. In the second case condition 3 forces zero at the copied vertex. Otherwise the labels are determined by an endpoint via a path repeated identically in all copies. This argument also covers singleton columns, which force zero.

For a nonempty flank of length a let A be the product of signed edge ratios along its cycle segment in increasing order. The sequence of cycle vertices across the whole insertion is connected by the copied segments. Every corresponding site a places apart therefore satisfies z_{i+a}=A zᵢ in the repeated interior. This holds also on a right flank, since moving in increasing order traverses each segment in increasing order. No denominator depends on an inverse of a possibly singular cycle matrix. The only divisions here are by column entries.

The product of these one or two shift factors kills z globally by the exceptional-interval argument in two-flank-contraction §4. In fact each factor separately kills z by continuation from its own long stretch, since the product has nonzero constant coefficient. A zero seam entry would force the entire corresponding flank to vanish by its connected segment and the interval argument above, then force z=0. Thus the seam entries are nonzero.

As in prime-forests §§4–5, the bounded-degree recurrence first excludes any fixed finite range of q by choosing p large after the context. For q=p the two copies of each seam agree because A^s=1, and gluing gives a nonzero annihilator of the original full-rank P modulo p, impossible for sufficiently large p. For q≠p a rational multiplier ±1 would give period dividing 2a, impossible by the orbit sums. For all remaining multipliers use branching-contraction §5, excluding the finitely many primes spoiling the original rank, support or A^m≠1 before choosing p. This uses the antisymmetric normal of the original M. Thus no large-prime component is possible.

It follows that L kills all annihilating characters. The signed lattice and positive quotient argument of contracting-spine §6 gives an accepted power. This proves the cycle bound.

## 4. A second pump with a larger finite cutoff

Now take any good window. Every connected P component not meeting a port and having a site internal to the window lies wholly inside it. Each such component has full row rank, so it has a singleton or an unbalanced simple cycle. For the latter assertion propagate a nonzero value from a root on a spanning tree. Some extra edge must fail its equation. That edge with its tree path gives the required cycle.

By §3 every such cycle has length at most T. Use a cutoff q₁≥q₀ exceeding 2K^(T+1). The absolute nonzero difference of the two signed products testing any one of these cycles is smaller than q₁. Thus a singleton or this marked cycle forces a zero at a designated root for every prime above q₁. These certificates are now finite tests. Use the undirected forest of modular-interior §2 with one such root per internal component. For each component meeting a port take a root at one of its ports. No newly inserted interior site is such a root. One may take a forest of the graph restricted to the window, rooting every component meeting the boundary at a port. The same parent-walk analysis applies since only the repeated interior is used. Retain the port identities and the forest tests on the whole window.

If good windows were unbounded, run the argument of modular-interior §§3–5 on them, with exponent b for primes ≤q₀ and **exponent one** for q₀<q≤q₁. The latter tests are now a finite subset of condition 3. For q>q₁ the forest argument applies, since there is no unanchored internal root to mark. Large primes depending on the chosen context are handled after choosing the equal cuts, by the bounded-degree recurrence as before. This contradicts power avoidance. Thus there is a uniform size bound D on good windows. The order of the two pumps avoids any requirement that T dominate the number of records needed at cutoff q₁.

## 5. Counting

Repeatedly select a node-disjoint part with more than D and at most 2D+1 nodes as in prime-forests §7. The marked tree decomposition gives linearly many such parts. No selected part is good. Failure of condition 1 gives the stated real row by port slack separation in prime-forests §6. Failures of conditions 2 and 3 give the stated modular rows by extending by zero. The internal sites of node-disjoint parts are disjoint and are not ports of any other selected part.

Only finitely many primes can occur in condition 3 on these bounded pieces. Their internal rows have full rational rank on the local matrix since the original P has full row rank and every internal incidence is local. A bad prime divides a nonzero maximal row minor. Its absolute value is bounded in terms of D and K. Thus pigeonholing the finitely many outcomes proves §1, increasing N as necessary.

**What is still missing.** The modular rows concern a single parse shape on highly divisible inputs, so its outputs can obey all of them. The real rows are near-tight and may have strictly positive cost at the constant vector. No uniformity in α or R is proved. A coverage obstruction for the union of all parse shapes remains open.

**[computational]** [check_cycle_window.py](../scripts/check_cycle_window.py) checks 164,737 truncated cycle trees and 8,640 field propagation cases with intermediate sites. These checks cover ingredients only.
