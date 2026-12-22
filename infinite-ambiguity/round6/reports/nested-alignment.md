# Self-insertion with prescribed finite observations

**[Written proof, conditional on uniform paired pumping]** Assume G is a binary CNF grammar for Q. Fix **any** sequence of finite monoid morphisms μ₀,μ₁,… on binary words. There exist primitive words T₀,T₁,… of strictly increasing lengths with the following property.

For each i there is δᵢ>0. For every k>i and **every** parse of Tₖ there are at least δᵢ|Tₖ| distinct sites with all of these properties.

* The site tops an actual ancestor loop in that tree, with both flanks positive powers of rotations of Tᵢ.
* At this same occurrence one can insert a fresh loop with both flanks positive powers of rotations of **any** Tₗ for l≥i, including Tₖ itself. At each site one can do this repeatedly, independently at all sites.
* Every such insertion preserves the value of every μ₀,…,μᵢ on the entire word. There is also a fixed code at level i through which these insertions decode to insertions of rotations of the corresponding decoded targets, raised to positive powers.

The site sets for different i need not be disjoint. The finite observations are prescribed **before** choosing the words. The claim does not imply a uniform density as i grows.

## 1. Recording finite observations

First decorate G by the product of μ₀,…,μₛ for some fixed s. At each node record the product-monoid values of the prefix before its yield and the suffix after it, and the value of the yield. At a binary production concatenate the two child values to get the parent value, multiply the parent prefix on the right by the left child value to get the right child prefix, and multiply the parent suffix on the left by the right child value to get the left child suffix. Inherit the other two boundary values. Check terminal values and require identity exterior values at the root, using a fresh start copying the possible root rules. All parses decorate, and induction verifies the recorded values in every parse. An inserted loop at a decorated variable preserves the yield value and thus the entire product. Moreover for its left and right flanks L,R and exterior strings x,z we have
```
                   μ(xL)=μ(x),       μ(Rz)=μ(z).
```
Here μ is any tracked morphism. The equations follow from equality of outer and inner decorations.

We can apply this operation **between** decoding steps. Write H₀=id and Hⱼ₊₁=Hⱼ∘fⱼ. At stage j decorate the current grammar by μⱼ∘Hⱼ, obtaining Fⱼ. Decode by fⱼ using [the contraction construction](simultaneous-loops.md) §1 to obtain the next grammar before decoration. Thus the original observations are retained through earlier layers. Each Fⱼ generates Q, since the codes below preserve and reflect primitivity.

A loop in Fⱼ lifts through any number of preceding layers at the corresponding site. Forgetting decorations is immediate. For each contracted rule expand its shortcuts by witnessing one-child chains and empty-output siblings. For a path in the given tree use the original witnesses. For a fresh loop leave the bottom occurrence unexpanded as a hole with its specified triple. No fresh start can recur on the path. On either flank a closed decoder walk from prefix z reading B and emitting P satisfies
```
                          z B = f(P) z .
```
For nonempty P this makes B a rotation of f(P), since z is a prefix of the first emitted codeword. Morphisms send rotations to rotations, so positive powers of rotations lift as asserted. Distinct retained sites remain distinct. Expanding a fresh context at its own triple keeps the original subtree in the hole, hence changes no surrounding derivations. In particular these insertions preserve every earlier recorded observation. This reasoning also applies to compositions by expanding the contexts with holes before substituting.

## 2. Choosing the sequence

Let Dⱼ,cⱼ,nⱼ,Nⱼ be the [paired pumping constants](uniform-pairs.md) of Fⱼ. Choose Mⱼ≥max(2,Dⱼ,Nⱼ,nⱼ₋₁), omitting the last term at j=0. Use
```
                 fⱼ(a)=a b^{Mⱼ+Dⱼ},    fⱼ(b)=a b^{Mⱼ}.
```
The a markers identify complete blocks in any putative power, proving admissibility. For p≤q let H_{p,q}=fₚ∘⋯∘f_{q−1}, W_{p,q}=H_{p,q}(b), so H_q=H_{0,q}. For fixed p color each q>p by the subset of variables of Fₚ admitting loops on positive powers of two rotations of W_{p,q}. Only finitely many colors occur for this p.

Choose an infinite increasing sequence d₀,d₁,… with gaps at least two such that for each p=dᵣ all subsequent terms have the same color at p. Indeed choose the next term from the current infinite set and retain an infinite monochromatic tail for its coloring. Put Tᵢ=W_{0,dᵢ₊₁}. The skipped first index provides a preceding grammar even for i=0.

## 3. Using both paths at one occurrence

Fix i<k. Write p=dᵢ, j=dᵢ₊₁, q=dₖ₊₁. Contract and decorate the given parse successively up to Fⱼ. The resulting word W_{j,q}=fⱼ(Z) has |Z| markers for Z=W_{j+1,q}. As q≥j+2, |Z|≥Mⱼ₊₁+1≥nⱼ. All gaps meet the lemma's congruence and size hypotheses. We obtain at least cⱼ² Mⱼ |Z| actual b-loop tops. Since Tₖ=H_{j+1}(Z), we may take
```
             δᵢ = cⱼ² Mⱼ / max(|H_{j+1}(a)|, |H_{j+1}(b)|).
```

Lift these paths to Fₚ. Each top variable belongs to the color of j at p. By construction this is also the color of every dₗ₊₁ with l≥i. Thus the **same Fₚ occurrence** admits fresh loops for W_{p,dₗ₊₁}. Lifting to G gives the desired periods and preserves the observations through p≥i. The promised code is Hₚ. For a fixed i all insertions can be done in Fₚ before lifting, so even the simultaneous result lies in Hₚ(Q).

## 4. Consequence for short factors

At each stage i also track in Fᵢ the finite observation of the first and last t letters of the **decoded** string (or the entire shorter string), with multiplication by truncated concatenation. Here t=i+Bᵢ, where
```
                Bᵢ = ∑_{h<i} max(|fₕ(a)|,|fₕ(b)|).
```
This is known before choosing fᵢ. Lift the self-insertion from Fₚ to Fᵢ. Write the Fᵢ source as xyz with y the site yield, and the fresh flanks as L',R'. Each flank is at least as long as xyz. The equations of §1 at this stage imply that the last t letters of x agree with those of L' and the first t letters of z agree with those of R'. Both exterior strings must have length at least t since otherwise the truncated lengths would change. Equality of the decorations also gives equality of the truncated prefixes of L'yR'z and yR'z (yield followed by suffix), and of the truncated suffixes of xL'yR' and xL'y (prefix followed by yield). Using the exterior agreements just proved, the first t letters of L' therefore match those of yz and the last t letters of R' match those of xy. Each rotation agrees with the source to radius t at its own cut.

For one lift by f, an input cut is at the boundary after all emitted codewords plus the length of its unfinished prefix u. At the corresponding boundary the coded source and coded periodic rotation agree to at least the previous radius on both sides by nonerasure. The closed-walk equation shifts the rotation by precisely |u|, and the actual cut shifts by that same amount. Thus the guaranteed radius drops by at most max(|f(a)|,|f(b)|). Summing over the i lifts leaves radius at least i in G at both cuts. Write L,R for the final flanks.

In particular for L,R with exponents r,s the new circular word has exactly (1+r+s) times the original count of each factor of length ≤i+1. Assign factors to their starting positions. Each starting position in an inserted block reads as on its own circle until it crosses the block end, where the next i letters agree with its continuation. This remains true if the second insertion is encountered within i steps, by first inserting the right block and then the left. The original positions likewise retain their factors.

Exact rotations at both cuts would give Tₖ^{1+r+s}, forbidden by G. The finite observations and local matches do not establish that equality. In particular the radius was fixed before choosing the long repeated blocks, so a bound requiring unique neighborhoods in Tₖ cannot simply be substituted for i.
