# XXIV　T455　奇输入的对数相位与高处列的逐点上界

[总览](README.md) · [原短区间](interval.md) · [高处停留表](height-calendar.md) · [代入原量](span-bound.md) · [有理核验](checks/span.py)

设 $2^{32}\le R\le 2^{53}$。取连续 $l$ 步，每个输入都大于 $R$，允许回到以前的点。则其中全部奇输入 $z$ 按出现次数有
$$
 \boxed{\displaystyle
 \sum_{\text{奇输入 }z}\frac{R}{z}\le0.457\,l+668 .}\tag{1199}
$$
这里没有假设该段的奇步总数接近 $l/2$。

## 1　用 665 个奇输入作一次比较

置 $\lambda=\log_2 3$，连续两次奇输入满足 $z'=(3z+1)2^{-b}$，$b\ge1$。故 $\theta=\{\log_2(z/R)\}$ 的增量模 1 为 $\lambda+\log_2(1+1/(3z))$。取 $q=665,p=1054,\eta=10^{-4}$，有
$$
 (p,q)=1,\qquad |q\lambda-p|+\frac q{3\cdot2^{32}\ln2}<\eta .
$$
同一批 $q$ 次奇输入，令 $\phi_i=\{\theta_0+i p/q+\eta\}$，$0\le i<q$。真实相位可写为 $\theta_i=\{\phi_i-\epsilon_i\}$，$0\le\epsilon_i\le2\eta$。过零时相位加 1 只会压低所求量。于是
$$
 \boxed{\displaystyle
 \frac1q\sum_{i<q} R/z_i
 \le\frac{2^{2\eta}}q\sum_{i<q}2^{-\phi_i}
 \le\frac{2^{2\eta}}{2q(1-2^{-1/q})}<0.722.}\tag{1200}
$$
最后一式只用 $e^u\le(1-u)^{-1}$ 以及 $1-e^{-u}\ge u-u^2/2$ 和对数区间。开始相位可以任取。完整块不够时按每点 1 付最后不足 $q$ 个。

设 $b=\lceil l/\lambda\rceil$。只对前 $b$ 个奇输入使用 (1200)，实际不足则用真实个数。若还存在从零编号的第 $i\ge b$ 个奇输入，则 $z_i\ge R3^i2^{-l}$，其余所有项的和至多 $3/2$。所以总和至多 $0.722 b+665+3/2$，给出 (1199)。这种估计不依赖于是否成环。偏移改变时需重算相位增量及实数修正。

## 2　同时限制奇步数和起点位数

沿用 (1196)–(1198)。固定 $1\le n\le F-128$，只保留非例外且 $x<2^{M(n)}$ 的源。把它们在 $n$ 步的倒数列记为 $p_n(y)$。令 $L=\lceil(Q+1)/1.5849\rceil$，
$$
 \boxed{\begin{aligned}
 A(n)&=\frac L3\sum_{i<I(n)}\big(672+0.457(n-J_i)\big),\\
 T^j x>R\quad(0\le j\le n,\ T^n x=y)
       &\quad\Longrightarrow\quad p_n(y)\le A(n)/R .
 \end{aligned}}\tag{1201}
$$
第二行的条件要对计入该 $y$ 的**所有**源成立。若只对一部分成立，则右端上界这一部分。

给定第 $i$ 档和该源的奇步数 $a$，令 $v_a=2^n y/3^a$。对前 $J_i$ 步用 $Z=2^{200}$，其余步用 (1199)，有
$$
 0\le\ln(v_a/x)\le
       \frac n{3Z}+\frac{0.457(n-J_i)+668}{3R}.
$$
因此同一 $a$ 下所有可用整数的倒数和，至多为这个区间的对数长度加第一点的 $1/R$。这里 $nR/Z<1$。又直接用 $\ln(v_a/x)\le n/(3R)<\ln2$，可知 $\log_2 v_a$ 在一个长 $Q+1$ 的半开区间内。同一档的不同 $a$ 相隔 $\lambda$，至多有 $L$ 个。相加就得 (1201)。即使不同时间的实际轨迹已完全重合，源仍按各自倒数保留。
