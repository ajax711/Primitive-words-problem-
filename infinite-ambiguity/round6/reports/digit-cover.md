# A fixed grammar covering all data discrepancies in the four-start family

**[written proof, unaudited]** In [two-sector-example.md](two-sector-example.md) many comparisons coexist on specially divisible inputs. Here a **single** CFL inside Q covers every sufficiently scaled near-square of the indicated form with **any** nonzero data discrepancy, without any congruence condition on the data. In particular switching to unit defects does not fix that obstruction. The flags and separated tails remain important restrictions.

## 1. Format and parameters

Use the binary blocks, start flags and four segments A,B,A',B' of two-sector-example.md §1. The data of a segment are x₀,…,xᵣ with positive even r. The lengths of different segments need not agree in the grammar. Any power is a square aligned A with A' and B with B', by the four-flag argument. Keep the two matched outer recursions for u,u' but use the initial contributions

    P_A=t+λu,    P_B=u,    P_A'=t+λu',    P_B'=u'

with λ=1 or 2. A fixed-ratio wrapper suffices. Choose one radix R=2^b with b=10 or 11. Choose one of two layouts for all segments:

* pair the r edges into r/2 slots, or
* use a single edge at each end and pair the r−2 intervening edges.

Thus an edge joins adjacent data coordinates. A one-edge slot has weight R. A two-edge slot independently chooses weights (8,R/8) or (16,R/16), denoted by bits 0 and 1. For weights w₁,…,wᵣ let Wᵢ be their prefix product, W₀=1. At the start of slot j, numbered from zero, the product is R^j. At the final data position the product is R^m, where m is the number of slots in that segment.

Define Eᵢ to be an offset at data position i, specified below. Generate positive cᵢ as in the previous example:

    x₀ = P + E₀ + w₁c₁
    xᵢ = cᵢ + Eᵢ + wᵢ₊₁cᵢ₊₁      (0<i<r)
    xᵣ = cᵣ + Eᵣ + tag + excess.

Let F(x)=Σ (−1)^i Wᵢ xᵢ and E=Σ (−1)^i Wᵢ Eᵢ. Then P=F(x)−E−R^m(tag+excess). All offsets are bounded independently of r. At each slot start (and also the final position, treated as a terminal slot of index m) put a baseline R. All nonslot positions have zero offset.

## 2. Three distinct low-bit positions and a digit list

Write λ=2^e. Choose distinct α,β in {0,1,2} with β≥e. Choose γ in {5,6}. At every two-edge slot with bit 1 add 2^α to the offset in A-type segments or 2^{β−e} in B-type segments. Use tag λ·2^{γ−e} in A, tag 2^{γ−e} in B and zero in both primed segments. Thus after multiplying B's contribution by λ both tags have coefficient 2^γ.

Choose a sign σ=+1 or −1. For integers s≥1 and h≥0 put excesses 128s and 128h in A and B' respectively for positive sign, in A' and B respectively for negative sign. All other excesses are zero.

Use either plain mode or digit mode. In plain mode make no further changes. In digit mode choose δ in {0,…,b−1} distinct from α,β,γ. In A choose digits d₀,…,d_m between 0 and R−1. Require at least one nonzero digit, with the **first** nonzero digit divisible by 2^δ but not 2^{δ+1}. Add σ(−1)^i dⱼ at the position i starting slot j, including the terminal slot. If the first nonzero digit is terminal require δ<7. The baseline keeps offsets nonnegative. In A' add R at the terminal slot if σ is positive. For negative σ instead add R at the terminal slot in A. This supplies a signed terminal correction of −σR in the A minus A' offsets when lengths agree.

All these choices are finite-state along each list of units. The sign of a digit uses just parity of the data position. As in two-sector-example.md §2, replace each unit's starting offset by the required fixed-length string followed by the wrapping for cᵢ. No matching of bit lists or of segment lengths is imposed across segments.

## 3. Soundness

In a square let m be the common A slot count and l the common B slot count. Write Z_A for the A minus A' difference of F minus the difference of the bit offsets alone, and Z_B likewise for B minus B'. Baseline offsets cancel. Write D₀=Σ R^j dⱼ in digit mode. The identity P_A−λP_B−P_A'+λP_B'=0 requires

    Z_A − λ Z_B − σD₀ =
        2^γ(R^m−R^l) + σ128(R^m s + λ R^l h) − σR^{m+1}.

In plain mode omit both the D₀ term and the last term.

A first A bit disagreement at slot j gives Z_A exact two-adic valuation bj+α: the differing data coefficient inside the slot is divisible by 8R^j, the slot-end products agree, and later terms have higher valuation. For B the first disagreement at j gives λ Z_B valuation bj+β. Without a disagreement that term is zero. In digit mode the valuation of D₀ is bj+δ at its first nonzero slot. Thus among nonzero left terms the least valuation occurs exactly once.

For m≠l the right side has valuation b min(m,l)+γ. This cannot match any possible left valuation, and the right side is nonzero. For m=l the tags cancel. In plain mode the right side is nonzero with valuation at least bm+7, while a nonzero left side has valuation below bm. In digit mode a nonzero left side is mandatory. If any bit differs or the first digit precedes the terminal slot its valuation is below bm. If the first digit is terminal with identical bits on both sides, the valuation is bm+δ < bm+7 by the terminal restriction. The right side in digit mode is always divisible by 2^{bm+7}. This also rules out equality when the right side is zero. Thus every generated word is primitive.

## 4. Coverage

Assume the four segments all have the same r. Assume the baseline data of corresponding segments agree, with arbitrary bounded integral perturbations. Require some unequal corresponding data. Take leading lengths positive, with each noninitial data tail decreasing by successive factors greater than 3000, each first tail position below 1/10000 of its own initial data, and the leading A initial data more than three times the B initial data. Multiply by a sufficiently large scale, or round after scaling. Flags obey the format but otherwise play no role.

Use identical bits for corresponding segments. Some choice of the layout, radix, bits and λ gives a nonzero integer

    Z = F(A)−F(A') − λ(F(B)−F(B')).

Indeed if always zero then varying λ separates the two segment types. Within either type changing one bit changes just the coefficient of the interior data position of that slot. The two layouts cover every index 1 through r−1 this way. Thus only discrepancies at positions 0 and r remain. For those, the two distinct radices give equations Δ₀+R^m Δᵣ=0 forcing both to vanish.

Take σ to be the sign of Z and write |Z|=Q R^m + V with 0≤V<R^m.

* If V=0 and 128 divides Q use plain mode, h=0 and s=Q/128.
* Otherwise use digit mode. Write |Z|=D₀ + R^{m+1} H with 0<D₀<R^{m+1}, using ordinary base-R digits for D₀. If only the terminal digit is nonzero its valuation is below 7 by the excluded plain case. Choose δ from the first nonzero digit. Choose γ avoiding δ and choose α,β avoiding δ as well as each other. This is possible even for e=1 by choosing β first from {1,2}. Take h=1 and s=(R/128)(H+1)−λ, which is positive.

In both cases the identity among P values holds exactly. The plain case can use any legal α,β,γ. For fixed r and bounded discrepancies all excess and offset choices are bounded independently of scale. Backward solution gives positive cᵢ of the given leading scale: the last data dominate the bounded corrections and each preceding position dominates the next times the largest weight 2048. The two B contributions give positive u,u', and t=P_A−λP_B=P_A'−λP_B' is positive by the initial margins. Hence every such data discrepancy is covered.

For a positive unit increase of the first A datum, all corresponding bit lists give Z=1. Use the paired layout. There are 2^r normalized comparison rows because each changed bit modifies just one of the r interior coordinates of the two types. They coexist at unit discrepancy with s,h positive. These rows come from the large matched recursions as in two-sector-example.md §4. This statement concerns the explicit columns, without applying a lemma requiring D-divisible defects to a unit change.

## 5. Limit

This is a fixed sound CFL, not a grammar for Q. Even on this family the argument only guarantees coverage when some **data** disagree. The flags and the other gaps may carry the only discrepancy, and the tail inequalities exclude general inputs. The result prevents treating high common divisibility as essential to the two-sector construction.

**[computational]** [check_digit_cover.py](../scripts/check_digit_cover.py) checks 245,636 signed representations including terminal and plain cases, and all 242 nonzero ternary discrepancy vectors on five data positions. It checks the arithmetic, not arbitrary grammar derivations.
