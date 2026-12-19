# Independent audit of [kk-five-odd.md](kk-five-odd.md)

**[Written proof, audit passed]** The extension from [kk2310.md](kk2310.md) covers every fixed odd positive count with at most five distinct prime factors. The radical reduction and proper-divisor hypotheses apply unchanged. The bounds for the half-turn, the number of lifted sites and the number of hidden blockers use only lower bounds on the primes and the five-factor hypothesis.

For the three hidden orders, the closed-arc count for p≥5 uses nonintegrality of q/p. For p=3 the exceptional odd pair is exactly {5,7}, and the exceptional fixed diameter requires q=5. The fractional-part reduction covers these independently of the visible factors. I reran odd_triples.py and six_support.py successfully. In the one-visible-prime case d=3, the all-odd placement costs at most 24/35 of the circle, strictly less than the available 4/5. With a diameter, all spacing bounds decrease coordinatewise at fixed rank.

Strict alternation remains possible for even counts. The proposed grid criterion is sufficient there and its general validity is left open.
