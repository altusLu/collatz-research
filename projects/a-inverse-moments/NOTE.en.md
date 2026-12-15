# Fixed odd counts in prime-multiplier inverse trees

[Independent review and references](REVIEW.md) · The pruning comparison allows an order 1/n shift of the log threshold. The separate [Bergman application](BERGMAN.md) combines a known norm identity with the geometric moment estimates.

**Research note A · 15 December 2026.** This statement and proof guide accompanies the [full manuscript](assets/25-Inverse/moments.md) and its [finite checks](CHECKS.md). The asymptotic arguments remain open to peer review.

## Problem and normalization

Fix an odd prime $d$. Put $T(x)=x/2$ for even $x$ and $T(x)=(dx+1)/2$ otherwise. Let $m_{n,a}(y)$ count positive sources that reach $y$ at step $n$ with exactly $a$ odd inputs. Take equal weight on the $d^a$ target residues. For a density $\alpha=\lim a/n$, put

$$
D(x)=-x\ln x-(1-x)\ln(1-x)-x\ln d,\qquad A(t)=\ln(1+e^t/d).
$$

The exact first moment is $\binom na d^{-a}$. The zeroth moment counts the fraction of nonempty columns.

## Statements to audit

T564 states that $\tau_\alpha(s)=\lim n^{-1}\ln\langle m_{n,a}^s\rangle$ equals $\min(sD(\alpha),D(\alpha))$ for $0\le s\le1$. For $s>1$ take the positive root of $A(st_s)=sA(t_s)$. With $u=A'(t_s)$ and $v=A'(st_s)$, the claimed spectrum is

$$
\tau_\alpha(s)=
\begin{cases}
sD(\alpha), & \alpha\le u,\\
s(A(t_s)-\alpha t_s), & u\le\alpha\le v,\\
D(\alpha), & \alpha\ge v.
\end{cases}
$$

T565 gives $M=\lim n^{-1}\ln\max_y m_{n,a}(y)$. The value is $D(\alpha)$ up to $1/d$ and $(1-\alpha)\ln(d/(d-1))$ thereafter. The exponential rate of the number of columns at least $\exp(n(M-\epsilon))$ is $\min(\alpha,(1-\alpha)/(d-1))\ln d$ after the depth limit and then $\epsilon\downarrow0$. This order permits subexponential losses.

## Proof guide

1. Read odd inputs backwards as geometric gaps. Keep the correspondence between residue classes and parity words explicit. A pruned source requires a further digit.
2. Use the finite-group norm estimate in section 2 to control tilted column sums. Extracting a single coefficient requires its own lower bound.
3. In the affine phase of the spectrum combine two word segments of different densities. Check the conditional average in (1529) before applying convexity. The finite harness enumerates small cases of this step.
4. Bound the maximum from both sides by large-order moments. Extract near-maximal multiplicities only after fixing the exponential tolerance.

The [earlier ternary preprint](https://zenodo.org/records/24295035) contains geometric-gap moment results. Compare the multiplier class, the conditioning on $a$ and the near-maximal counting statement separately. No priority claim is made. This note supplies no bound ruling out an additional component.
