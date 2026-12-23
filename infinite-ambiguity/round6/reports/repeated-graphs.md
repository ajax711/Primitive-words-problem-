# Gap constraints inside repeated copies of one period

**[written proof]** We combine [gap graph diversity](graph-diversity.md) with [inverse coding](simultaneous-loops.md). The entries of different copies below are perfectly correlated. Treating them as independent would give an invalid concentration estimate.

## Statement

Fix a binary CNF grammar G inside Q. Write h(0)=ab^N and h(1)=ab^{RN}. There are constants R>1 integral, N₀, p∈(0,1), γ, ε, c>0 depending on G and its fixed chain decompositions. Choose N≥N₀. Draw a single binary word U of length n with independent bits of probability p for 1. Consider inputs h(V), where V consists of m≥1 blocks, each an arbitrary cyclic rotation of U, interspersed with at most γmn extra individual bits in total. The number m is unbounded, and the rotations, extra bits and their placement **between** blocks can depend on U. Extra bits at either end are also allowed.

For each parse use the graph in graph-diversity.md §1. Label positions within each block by their phase in U, so that each phase occurs exactly once in the block. The following profile of one block is an array of n rows in phase order. Fixed cutoffs d,H are specified below.

* Leave a row blank if its vertex has a loop or simple degree above d.
* Otherwise list the phases of its neighbors in any of the m blocks whose individual degrees are at most H. Ignore extra bits and higher degree neighbors. Use sets, so repeated phases in a row count just once. An empty set is distinct from a blank.

Fix **any** collection of at most exp(cn) proposed profiles before the draw. With probability at least 1−exp(−cn), in **every** such input and every parse, at least γm blocks have profiles differing from every proposal in more than εn rows. The assertion holds simultaneously for all choices of chain components. The same exceptional probability works for every m, without summing a tail bound over m.

If G generates Q, for every primitive U we can realize unbounded m with just two runs of rotated copies and a bounded number of extra bits. Hence this conclusion applies inside actual repeatable grammar contexts, even when the exponents and the sites are chosen after seeing U. It counts differences from a prescribed collection, not independent information in successive copies.

## 1. Why pairing identical positions cannot suffice

Edges of the gap graph do not strictly cross. Each comes from a chain spanning a marker interval i+1,…,j and has endpoints i,j. The intervals in a tree are nested or disjoint. On contracting each block to a vertex and discarding the extra positions, the simple graph between distinct blocks is still noncrossing and has at most 2m edges (extend the polygon diagonals to a triangulation, treating m≤2 directly).

Between any two distinct blocks there are at most **two** edges pairing identical phases. Indeed, the second endpoints of such a matching must be strictly decreasing when the first endpoints increase. But the order of identical phases on the second block is a cyclic shift of their order on the first, hence has a decreasing subsequence of length at most two. Within a block no two different vertices share a phase.
**Sharp bound.** For m≥2 there are at most 3m−4 such edges. In the simple graph on blocks keep only links that carry two identical-phase edges. This subgraph is a forest. Otherwise a simple cycle follows the cyclic order of its blocks by noncrossing. Orient it forward, numbering positions locally from 0 to n−1. For a double link from block i to its successor, let lᵢ be the smaller source position. The two target positions are obtained by adding a common residue mod n to their sources. Since their order reverses, the smaller source does not wrap and the larger source does. Thus the larger target position is strictly greater than lᵢ. In the successor block every incoming endpoint must precede or equal every outgoing endpoint, or two edges cross. Consequently l strictly increases all the way around the cycle, impossible. The bound follows from at most 2m−3 simple links and m−1 doubled links.

For n≥m this is attained among noncrossing diagrams. Number blocks i=0,…,m−1, with phase j−i mod n at position j of block i. Triangulate the polygon on the m phase-zero positions (use a single edge for m=2). For each i<m−1 also join position n−1 of block i to position 0 of block i+1. These are consecutive positions of equal phase and add m−1 distinct edges. This sharpness example concerns the geometry alone. We can use the loose bound 8m on incident vertices for all m, including m=1.

**[computational]** [check_repeated_graphs.py](../scripts/check_repeated_graphs.py) checks m=2,…,5 and n=2,…,6 over every rotation tuple up to common relabeling. It maximizes the number of equal-phase edges by interval dynamic programming over all triangulations. For increasing n the maxima are (2,2,2,2,2), (4,5,5,5,5), (7,7,8,8,8), (9,10,10,11,11).

## 2. Finding many usable rows

Use K,D,B,B',a from graph-diversity.md §§1–2, with a≤1/8. Call the total number of positions t and the number of long positions M. Recall the deterministic conclusion there for all sufficiently large N and t:
```
                 RM ≤ at   implies   at least 2at vertices without loops.
```
It follows by reducing edge multipliers between looped vertices modulo D and using the token pumping bound. The sum of all chain bases is ≤Bt and an edge contributes at most K times as much at one end as at the other.

Choose integers d,L≥32/a, then R≡1 mod D with R>2Kd and p=a/(4R). Except with exponentially small probability U has at most an/(2R) ones. For γ≤a/(2R) this ensures RM≤at, regardless of the extra bits. Keep vertices without loops, removing
* the extra bits,
* vertices of degree above d (at most 4t/d),
* all blocks meeting more than L other blocks by edges (at most 4m/L blocks),
* vertices incident with an edge joining identical phases (at most 8m).

For γ≤a/8, t≤2mn and n sufficiently large this leaves at least amn vertices. At least am/2 blocks each contain at least an/2 remaining vertices, by counting. Call these blocks good. In a good block, at least an/2 rows are nonblank and do not list their own phase. Moreover any fixed phase is listed in at most (L+1)H rows of the block. There are at most L other neighboring blocks plus the block itself, with one vertex of that phase per block, and only vertices of degree ≤H contribute to the lists.

## 3. A test on a proposed array

Call a profile eligible if it has the two properties just proved for good blocks and at most d entries per nonblank row. For a fixed eligible profile P count the rows that are nonblank, do not list their own phase, have a 1 at that phase of U, and have a 0 at every listed phase. Call this count Z(P). Independently of H,
```
                   E Z(P) ≥ bn,       b=(a/2)p(1−p)^d.
```
Changing one bit changes Z by at most 1+(L+1)H. Bounded differences gives
```
             Pr[Z(P)<bn/2] ≤ exp(−b²n/(2(1+(L+1)H)²)).
```
Choose H>d large enough that 8KR/H < abR/128. Set ε=b/16. For each proposal within εn rows of an eligible array choose one such array in advance. Skip proposals with no such array. Take c small enough that the union bound over these representatives and the earlier binomial tail sum to at most exp(−cn) for large n. On the complementary event every good block within εn rows of a proposal has Z≥bn/4: its distance to the chosen representative is at most 2εn and each changed row affects at most one summand. This uses only a single length-n random word.

## 4. Paying for the long gaps

If at least am/4 good blocks are close to proposals then at least abmn/16 vertices are counted by Z in these blocks. Each has length RN, no singleton period, and gets at most KdN from all listed neighbors together, since each is short. Thus at least RN/2 per counted vertex must come from bases, extra positions or vertices of degree above H. Across the whole graph those sources can contribute at most
```
                Bt + K RN (γmn + 4t/H).
```
This is strictly below abmn RN/32 if γ is chosen positive with Kγ<ab/128 and N₀ large enough that 2B/N₀<abR/128, by the choice of H and t≤2mn. This contradicts the required contribution. At least am/4 good blocks therefore escape every proposal. Decrease γ to at most a/4 as well. This proves the claim without any independence across copies.

## 5. Realization at fixed grammar sites

Assume L(G)=Q. Decode h by the finite product and contraction of simultaneous-loops.md §1, obtaining a grammar F for primitive bit strings, identifying the two alphabets. This is exact because a markers delimit the blocks and the gap lengths distinguish them. For each useful variable A of F fix once and for all a parse of x_A y_A z_A with the indicated A yielding y_A. Their total lengths have a finite common bound C, allowed to depend on N.

By simultaneous-loops.md §2 applied to F, every primitive U is a period of a loop at some useful A. For rotations P,S of U and positive r,s the loop is A ⇒* P^r A S^s. Iterating at the fixed site gives
```
                   x_A P^{kr} y_A S^{ks} z_A       (k≥1).
```
These words are primitive and their h-images have G-parses, including expansions of the displayed F derivations. The flanks give m=k(r+s) blocks with at most C extra bits. Take k sufficiently large. The probability U is a power is exponentially small by the proper-divisor estimate in graph-diversity.md §4. Thus for typical U the conclusion holds nonvacuously at such a site and for every choice of these loops. The fixed finite list of sites is independent of U.

## Scope

The same profile can recur in all copies after the grammar has chosen it for U. The estimate forces exponentially many possible profiles across periods, even if a grammar can use arbitrarily many rotated copies to distribute the constraints. It does not force distinct profiles among copies of a single U. A contradiction would require another restriction on how the grammar can choose those profiles or align the cuts.
