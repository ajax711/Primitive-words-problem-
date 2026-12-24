# A local congruence of arbitrary prescribed prime-power order, or two other witnesses

**[written proof, unaudited]** We remove the small-prime reachability hypothesis of [prime-forests.md](prime-forests.md). The replacement is a finite-ring uniqueness test with no attempt to choose a direction for an edge. A failure supplies an actual congruence on the gap vectors of a shape. We also relax the large-prime seed test to allow certificates of unbounded length.

## 1. Statement

Use the divisible near-square hypotheses of prime-forests §1. Fix 0<α≤1, positive integers b and B, and an integer Q≥K. Let K≥2 bound all column entries. Enlarge Q as described below, independently of m. There exist c>0 and N depending only on these parameters and G such that every sufficiently large shape has at least one of the following properties.

1. There are at least cm linearly independent rational rows g supported on at most N sites with Pᵀg≥0 and 0≤g·1<α||g||₁.
2. For some prime q≤Q there are at least cm rows w over ℤ/q^b, with pairwise disjoint supports of size at most N, such that Pᵀw=0 and some entry of each w is a unit. Thus every output of this shape satisfies w·x=0 modulo q^b by signed zero. This statement concerns the particular linear component, not all parses in the grammar.
3. At least cm distinct connected components of P have order at most N, no singleton, and a simple path with ratio height greater than B. Moreover each has **no unbalanced cycle admitting the bounded certificate below**.

A ratio along a pair is the signed multiplier −u/v for annihilator values, with entry u at the start. Height means the maximum of the absolute reduced numerator and denominator. Allow cycles of length two from parallel edges. A cycle is unbalanced when the signed product around it differs from one. A bounded certificate consists of a cycle with one edge set aside, and nonzero rational labels of height at most B starting at one and propagating along the remaining path, with nonzero evaluation on the set-aside edge. Choose Q≥2KB², so each nonzero such evaluation stays nonzero modulo every prime above Q after clearing denominators. The size of Q can be increased further.

If P is connected only the first two alternatives remain for large m. The rank over the rationals need not drop in alternative 2. In alternative 3 the component size bound N may grow with B.

## 2. The large-prime forest

For primes above Q use just **one** forest in the undirected pair graph of P, rooted once per component. At a singleton choose its site as root. Otherwise if a bounded cycle certificate exists, root at its starting point. Mark the introducing node for one arbitrary root in each remaining component. Use the same parent and root tests as prime-forests §2 but allow either direction. A root justified by a cycle is certified by a finite tree test. For a distinguished site guess the set-aside edge, the simple path and the labels from the finite palette. Check endpoints, incidences and connectivity, and the final failed equality. Connectivity can be tested by excluding a partition of the path vertices without any selected edge between the classes. To require the property at all designated roots, complement and project a distinguished failure. This does not require the various certificates to be disjoint.

Over a field of order q>Q every parent multiplier is well defined and nonzero, and the unmarked roots are forced to zero. This is precisely what prime-forests §§3–5 need for these fields. In particular variable certificate lengths cause no change of the prime threshold. The later context-specific thresholds for the large-prime continuation argument will be handled below.

Every marked component has a simple path of height greater than B. Otherwise choose a spanning tree and propagate labels from one at a root. Since P has full row rank, without a singleton some nontree edge has nonzero evaluation. The tree path between its endpoints, now normalized at the first endpoint, is a bounded certificate by the assumed path bound. This contradicts the choice to mark. Thus linearly many such marks imply alternative 3 by averaging the sizes of the components.

## 3. Testing small-prime uniqueness on a window

A window is a subtree or a subtree with one hole. Its ports are the end gaps at its root and at the hole, omitting the absent gap. All other gap sites in it are internal. In a window free of marks test the following for each q≤Q prime.

    If a row over ℤ/q^b annihilates all P columns assigned to the window
    and vanishes at the ports, all its entries are zero modulo q.       (U)

A failure extends by zero to all sites and gives a row in alternative 2. A row is required to vanish modulo q^b at the ports. Only the conclusion is reduced modulo q. In particular, two solutions with the same port data modulo q^b have identical interiors modulo q.

Test (U) with finite tree states by guessing residues at every gap, requiring consistent boundary values, zero at the ports, all column equations, and at least one nonzero entry modulo q. Complement the existence test. The ports of the entire tested window are fixed, including those of a possible hole. Keep these tests on the **whole window**, not merely on the portion to be inserted.

Suppose (U) holds and the internal box condition of prime-forests §6 holds on the window. We claim its size is bounded. Use the chains, stationary deletion for the real argument, and approximate functions of robust-cone §§2–5. Keep the tests just described, the large-prime forest data, the identities of the ports, and signed partial totals modulo

    L = ∏_{q≤Q prime} q^(b−1).

A finite test on the whole window is preserved by matching states on the candidate chain inside it, even when the real argument uses a smaller subwindow. On chains to the hole keep the hole count. On a hanging subtree the hole is absent. Any mark of the large-prime forest at a port stays outside the moving ends by the port identities. Take the increment l<n/4 as before.

## 4. Why the modular labels must become periodic

Choose the prime p and the progression of insertion counts as in prime-forests §2. Let g be a character over ℚ/ℤ annihilating the enlarged P and summing to zero on the order-p orbits. Suppose its q-primary part for q≤Q has order at least q^b. Multiply that part down to an element of exact order q^b. Identify its coordinates with ℤ/q^b, then reduce modulo q to get a **nonzero** row z with zero orbit sums.

Along the joins of the repeated copies in nesting order record the boundary residues modulo q^b before reduction. There are at most D=q^(2b) such states. Between any two fixed states over any fixed number of copies, the word of internal gap labels **modulo q** is unique whenever it exists. Indeed replace one admissible labeling by the other and keep everything outside the intervening copies unchanged. Their difference vanishes at the ports of the entire pumped window. All tests are local column equations, so (U) gives uniqueness after reduction. Identifications of a persistent boundary are respected by the join state. This argument also applies if the replacement changes the orbit sums, since (U) never imposed orbit sums.

Here is a precise common-period argument. Consider the finite directed graph of join states, one edge for each possible labeling of one fixed copy, with output the two flank words of split labels modulo q. Inorder split labels are output once, including a boundary label if it is introduced by this copy. A fixed exterior chooses the two extreme states. Any same-length replacement between states on the walk is allowed by the local equations.

Let d=lcm(1,…,D). For any edge at position i with at least D edges before it and at least d+D edges after it, find a closed subwalk of length at most D within the preceding D edges and another within the D edges following position i+d. Insert d edges by repeating the first loop and separately consider inserting d edges by repeating the second loop. The two longer walks have the same endpoints and length. To compare them one needs (U) **at that longer length**. It holds because the states of the window test were matched before pumping, so every number of copies preserves (U). Use identical exterior labels for both walks. Uniqueness modulo q on the enlarged window implies that the old edge outputs at i and i+d agree, by comparing the position shifted by d in the two walks. This proves period d away from a bounded number of end copies. Any split at a boundary of the whole window has the same label by the fixed exterior.

In circular gap order each nonempty flank thus has period d times its per-copy length away from bounded end regions, including the reversed copy order on the right. Let J be a common positive multiple of these periods. The discrepancy S^J z−z is supported in bounded neighborhoods of the retained intervals. Take p larger than Q and all such J for the finitely many q≤Q. By the orbit injectivity calculation of robust-cone §5 and arbitrarily large insertion count, the discrepancy vanishes globally. Hence z has period dividing both J and the new length, and so dividing the new length divided by p. Its orbit sums are p times its entries, impossible.

## 5. Completing the argument

For q>Q any nonzero primary component of g gives a nonzero row over the prime field. Apply prime-forests §§3–5 with the single forest of §2 here. The proof first excludes the finite interval Q<q≤Q' by the monic recurrence of bounded degree, taking p larger than the needed bound after the context is known. Then it handles q>Q' using the sparse seam argument or, for q=p, the insertion count divisible by p−1. These choices are compatible with §4. No residue record modulo any prime larger than Q was needed.

Thus Lg=0. The signed solution copies modulo L, and the real argument of robust-cone yields full projected cone. Integral realization follows as in contracting-spine §6. This proves the claimed window bound.

Now use the disjoint bounded-part selection of prime-forests §7. Either there are linearly many marks or there are linearly many node-disjoint parts of bounded size exceeding the window bound. Each such part fails a small-prime test or the internal box. At a failed prime test the resulting supports are internal and therefore disjoint. At a failed box the port slack separation in prime-forests §6 gives the independent rows of alternative 1. This proves the statement.

**Open issue.** The constants are not uniform as b or B increases or α decreases. The alternative for unbalanced components cannot be discarded just because their sizes are bounded after fixing B. In particular neither an exact supporting equation nor a contradiction to grammar coverage follows.

**[computational]** [check_modular_interior.py](../scripts/check_modular_interior.py) verifies the finite-ring difference criterion on 400 examples, including 24 failures of uniqueness, and checks 1,854 interior period comparisons on three-state graphs satisfying same-length uniqueness. These examples do not test the entire proof.
