# Independent audit of [odd six-prime counts](kk-six-odd.md)

**[Written proof with finite cases, audit passed]** For each fixed positive odd marker count with at most six distinct prime divisors, the primitive-word slice is context-free. The marker identity and reduction of prime powers use the audited earlier results.

I checked the new support argument. Odd circumference makes the edge coefficients unique. In the covering-pair comparison, deleting four intersections cannot separate two components each meeting both sides. A detached three-site line consumes both exceptions of the opposite direction and leaves an exception with equal backgrounds, a contradiction. Pairing the four supports then yields the claimed single exceptional line. Projecting away from it and lifting in distinct coordinate values forces either disjoint hidden supports or too many blockers. The uniform-class argument also allows visible blockers.

I checked the arc counts and the transfer of the two-grid proof. Distinct layers exclude integral start separation in the rescaled circle. I rebuilt and ran five_orders.cpp. All five rows passed, including the 1875 and 5000 new cases for order eleven.

The proof leaves even counts with six distinct prime factors and unrestricted Q open.
