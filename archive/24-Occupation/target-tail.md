# XXIV　T300　全部有限未达尾的相对比较与普通起点的平方和上界

[总览](README.md) · [普通样本](target-uniform.md) · [固定截停分布](rate-gate.md) · [有符号检验](critical-finite.md) · [原平方和](deficit-square.md)

固定 $\mu=1/128$ 或 $1/65536$，$g=0.046$ 或 $0.0571$。先用普通样本 $\lambda_X^0(x)=d_0\,1_{\{x\le X\}}/X$，$X\ge3$ 为整数。也可用 (199) 的 $\lambda_X$。记选定的起点权为 $m_X$，对应误差为
$$
 \epsilon_X=
 \begin{cases}
  (1+\ln X)^{-1/22}&m_X=\lambda_X^0,\\
  \exp[-c\ln^2(2+\ln X)]&m_X=\lambda_X .
 \end{cases}
$$

## 1　不需指定入口集合

对任意 $A\subset B_\mu$ 有
$$
 \boxed{\displaystyle
 |m_X\{x:\psi_\mu(x)\in A\}-\nu(A)|
 \le C\epsilon_X\,\nu(A)+C X^{-g}.}\tag{773}
$$
取小的固定 $\delta>0$ 使 $(1-\delta)(g+\epsilon_\mu)>g$，其中 $\epsilon_\mu$ 为 (663) 的严格余量。在 $b\le X^{1-\delta}$ 的单位入口上用 (770) 或 (771)，再用 (665) 的逐点下界。超过此高度的一切入口由逐点 $O(1/b)$ 及 (663) 总共只付 $O(X^{-g})$。非单位 $b$ 只能从 $2^i b$ 来，普通样本至多花 $C(1+\ln X)/X$ 每点，光滑样本每点至多 $C/X$，由 (663) 的严格余量吸收。固定小尺度调常数。这个界对 $A$ 可以同时使用，不会因测试的分量数量大而增加误差。

取 $s_j=\nu\{H>j+1\}$，再设
$$
 p_j(X)=m_X\{H>j+1\},\qquad
 p_j^*(X)=m_X\{H(\psi_\mu(x))>j+1\},\qquad
 L=\lceil\mu^{-1}\log_2(2X)\rceil .
$$
由 (662) 及 1 也是入口，有 $H=\tau_\mu+H\circ\psi_\mu$，包括无穷情形。故
$$
 \boxed{\begin{gathered}
 p_{j+L}(X)\le p_j^*(X)\le p_j(X),\qquad
 |p_j^*(X)-s_j|\le C\epsilon_X s_j+C X^{-g},\\
 \sum_{j=1}^n|p_j(X)-s_j|
 \ll \epsilon_X\sum_{j=1}^n s_j+nX^{-g}+\ln(2X).
 \end{gathered}}\tag{774}
$$
第二行用 $p_j-p_j^*\ge0$ 及移位的总差至多 $L m_X(\mathbb N)$。上界 $s_j\le (1+C\epsilon_X)p_j(X)+CX^{-g}$ 的方向在充分大的 $X$ 不用损失这段移位。

## 2　没有逆字、入口识别或轨道分量标记的版本

取
$$
 X=(n+2)^a,\qquad a=22\ (\mu=1/128)\quad\text{或}\quad
 a=18\ (\mu=1/65536),\qquad
 p_j=\frac{d_0}X\,\#\{1\le x\le X:H(x)>j+1\}.
$$
$ag>1$。则由 (681)–(683)，对某个绝对常数 $C$ 有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+(1+C\epsilon_X)\sum_{j=1}^n p_j^2\\
 &\quad+\min\left\{
 \frac{((1+C\epsilon_X)\sum_{j=1}^n p_j+C)^2}{102225496},\
                  C n^{-1/10}(1+\sum_{j=1}^n p_j)^{21/10}\right\}.
 \end{aligned}}\tag{775}
$$
由 (774) 逐项上界 $s_j$，平方所增的加性部分为 $O(nX^{-g})$，环质量则用 $nz\le\sum s_j$。两种样本权均适用 (775)，用光滑权时改用对应的 $\epsilon_X,p_j(X)$。这个取样的多项式次数仅为证明选择，并非实际枚举规模的建议。

对任意趋于无穷且 $\ln X=o(n)$ 的样本高度，(774) 更给出
$$
 \boxed{\displaystyle
 p_n(X)\to z,\qquad
 \frac1n\sum_{j=1}^n p_j(X)^2\to z^2.}\tag{776}
$$
第一项夹在 $p_n^*(X)$ 与 $p_{n-L}^*(X)$ 之间，第二项直接用 (774)。即使趋近很慢也成立。这个层面的极限允许取小样本高度，不能把同一个小高度无误差地代入 (775) 的二次回访项。
