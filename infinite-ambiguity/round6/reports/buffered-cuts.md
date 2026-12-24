# Context schedules with moving cuts

**[written proof, unaudited]** We strengthen [context-zero.md](context-zero.md) to allow bounded errors in every proposed cut, and a small linear number of completely missing tree intervals. The reference schedule need not have a fixed rate.

## 1. Bounded unread strings

Use a trimmed CFG for a subset of Q. In this report the two strings on a context are both in **reading order**. The second string is read from the right toward the left. Thus a pair (l,r) means A ⇒* l B reverse(r).

For an integer D≥0 use states (A,u,v) with A a variable and each buffer u,v of length at most D. For nominal input chunks x,y allow a transition to (B,u',v') if

    u x = l u',     v y = r v',     A ⇒* l B reverse(r).

The actual consumed prefixes l and r may be empty. Products compose by concatenating the actual outputs on each tape in reading order. Along a chain one may therefore choose the actual cuts adaptively, subject to these buffer equations.

**Claim.** There is H(G,D) such that any schedule of H pairs of nonnegative lengths of positive sum has a labeling whose transition product is empty. The initial and final buffers and variables are unrestricted.

## 2. Inserting a complete turn with buffers

It suffices by the Ramsey argument of context-zero §3 to prove that the values of labelings of any one schedule generate a semigroup containing zero. Suppose otherwise. Use a minimal ideal idempotent e and a diagonal state (A,u,v) as there. Let a,b be the total left and right nominal lengths of the schedule. Choose a labeling of r copies realizing e. By repeating that labeling we can assume ra>2D if a>0, and rb>2D if b>0. Write X,Y for the concatenated nominal strings and L,R for the actual outputs of a diagonal path. Then

    u X = L u,     v Y = R v.

If a>0 we have L=u L₀ and X=L₀ u. If a=0 both X and L are empty and we ignore the buffer on this tape. Use the same convention on the right.

Using the diagonal path at least four times gives an accepted terminal word

    w = U L L L L C reverse(R R R R) W,

where the start can emit U A W and A can emit C. Write m=|w|, so m≥4r. Use the actual cut between the second and third diagonal contexts. On each active tape place a nominal cut |u| or |v| letters **ahead** in the respective reading direction. The periodic extension of w read from that nominal cut has X or Y immediately after the cut and also immediately before it. This follows from the rotation just computed and the two copies available on each side.

Read am and bm letters in the respective directions from the nominal cuts and split by m copies of the schedule. The first and last r copies have the labeling giving e, so the resulting product t belongs to eSe and some power t^k is e. Use its diagonal path at (A,u,v). On the left this consumes exactly kam letters beginning at the **actual** cut. Indeed the consumed string followed by u equals u followed by the nominal kam letters, and u is precisely the intervening segment from actual to nominal cut. The same holds on the right in its reading direction. An inactive tape consumes nothing by equality of the endpoint buffers.

Consequently inserting this path between the second and third contexts inserts ka and kb complete turns of w at the two actual cuts, yielding the accepted power w^(1+k(a+b)). This proves the claim. The use of four copies ensures both the prefix and suffix after shifting the nominal cut, even if a buffer consumes an entire short original block.

## 3. Approximate ordered trees

For a binary CNF tree T on n leaves write an interval as [i,j), where i,j are cuts in 0,…,n. Fix B≥0 integral. An actual parse represents a reference node to tolerance B if some variable node has an interval with both endpoints within B of the reference endpoints. No consistency among these representatives is required.

For every fixed B there exist c,γ>0 such that for any fixed T and sufficiently large n, a uniform random word has probability at most exp(−cn) of being within Hamming distance γn of a word having a parse that represents all but γn nodes of T to tolerance B. The same holds on random doubled words of length 2h with any fixed separate permutations of the alphabet at the individual positions.

Use H=H(G,2B). In each of linearly many disjoint parts of bounded size choose a downward path as in context-zero §4, with at least (4B+1)H+2B+2 edges whose siblings stay in the part. Keep H+1 checkpoints at spacings 4B+1, leaving at least 2B+2 edges below the last checkpoint. Every checkpoint interval has length at least 2B+2. Consecutive checkpoint lengths differ by more than 4B.

If all these checkpoints are represented, the actual representative intervals are necessarily nested in the required order. They overlap since shrinking the smaller reference interval by B on each side leaves a nonempty interval in both. The length error at each checkpoint is at most 2B, so the actual lengths strictly decrease. In a tree overlapping intervals with distinct lengths give the needed ancestry.

For a checkpoint [i,j) use the nominal cuts i+B and j−B. The actual cuts lag the respective nominal cuts by between 0 and 2B letters. The intervening strings give the two buffers. Between successive checkpoints read the nominal differences as chunks. The actual parse then realizes exactly the transitions in §1. The claim supplies a forbidden assignment on these nominal chunks, independent of the chosen representatives. All nominal letters lie in the word, and the two tapes do not overlap.

Each nominal support is the union of at most two short intervals, translated by B toward the center from the actual shed leaf intervals of the **reference** tree. Its size is bounded by the fixed part size. Supports of different parts may overlap after translation. Each site belongs to at most two supports because before translation the supports were disjoint, and the only translations are +B and −B. Thus greedy selection leaves a linear number of disjoint supports.

For doubled inputs we must also discard supports containing a pair of equal phases internally. If n is sufficiently large, two such positions in one support must lie on different tapes. Before translation their separation in increasing order was h+2B. The corresponding pairs from different parts could not alternate before translation, by context-zero §5. In linear order any two disjoint-endpoint intervals of this same length greater than or equal to h must overlap and cannot nest. They would alternate. Thus at most one support is discarded. Greedy selection for disjoint phases still leaves a linear number, since each phase occurs in at most four supports.

The independent forbidden events have probabilities uniformly bounded below. With exponentially small exception linearly many occur. To repair one needs a letter change in the nominal support or a missing checkpoint in that part. The selected supports and checkpoint sets are disjoint, so sufficiently small γ gives the claimed bound.

## 4. Consequences and limitation

On flipping the first letter of a random doubled binary word, all resulting words are primitive. Hence any grammar for Q needs exponentially many reference trees to approximate a covering collection of parses even to fixed positional tolerance with a small linear fraction of missing nodes. The constants can deteriorate with B.

There is also a bounded-delay consequence for a single prescribed schedule of unit steps. A chain reading all n letters according to the schedule with at most D pending letters per tape has exponentially small probability on independent uniform letters. Partition into disjoint H-step groups and apply §1. The schedule can change with n and need not be periodic. Polynomially many schedules still give an exponentially small union. No such restriction on the number of schedules follows for arbitrary grammars.

**[computational]** [check_buffered_cuts.py](../scripts/check_buffered_cuts.py) checks 2,349 buffered power insertions and 480,552 checkpoint comparisons.
