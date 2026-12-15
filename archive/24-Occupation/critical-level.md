# XXIV　T332　首次到 1 的压缩代数与正项质量

[总览](README.md) · [单点常数](critical-row.md) · [实际压缩步](critical-map.md) · [入口误差](critical-source.md) · [代际上界](critical-deficit.md)

对每个 $h\ge0$，令
$$
 \mathcal G_0=\{1\},\qquad
 \mathcal G_h=\{y\in\mathcal P:V(y)=h\}\quad(h\ge1).
$$
用 $H$ 表示首次到 1，$V$ 为 (757) 的压缩步数。定义主环逆字行在上界 $L=h$ 的一阶矩与极限
$$
 \boxed{\begin{aligned}
 A_{n,h}&=\sum_{\substack{H(x)=n\\ V(x)\le h}}\frac{h+1-S_n(x)}{x},
       \qquad A_h=\lim_n A_{n,h},\qquad A_{-1}=A_{n,-1}=0,\\
 Z_h&=A_h-A_{h-1},\\
 Z_{n,h}&=A_{n,h}-A_{n,h-1}
    =\sum_{\substack{H(x)=n\\ V(x)<h}}\frac1x
       +\sum_{\substack{H(x)=n\\ V(x)=h}}\frac{1+g(x)}x ,\\
 |Z_{n,h}-Z_h|&\ll (h+1)\eta(n)\quad(n\ge4h).
 \end{aligned}}\tag{851}
$$
原因是 $S_i^-=S_n(x)-S_{n-i}(x)$，故由 (757) 有 $V=\max_{0\le i\le n} S_i^-$ 及 $V-S_n=g$。第一行正是 (846) 的 $J_n$，在相邻上界作差便得。$Z_{n,h}$ 已写成一个**完全正项**的有限量。任何一次过早的 1 都不能入和。

## 1　每一代确实由固定临界行组成

对 $h\ge1$，有
$$
 \boxed{\begin{aligned}
 \sum_{\substack{y\in\mathcal G_h\\H(y)=j}}\frac1y
       &\ll_h(1+j)^{-3/2},\\
 Z_h&=\sum_{y\in\mathcal G_h}W(y),\\
 \sum_{\substack{H(x)=n\\ V(x)=h}}\frac1x
       &=\sqrt{\frac2{\pi n}}Z_h+O_h(n^{-3/2}).
 \end{aligned}}\tag{852}
$$
最后一行对 $h=0$ 也成立，$Z_0=A_0$ 另由主环行定义。若 $y\in\mathcal P$ 且 $H(y)=j$，正向各非空前缀严格为正，故从 1 逆读到 $y$ 时在最后一位才第一次达到 $h=V(y)=S_j(y)$。相反，逆向首达 $h\ge1$ 且正向首次到 1 时，正向各前缀严格为正，随后在 1 交替，故 $y\in\mathcal G_h$。首行于是只须用 $L=h-1$ 的主环行第 $j-1$ 层边界质量乘一个有界的奇前驱权比，由 (848) 即得。

最后一行直接在 (848) 中对主环行作相邻上界之差。为证中行，再按 (753) 首个 $\mathcal P$ 点分组，有有限恒等式
$$
 \boxed{\displaystyle
 \sum_{\substack{H(x)=n\\ V(x)=h}}\frac1x
  =\sum_{j\le n}\sum_{\substack{y\in\mathcal G_h\\ H(y)=j}} U_{n-j}(y)
       \qquad (h\ge1).}\tag{853}
$$
乘 $\sqrt{\pi n/2}$。对 $j\le n/2$ 由 (850) 可用 $C/y$ 支配，首行可和。对 $j>n/2$，乘完以后至多
$C_h\sqrt n\, n^{-3/2}\sum_{i\le n/2}(i+1)^{-1/2}=O_h(n^{-1/2})$。两种求极限方式相等，得中行。此时每一代是由实际正整数产生的，不是把压缩步的耗时独立重抽。

$Z_0>0$ 也可直接验证。逆向先取两个 0 到 4，再接 $U_{n-2}(4)$ 的任一字。它不会遇到 1，因为 1 的正向轨道到不了 4，且两步合起来的高度已是 $-2$。故 $Z_0\ge W(4)>0$。把 $W(1)$ 直接按无条件倒数行定义会保留主环重复，得不到这个首达系数。

## 2　一个不可省的权重

如果只取 $V=h$ 的那一列并把 $g$ 换为 0，它会按 $n^{-1/2}$ 消失。若只取 $V<h$，固定 $h$ 时它也消失。恰是第二项的 $g$ 因子补足常数量级。(851) 的好处在于首个量 $Z_{4h,h}$ 已能以快过任意幂的误差读出整代质量，且不必为逐个 $y$ 选择不一致的极限时刻。接下来要比较的是 $Z_h$ 与 $d_0$，并且需要对所有 $h$ 的误差可和。
