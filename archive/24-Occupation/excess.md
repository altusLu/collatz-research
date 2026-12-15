# XXIV　T305　原逆像和超过小门槛的总量，含精确常数与单侧误差

[总览](README.md) · [三进制矩](ternary-entropy.md) · [高区间](stopped-shell.md) · [剩余质量](excess-gap.md) · [有限核对](excess-test.md)

令 $0<\theta\le1/4,\ X=1/\theta$，$u=\ln X$，$\eta(u)=\exp[-c\ln^2(2+u)]$。对非负向量记
$$
 \mathcal A_f(\theta)=\sum_{y\ge1}(f(y)-\theta)_+ .
$$
$P_n,Q_n$ 在二范数中有限，故每次只有有限个非零项。记 $I_n$ 为 (784) 的三进制熵。下面的结论对 $n\ge0$ 一致。

## 1　无入口部分的常数

有
$$
 \boxed{\displaystyle
 \mathcal A_{Q_n}(\theta)
 =u+\gamma_{\rm E}-1+I_n+nd_0-\sum_{i<n}\|h_i\|_1
                        +O(\eta(u)).}\tag{787}
$$
从左边减去 $\sum_{y\le X}Q_n(y)$。对第 $y$ 项，这是把质量 $a$ 送到
$$
 (a-1/X)_+-1_{\{y\le X\}}a.
$$
它对 $a$ 是 1-Lipschitz 的，在 $y\le X$ 时绝对值不超过 $1/X$。故 $y\le\sqrt X$ 只花 $O(X^{-1/2})$。对 $Y=2^k\sqrt X,\ k\ge0$，在 $(Y,2Y]$ 用 (786) 代换 $a=\mathscr H_j(y)/y$，$j=\min(n,r(Y))$。全部替换误差 $\ll\eta(u)$。

对 $t\ge0$ 写 $\phi(y,t)=(t/y-1/X)_+-1_{\{y\le X\}}t/y$。以 $3^j$ 为周期逐类把和换成实积分。固定 $t$ 时 $\phi$ 在 $X$ 两侧分别单调，绝对值与在 $(Y,2Y]$ 的总变差均 $\ll t/Y$。故每类的求和误差 $\ll t/Y$，所有类合计 $O(3^j/Y)$，因 $\langle \mathscr H_j\rangle=1$。在所得积分中将 $\mathscr H_j$ 换成 $\mathscr H_n$，每段的代价至多 $\ln2\langle|\mathscr H_j-\mathscr H_n|\rangle$。当 $j<n$ 时用 (784) 求和，否则误差为零。最后把 $(0,\sqrt X]$ 补入积分，同样只花 $O(X^{-1/2})$。此时可直接计算
$$
 \int_0^\infty\phi(y,t)\,dy=t\ln t-t .
$$
例如 $tX>X$ 时先积 $(0,X]$ 的 $-1/X$，随后积 $(X,tX]$ 的 $t/y-1/X$。另一种次序给相同表达式。求均值为 $I_n-1$，加回 (786) 第二行即得 (787)。

## 2　恢复所有已经截停的正源

记
$$
 L'_n=P_n-Q_n=\sum_{i<n}U^{n-i}h_i,\qquad
 B_n(\theta)=u+\gamma_{\rm E}-1+I_n+nd_0 .
$$
则
$$
 \boxed{\begin{aligned}
 \mathcal A_{P_n}(\theta)
   &=B_n(\theta)-R_n(\theta)+O(\eta(u)),\\
 R_n(\theta)
   &=\sum_y[\min(P_n(y),\theta)-\min(Q_n(y),\theta)]\\
   &=\sum_y\min\{L'_n(y),(\theta-Q_n(y))_+\},\\
 0\le R_n(\theta)&\le Cn\theta^g .
 \end{aligned}}\tag{788}
$$
第一式用 $\|L'_n\|_1=\sum_{i<n}\|h_i\|_1$，对各项从总量中扣去门槛以下的部分。这里绝不能先分开两个可能发散的截小和。最后用 $\min(\sum a_i,\theta)\le\sum\min(a_i,\theta)$ 以及 (665)、(663)，
$$
 \sum_b\min(h_i(b),\theta)
 \le\theta\#(B_\mu\cap[1,1/\theta])
    +C\sum_{b\in B_\mu,\ b>1/\theta}1/b
 \ll\theta^g .
$$
因此上侧的误差只用 $\eta(u)$，无需 $n\theta^g$。选 $\mu=1/65536$ 时 $g=0.0571$，选 $1/128$ 时 $g=0.046$。在 $n\theta^g\to0$ 的联合区域，(788) 是**绝对误差**趋零的展开。它允许 $X$ 是充分高次的 $n$ 的多项式。

## 3　越过门槛的点数和质量

令 $N_n(\theta)=\#\{y:P_n(y)\ge\theta\}$。考察 $\theta(1\pm h)$ 处的有限差分，$0<h\le1/2$。因 $\mathcal A$ 凸且递减，左右斜率夹住 $-N_n(\theta)$。用 (788)，误差为 $O(h+(\eta(u)+n\theta^g)/h)$，其中主项来自 $-\ln\theta$。若括号中的分子不超过 $1/4$，取其平方根作 $h$，否则取 $1/2$。减小 $c$ 后有
$$
 \boxed{\begin{aligned}
 \theta N_n(\theta)&=1+O\big(\eta(u)+\sqrt{n\theta^g}+n\theta^g\big),\\
 \sum_{P_n(y)\ge\theta}P_n(y)
     &=u+\gamma_{\rm E}+I_n+nd_0+
             O\big(\eta(u)+\sqrt{n\theta^g}+n\theta^g\big).
 \end{aligned}}\tag{789}
$$
把 $\ge$ 改成 $>$ 也成立，用另一侧导数。第二行是第一行加 (788)。例如 $n=0$，$\mathscr H_0=1$，这时恢复调和部分和的常数 $\gamma_{\rm E}$。

**限制。** 这里包含 1 和 2，$nd_0$ 并不能全算到主环上。若要证明式 (221)，还要确定这项在主环内外如何分配。[下一页](excess-gap.md) 给出保留原截断的单侧估计。
