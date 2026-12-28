# A linear cost on every accepting run on a large regular domain

Written proof, pending independent review. This argument uses the supplied
manuscript *The Language of Primitive Words Is Not in the Boolean Closure
of One-Counter Languages* (OC), in particular Lemmas 4, 6–9. No ambiguity
hypothesis is made. The conclusion is necessary for a PDA for Q. It does
not exclude such a PDA.

## 1. Statement

Use an ordinary nondeterministic pushdown machine with a bottom marker,
initial and final stack empty above it, and moves reading at most one bit,
inspecting the top, then pushing a single symbol, popping, or leaving the
stack alone. Epsilon moves and zero tests are allowed. Single out one
ordinary stack symbol U. Charge one for pushing any other symbol above
bottom. A move can test the top symbol even when it leaves the stack alone.

**Theorem.** Fix a finite family of these machines, each accepting only
primitive words. Given any η in (0,1), there are binary blocks B of one
length d, with log₂|B| ≥ (1−η)d, an integer R ≥ 1 and ε > 0 such that
for every sufficiently large multiple m of R, **every** accepting run of
any of the machines on **any** input in B^m costs at least ε dm.

Here B^m denotes m-fold concatenation. If one machine accepts Q, the
conclusion is nonvacuous on nearly all the inputs at each such m. Of
the |B|^m inputs at most dm |B|^ceil(m/2) are powers, by counting their
possible root prefixes as in OC §2. One may regroup R blocks as one,
so that all sufficiently large block counts work with the same rate.

## 2. A path version of the block lemma

For a fixed finite list of ordinary one-counter machines there are blocks
B at the stated rate and a constant K with the following property.
Inside any concatenation over B, take **any substring** and a run on it
between two prescribed configurations, including arbitrary endpoint
heights. At most K positions of the ambient B-word suffice to keep
such a run possible, with exactly those endpoints and substring cuts.
The same alphabet and bound work simultaneously for all cuts, lengths,
states and heights.

Here are details of the extension needed beyond OC Theorem 3. Use its
first alphabet A of h-bit blocks, threshold H, and redistribution constant
J for the list. Use the low configuration graphs of OC §3.4, allowing
all pairs of vertices as endpoints, and the same second grouping
B ⊆ A^P as in §§4–5.1. The endpoint change adds only finitely many
graph tests. Two facts suffice.

1. For a graph walk spelling an arbitrary interval of A-letters in the
   ambient word, the scan in OC §4.4 works verbatim using **absolute**
   positions. Indeed colors use the absolute start modulo the edge
   modulus and the edge length residue. Two occurrences still have
   start difference divisible by that modulus. The return path chosen
   between such occurrences needs only that difference, independent
   of the initial offset. Equivalently include every starting residue
   in choosing the finite list of return paths. The placement in Lemma 9
   uses absolute residues modulo P, so all internal prescriptions hold
   even in the partial first and last blocks. Fix those two blocks too.
   The same finite scan bounds the number of spans, required letters
   and cuts, and the common transformations handle complete intervening
   B-blocks of regular pieces. Thus a constant number of B-positions
   preserves each such walk's endpoints and input interval, allowing a
   different walk. Include every vertex pair before choosing B. The rate
   follows with the two losses chosen as in OC (7).

2. In the actual one-counter run, first fix the at most two B-blocks
   containing partial h-bit pieces at the substring ends. Retain the
   run on these partial pieces literally. On the intervening complete
   A-letters use the simulator of OC §3.4, with cuts at ready states.
   If a low configuration (height ≤ H) is visited, cut at the first
   and last such visits, even inside a loaded letter. The middle is a
   path in the low graph by OC §3.4, and item 1 preserves it, including
   pending bits. Each nonempty outside part is positive, with its low
   end at H by unit moves. If there is no low configuration, there is
   just one high part. In each high part keep partial loads literally
   (fix the B-block of any such load), and apply OC Lemma 7 between
   complete load boundaries, fixing the B-blocks of at most J exceptional
   A-letters. Cuts in empty moves pose no problem, since heights at the
   remaining boundaries are at least H. A part with no complete load
   needs only the partial loads. The simulator can start with pending
   bits at the last low visit, already specified by the low endpoint.
   Empty intervals require no changes.

Joining the pieces gives the claimed path property. In particular K does
not depend on the number of times this property will be used.

## 3. Charging and the jump to linear cost

Between consecutive moves involving a push or pop of a charged symbol,
the stack has a fixed lower prefix followed by U to a variable height.
The prefix ends in bottom or a charged symbol. Its last symbol is a
finite parameter for the zero test, so this interval is a one-counter
path of the kind in §2. Keep the two endpoint heights, states and the
lower prefix. If the run costs c, there are 2c charged moves and at most
2c+1 such intervals. Pin any B-block read by a charged move. The union
of the pins and path certificates has size at most

    K(2c+1) + 2c.

Every filling gives an accepting run by joining at the very same full
stacks. By OC Lemma 4 this bound must exceed ω(m), the number of distinct
prime divisors of m, whenever m ≥ 2. Otherwise a power filling is accepted.

For each machine the set of attainable pairs (m,c) on B^m is semilinear.
Indeed augment finite control to check B-blocks and mark their completions.
Output one letter for each completion and another for each charged push
on a successful run. This gives a context-free language by a pushdown
simulation guessing the input, so Parikh's theorem applies.

Take a finite union of linear sets describing all these pairs. Let R
be a common multiple of every positive horizontal period length a from
periods (a,0), or 1 if none. No component containing such a period
can meet m ≡ 0 mod R. Otherwise from a point (m,c) there, all (m+ja,c)
occur for j ≥ 0. Since a divides m, the new first coordinates run
through all sufficiently large multiples of a. Their ω is unbounded,
contradicting the displayed certificate bound at fixed c.

In the remaining components every period increasing m increases c
by a positive fraction of its m increment, uniformly over the finite
list. Bases contribute a bounded additive loss. Components with bounded
m disappear for large m. This proves §1 after reducing the slope and
dividing by d.

## 4. A formulation directly on arbitrary stacks

Fix any finite set of predictors. A predictor is a finite automaton
reading the stack from bottom to top and predicting the next symbol
from its state. On a given push compare the actual new symbol with
that prediction on the current stack. For each fixed finite set of
predictors the theorem applies simultaneously to the number of wrong
predictions of each predictor on every accepting run.

Indeed keep the current predictor state and actual top in control.
A correct push must be reversible from the new control to use only U.
This is automatic for a permutation update with recoverable previous
top. For general predictors use the following encoding. Define a finite
state q to include the actual top as well as the predictor state, and
let F(q) be the state after the predicted push. The directed graph of
F consists of finite trees feeding cycles. Store the start state of
the current correct streak in control. While still in the transient
part, keep the exact offset in control, using **no** stack moves.
After reaching the cycle, push U for each further correct step, tracking
phase in control. To undo, pop U and move one cycle step back while U
is on top. At zero U-height use the stored start and bounded transient
offset. At offset zero the previous push was a mistake or this is bottom.
On a mistake push a charged symbol saving the entire old finite control,
begin a fresh streak at the new state, and on its matching pop restore
the saved control. This simulates the given run exactly and charges
precisely its mistakes. The streak here means the consecutive correct
edges remaining on the current stack, regardless of earlier popped
branches.

One may also exempt a fixed number b of top symbols by keeping the
top b in control, predicting only spills into the lower stack and
retrieving a symbol on a pop when the lower stack is nonempty.
Thus temporary activity confined to that buffer has no cost. In
particular, predicting the last lower symbol forces linearly many
changes between adjacent lower symbols over the push history, even
after any fixed buffering. This counts events throughout the run,
not simultaneously live cells or information bits.

## 5. Remaining obstruction

The order of choices is essential. B depends on the machine, buffer
and predictors. A predictor fitted afterwards to one periodic input
cannot be substituted. A general PDA can incur a positive density of
mistakes. The proof does not convert that cost to a contradiction.
