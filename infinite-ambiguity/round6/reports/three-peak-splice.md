# A uniform bound across different central rules and marker triangles

**[written proof, unaudited]** On a family of near-squares with three leading phases, a fixed grammar inside Q can supply only a bounded number of distinct normal lines through central rules with all three cuts independently pumpable. The bound depends on G alone, even when the remaining gaps, the marker count, the central rule and the three cut positions vary as described below. The proof compares different trees at a chain selected by its two **gap indices**, not by a common central rule. Supports and comparison patterns away from the six peaks need not agree.

Consequently, if G generates Q, for arbitrarily large n a single input needs at least n−C(G) independent normals in parses escaping that central condition. This does not exclude arbitrary grammars. In particular equal two-sided growth alone does not give the needed unilateral additions.

## 1. Inputs and interfaces

Use the near-square construction of [parse-inequality.md](parse-inequality.md) with 2n markers, n≥3. Three arbitrary first-half coordinates of q are peaks, repeated antipodally. The other coordinates are fillers. Require the following open conditions before choosing generic integral q.

* The fillers are superincreasing in any order, each larger than 4K times the sum of all smaller ones.
* Each peak exceeds 4K times the sum of all fillers. The three peaks may be arbitrarily close in ratio.

Here K≥1 bounds the positive entries of the protected walk columns. The inputs have gap vector D(N(q,q)+z) with z in a fixed bounded integral box. Choose D sufficiently divisible as below, before the box and N. Use large columns as in [central-rigidity.md](central-rigidity.md), shrinking the fixed positive threshold as necessary. They span a hyperplane containing the space W of equal halves. Its normal f is antisymmetric, is supported on exactly one connected deficient component, and is nonzero throughout that component. We orient by f·z>0.

Use the central rule selected by descending through the child with more than n markers. Call a parse flexible here if its three parts are nonempty in markers, its three seams are actual gaps (no cut before the first marker), and each seam admits independent unilateral additions as in [ordered-cuts.md §1](ordered-cuts.md) at that rule. Use one fixed loop per seam and rule, with lengths bounded by J≥1 depending only on G. These additions can be made at the rule on the central side of any cut below. At a flexible seam the normal is nonnegative by the detour inequality of parse-inequality.md.

## 2. The six peaks

A supported diameter (a paired large column between supported antipodes) is impossible. Each column belongs to one of the three closed arcs of length at most n, so both endpoints of a diameter would be seams. Their nonzero coefficients have opposite signs.

Some peak is supported. Otherwise at the largest supported filler, every contributing large column must pair it to another supported position. Except for its opposite the total available from such partners is at most K times the total length of smaller fillers in both halves. This is less than half its length to leading order. Bounded bases and omitted columns cannot make up the difference for sufficiently small threshold. Thus a supported diameter would be necessary.

The large columns restricted to peaks alone (discard every column meeting any filler) need not span all equal peak halves merely from a fixed scale ratio. To ensure this, **choose the peak ratios first**, avoiding the finitely many peak column spans that miss some equal peak vector. Normalize by the largest peak. Then shrink the filler ratios until K times their normalized total over both halves is smaller than one third the least distance of the chosen peak vector from those spans. This is an open condition, so full genericity and denominator clearing can still be imposed. Make the omitted-column error smaller than another third. The mixed contributions at peaks are bounded by K times the filler total, proving the asserted containment by distance. The restricted f is a nonzero normal of this peak matrix. Two deficient components would cross, hence the supported peaks are connected by peak edges alone.

One supported pair would need a diameter. With two antipodal pairs only the four sides are available. A connected alternating-sign path on three consecutive sides would give the same sign at opposite vertices. Thus all three pairs are supported. Their signs alternate around the circle. Indeed the only other antipodally opposite sign pattern is three consecutive positives followed by three negatives, up to rotation. Of the six positive-negative pairs other than diameters at least five would be needed. In the order 0,1,2 positive and 3,4,5 negative, the crossing pairs (0,4),(1,5) and (1,3),(2,4) already require two omissions. In the alternating pattern the possible links are precisely the six sides. At least five occur.

At least two of the peak vertices are actual central seams. Otherwise the connected peak graph would lie inside one closed part or two parts incident at a single peak seam. In the latter case the antipode of that seam lies in the opposite arc and cannot be reached without a second peak seam (including the case it is itself a seam). In the former case the arc cannot contain all antipodes. All peak seams are positive.

We need three present sides, one from each antipodal pair of sides, whose positive endpoint is a seam. With three peak seams this follows immediately. With two, the third positive peak lies strictly inside one part. Its two negative neighbors cannot both be joined to it unless both lie in that same closed part. In fact they **cannot** both lie there: the other two positive peaks are seams, and the antipode of the interior positive peak separates them on the arc away from it. To see the cut constraint precisely, name the positive peaks x,y,z in cyclic order with z interior. On the forward arc y to x containing z the order is

    y, bar x, z, bar y, x.

The third seam must lie on this arc since its length exceeds n. To keep both resulting arcs of length at most n the seam lies between bar x and bar y inclusive. It cannot equal either negative peak. Therefore at least one side incident with z is missing. Both sides incident with x and both incident with y are present, as at most one side is missing. Each antipodal pair of sides has distinct positive endpoints. This proves the selection claim.

## 3. Grouping parses

Within one input family group flexible parses by the following finite information.

* Record the alternating sign choice and a common five present sides including the three selected sides. Record which three were selected. If all six occur, discard a side outside the selection for this record only.
* For each selected side record the variable at the boundary of the marker chain giving its large pair, choosing the top (before the chain) for a nonwrapping short arc and the bottom (after the chain, before the next branching or terminal rule) for a wrapping short arc. Record the two terminal cut offsets there modulo M, where M is a common multiple of every product v w for 1≤v≤K and 1≤w≤J.

The number C(G) of possible records is bounded independently of n. Indices of the six peaks are fixed for the family, so we only index into a six-element list. The variable is a grammar variable, not a chain description. For gaps i<j the chain spans markers i+1 through j. The two offsets count the b letters already read in gaps i and j at the subtree boundaries. A chain contributing a positive two-sided column cannot require a fictitious prefix before marker 1.

We will prove that each record gives a single normal line. The key is that each selected chord splits the parse into two exchangeable pieces, the variable subtree and its context. One side occupies the short circular arc I between consecutive peaks. It has strictly fewer than n markers. The other, called the exterior of I, contains the central branch. If the short side wraps around the end of the word it is the context, and the central rule lies in the subtree. Otherwise the short side is the subtree. This follows from the descent rule since a marker subtree of size greater than n contains the selected central branching and one of size less than n cannot contain it.

## 4. A single exchange and its complement

Take P,Q in one record and one selected side with positive endpoint x and negative endpoint bar y. Exchange the short pieces between the two parses, keeping the exterior of P in one mixture and that of Q in the other. The central rule need not be the same in these two exteriors. All chains remain intact since we cut at a chain boundary. All other peak sides are on the exterior, and the chain of the selected side is on the short side in both trees.

Write X₀=DN(q,q). Before corrections the two mixed vectors are

    X₀ + Δ + O(1),       X₀ − Δ + O(1),

where Δ is supported at x and bar y. This follows by adding the two vectors, since each terminal piece is used exactly once and only the two boundary gaps are split. Only those gaps may have lost D-divisibility, and both are still divisible by M if D is a multiple of M.

We can restore D-divisibility by **bounded additions**. The mixed parse retains a large column (u,v) at (x,bar y) and a unilateral addition w at x from its own exterior central rule. First add copies of (u,v) to repair bar y. Because its current length is divisible by vw, we can take the number of copies divisible by w, solving modulo D with D divisible by vw. Then repair x by adding w repeatedly. Both counts are bounded for fixed D. The two additions are independent: the central loop wraps its original interface and the column is reinserted on its protected chain. Even if that chain ends at the central rule, the wrapping can be put immediately at the rule after the chain. Retain the additions for further use. This choice of M avoids paying D residue classes in the record count.

For each corrected mixture take a nonzero antisymmetric row g nonnegative on all its independently addable columns (including the unilateral loop) and strictly positive on its vector Y. Existence follows as in [cyclic-transfer.md §2](cyclic-transfer.md): choose D also divisible by the nonzero absolute minors of all projected matrices for fixed n. Otherwise nonnegative integral additions could make a square. Take g from the fixed finite lists of cone generators. In particular if g·Y is bounded above it annihilates every inherited large column by the bounded residual and nonnegative budget argument. In that case the outside deletion lemma of central-rigidity.md §1 makes it proportional to the exterior original normal.

## 5. The common five sides suffice

Fold onto the three positive peaks. A column u eᵢ + v e_{bar j} gives the arrow j → i with multiplier v/u, enforcing gᵢ ≥ (v/u)gⱼ. Choose one large column per recorded side per original and use these same choices in the two mixtures. The five arrows form the complete directed triangle minus one arrow, hence are strongly connected. The unilateral addition at x gives gₓ≥0. Positivity propagates unless all three values vanish. In that case g·Y is bounded since both endpoints of Δ have zero coefficient. Proportionality to the exterior normal would contradict vanishing at x. This argument applies separately to both mixtures.

Every directed cycle therefore has multiplier product at most one. Across the two mixtures the products multiply to one since in each original the ratios telescope using its own normal. Hence every recorded arrow is tight in both mixtures. On the exterior four or five arrows the row g agrees up to positive scale with the exterior normal on the peaks: deleting one arrow from the five leaves a weakly connected graph. The selected arrow comes from the incoming short side. Its tightness in the mixture therefore identifies the ratio of the two original normals at x and y. We need only this pairwise agreement, not agreement at the third positive peak at this stage.

Normalize the two mixture rows separately to value one at x. This preserves the finite-list property. They now agree at bar y too. Their two positive evaluations on the corrected words sum to O(1), since the contributions on Δ cancel. Hence each evaluation is bounded. The observation in §4 implies that the exterior normal annihilates all incoming large columns.

## 6. Recovering the entire normal

For this selected short arc normalize both original normals at x. They agree at bar y, and both annihilate the original Q columns assigned to the short side. Their difference vanishes on the whole closed arc. Indeed a component touching an endpoint propagates zero from there. A component strictly interior is untouched by the exterior, and cannot be deficient in the full Q graph because it contains no antipodal pair. Thus it too forces zero.

Repeat for the other two selected arcs. Each fixes the ratio between a different pair of the three positive peaks, so the normalizations are consistent after a single global rescaling. The three closed arcs and their antipodes cover the circle. Antisymmetry now gives equality everywhere. This proves the claimed grammar-only bound.

For G generating Q, use the common positive witness for n independent normals from [phase-links.md §4](phase-links.md), with all n positions as peaks in that earlier argument (block spacing one), or apply the same finite-box argument directly to [parse-inequality.md](parse-inequality.md). The present scale and genericity conditions are open and can be imposed before this argument. At most C(G) members of an independent family can have flexible representatives. Thus at least n−C(G) cannot have any such representative on that input.

## 7. Limit

This removes the need to hold the central triangle, production or filler comparison pattern fixed in the flexible case. It does not force any parse to be flexible. A rule can lack unilateral loops, or have a zero-marker exterior or an initial boundary. A supported diameter is another way the flexibility condition can fail. The new exchange specifically spends a one-sided addition to repair residues and to orient a dual row. Discarding that hypothesis without replacing both uses is unjustified.

## 8. Stronger version without a central hypothesis

**[written proof]** The bound extends to all parses satisfying both of the following properties, with no central rule, triangle or seam requirement.

1. There is no supported large diameter.
2. There is an independently addable column p on the peaks alone with f·p>0. Here one can use any actual protected column, or a separately insertable unary-flank loop at a chain variable, keeping the variable available on reassembling the chain. For the latter use bounded witnesses as explained below.

Indeed §2 through the six-cycle conclusion used only property 1. Select any five present sides and one of these per antipodal pair. There is always such a choice. Extend the record as follows.

* Record the two integer entries of one large column on each of the five sides, in cyclic index order. This fixes the oriented peak normal up to positive scaling by connectivity and the sign choice.
* Record the six entries of p and, for each selected cut, whether its insertion site travels with the short piece or its exterior. A loop at the separating variable itself may be assigned consistently to the chain whose protected site it uses. Occurrences of that variable at the interface are retained. For arbitrary separately inserted loops, the possible ratios of peak normal entries are finite in terms of K by the five-edge tree. Therefore for each variable, placement on the six peaks (allowing a zero flank), orientation and ratio choose just one strict witness if any exists. A zero flank before the initial marker must remain zero. These finitely many witnesses bound p independently of n. A loop attached to a passive unary-only subtree can instead be counted via an actual progression column when available. We require insertion independent of changes to the chosen large columns.
* Replace M by a common multiple of the nonzero absolute determinants of all six-by-six matrices of five such side columns and a strict p, over the finite choices. D is divisible by this M and by the projected minors used for separation. Record the same cut variables and offsets modulo the new M.

The record count is still bounded solely in terms of G. In either mixture the five recorded columns are unchanged numerically and p is available because its side of the cut was recorded. The five columns are independent by leaf elimination on a tree. Their common perpendicular on the six peaks is the peak normal, so adjoining p gives an invertible integral matrix B. For each mixture the only errors modulo D are on the two endpoint peaks and divisible by M. Choose the integer representative r of the needed correction at the six peaks with entries in [0,D). Then B⁻¹r is integral by the determinant choice. Reduce its entries modulo D to get bounded **nonnegative** multiplicities. This repairs divisibility using just the six available columns, without unilateral seam additions.

For the separating row g of a corrected mixture, divide its entries at the three positive peaks by the corresponding positive entries of the common peak normal. These ratios are nondecreasing along all five arrows. Strong connectivity makes them equal **without assuming a sign**. Antisymmetry gives proportionality on all six peaks. The scalar is nonnegative by the strict p, and zero is impossible by the same bounded-budget and outside deletion argument as in §5. Thus the two rows can again be positively normalized to agree at the selected endpoints. The cancellation in §5 and recovery in §6 finish the proof.

In particular, on one input requiring n independent normals, all but a grammar-bounded number of those lines must escape through a supported diameter or the absence of a strict independent addition confined to the peaks. For a diameter-free escaping parse, every actual protected peak-only column is tight and every separately insertable b-only loop confined to peaks as above must have zero cost (negative cost is excluded by parse-inequality.md). A strict comparison can still involve the smaller gaps. No conclusion that such a loop must exist follows from the strict inequality on the full word.

## 9. Arbitrary fixed peak count, including diameters

**[written proof]** In fact for each fixed k≥1 there is a bound C(G,k), independent of n≥k, for the number of normal lines admitting a parse with a strict peak-only addition as in §8. Use k leading phases and repeat them antipodally. Their ratios are generic. Make the total filler length sufficiently small relative to the peak scale, then use full genericity as before. No superincreasing order among the fillers is needed. There is **no diameter restriction**. This statement concerns the family with those k peak locations fixed at each n, not a sum over all choices of k locations.

### Choosing the peak matrix

Work on the 2k peak coordinates. Let V denote equal peak halves. We can choose a set T of large peak-only columns so that

    V ⊆ span T,
    g perpendicular to V and gT ≥ 0  implies  gT = 0.

For the first assertion use the distance argument of §2. For the second, for every possible T choose finite rational generators (including lineality signs) of the cone on the left. Normalize them to unit norm and let τ be the least positive evaluation of one of these generators on a column of its own T, taking 1 if none. This is finite data fixed for G,k since column entries are bounded. For counting multiplicities below, keep the actual chain locations, whose number is bounded for fixed n,G.

Use N and D as before. Choose more disjoint intervals [a,b] of positive normalized sizes than the bound on the number of columns. Take the largest b small enough for the distance argument, and for each interval take a so small that the total norm of peak-only columns at multipliers below aDN is less than τbDN/4 (counting multiplicities in that norm bound). Take fillers so small that all mixed peak contributions together are less than τbDN/4 for **every** interval, also keeping the earlier distance margins. These strict inequalities can first be set with largest leading peak normalized to one, then all leading lengths and interval endpoints scaled together to clear denominators. Full genericity is imposed in the resulting open region before clearing. In each parse use an interval containing no normalized multiplier and take T at threshold bDN. A generator has bounded evaluation on the actual peak vector by antisymmetry. Its evaluation on the T part is nonnegative, and if positive is at least τbDN, impossible by the omitted bounds and bounded residual. This proves both properties. Choose the full-graph large threshold smaller than every b and sufficiently small for full genericity. Thus all T columns are also large in the full graph.

The strict addition forces f restricted to peaks to be nonzero. As in §2 the T graph has one deficient component, with vertex set exactly the supported peaks. In particular T has rank 2k−1. Every antisymmetric row nonnegative on T restricts on the peaks to a multiple of f there. A strict peak addition p makes [T,p] full rank and determines the sign of this multiple.

### Covering by short arcs

Choose a spanning tree of the deficient component. For every tree edge choose the shorter closed arc between its endpoints, breaking a diameter tie by the nonwrapping arc. The arcs and their antipodes cover the circle. Otherwise choose a point outside the finite closed union, avoiding all vertices. The point and its antipode divide the supported peaks into two nonempty halves. Every chosen arc avoids both points, so no tree edge joins the halves, impossible.

### Repeating the exchange

Record the sign choice of the peak normal, the numerical set T, the tree and p, and for every chosen cut the following data.

* Take the variable at the appropriate chain boundary as in §3, and record its two offsets modulo M. For a diameter use the top, assigning the whole chain to the nonwrapping subtree.
* For each distinct numerical T column retain one actual large occurrence, and record which side of this cut supplies it. Do the same for the strict addition. In a mixture each required column is therefore still available, even if a singleton could originally be supplied at several sites.

All records range over a set bounded in terms of G,k. For a separately inserted strict loop the finite witness argument still works since T has finitely many possible normal lines for fixed k. Use as M a common multiple of the nonzero maximal absolute minors of all possible [T,p]. As before D is divisible by M and by the relevant projected minors.

Exchange at each cut separately. The two boundary errors, both at peaks, are divisible by M. An invertible minor of [T,p] repairs divisibility modulo D by bounded nonnegative additions exactly as in §8. Any separating row for a mixture is nonnegative on T and p. By the two properties above, it agrees on the peaks with a nonnegative multiple of the common oriented peak normal. The multiple cannot vanish, by the bounded-budget observation and the outside deletion lemma (valid also at a diameter). Consequently the complementary rows can be normalized to the **same peak restriction**. Their evaluations sum to O(1), so both are bounded. Apply §§5–6 at each cut, using the common peak normalization throughout. The covering argument gives equality everywhere. This proves the claimed bound.

For fixed k, one word requiring n independent lines now has at least n−C(G,k) lines with **no** parse offering a strict independent addition on the peaks alone. This includes lines vanishing on all the peaks, a serious limitation: that subspace already has dimension n−k. The argument does not bound C(G,k) uniformly in k, nor force the strict cost to be localized on the chosen large coordinates. In particular substituting k=n does not give a contradiction.

**[computational]** [check_three_peak_splice.py](../scripts/check_three_peak_splice.py) enumerates 14 signed connected six-peak patterns without diameters and checks 432 modular corrections, with nonunit weights. The graph and correction counts refer to the three-peak case only.

The same script checks the §9 circle cover on all 8,038 noncrossing spanning trees on 2, 4, 6 and 8 circular vertices. These tests do not verify the grammar argument.
