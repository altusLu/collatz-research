# Primitive frequency sieves at two stopping horizons

[Independent review and references](REVIEW.md) · At the matched deadline the review also derives a ten-block saving of 0.05504. Jha’s Lemma 4 at order two is the fourth Fourier moment recurrence here.

**Research note B · 15 December 2026.** See the [proof including the spacing argument](assets/25-Inverse/sieve.md) and [reproduction instructions](CHECKS.md). This note records the hypotheses needed for a matched comparison.

## Count

Fix an integer $b$ coprime to 6. On odd inputs the shortcut map is $(3x+b)/2$. Write $A_i(x)$ for the number of odd inputs before time $i$. In any interval $I$ of length at most $2^m$ count positive integers satisfying

$$
(\log_2 3) A_i(x)-i\ge-D\quad\text{for every }0\le i\le L.
$$

T570 states $N(I,L,D)\ll 2^{(1-\eta)m}$ uniformly in the interval location, under the following regimes.

|Horizon|Allowed deficit|Saving|
|---|---|---|
|$m+\lfloor m/14\rfloor$|$0\le D\le m/10^6+3$|0.0536184|
|$m+\lfloor m/3\rfloor$|$0\le D\le L/65536+2$|0.06603|
|$m+\lfloor m/3\rfloor$|a fixed nonnegative $o(m)$ envelope|0.066048|

For $b=1$ the first line bounds sources in the $m$-th dyadic block that fail to descend to $2^{\lfloor0.999999m\rfloor}$ by the shorter horizon. Before this stopping time the cumulative additive correction is exponentially small. The comparison in [rStation 102, equations (5)–(7)](https://rstation.ai/problems/collatz/papers/102) uses the same short horizon. The saving quoted there is about 0.05289348. A downstream estimate for landing distributions would need a separate argument.

## Proof guide and checks

The sieve conditions on block lengths, the total number of odd steps and the stopping position. Track both ends of a single integer difference while summing the primitive frequency mass. Replacing later bits by independent tosses would remove the dependence under study.

For the four-block calculation see [the primitive layer recursion](assets/24-Occupation/primitive.md) and [the numerical certificate](assets/24-Occupation/primitive-test.md). For fourteen blocks see the exact 81-cell calculation in section 4 of the main proof. The finite checker uses rational inequalities rather than rounded exponents.

The spacing step uses an auxiliary-polynomial argument. The present proof gives no computable threshold for the onset of the asymptotic bound. A finite sweep cannot be joined to this estimate without an effective transition.
