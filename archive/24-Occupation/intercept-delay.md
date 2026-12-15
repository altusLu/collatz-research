# XXIV　T517　只在约六分之一 n 个目标上查斜率，半截距另用同一张表

[总览](README.md) · [窄区间](column-strip.md) · [大截距](intercept.md) · [单层](intercept-energy.md) · [有理逼近](ring-floor.md) · [整数间距](logarithms.md)

本页换取更少目标，代价是逆字比原时限深。整个判定仍只用一个字长。对 $\ell\ge1$ 取 $a_\ell$ 使 $3^{a_\ell}<2^\ell<3^{a_\ell+1}$，置
$$
 \boxed{\begin{aligned}
 k_\ell&=\min\{k\ge1:\ 2^{k\ell}>2\cdot3^{ka_\ell}\},\\
 N_0(n)&=n+\max_{1\le\ell\le n}\ell k_\ell,\\
 N\ge N_0(n)&\quad\Longrightarrow\quad
       n C_n\le\sum_{\ell_O\le n}\sum_{y\in O}P_n(y)^2\le W_N^* .
 \end{aligned}}\tag{1385}
$$
第一项用 (1371) 的下界证明。若 $T^n x$ 在长 $\ell\le n$ 的环上，则接下来的 $N-n$ 步有至少 $k_\ell$ 整圈，一圈斜率至多 $3^{a_\ell}/2^\ell$。每一步修正非负，故 $\Delta_N(x)>\ln2$。从 $n$ 到 $N$，这些源的终点只在各自的环上作同一次置换，倒数不变。因此全部原有平方都在 $W_N^*$ 中。这个论证没有乘时间比，也没有从一环的平均扣除量推出每一步的扣除下界。

## 1　对 (221) 的直接上界

令 $W(n)$ 为 (1376) 的越界区间，$n\ge3,\ N\ge N_0(n)$。由 (1377) 得
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll n^{-0.06603}
       +\left(\max_{y\in W(n)}\frac{J_N(y)}{2^N y}\right)^{0.132}
       +\frac{W_N^*}n .}\tag{1386}
$$
$W(n)$ 只有 $n/6+O(1)$ 个目标，均为模 3 等于 2 的点。$W_N^*$ 由正代表的整数比较 (1379) 得到，仍要筛查可能很多的字。若只希望得到消失的充分条件，可用 $O(n)\,1_{\{\mathcal A_N\ne\varnothing\}}$ 替换最后一项作为整个上界中的费用，理由是名单为空时没有长至多 $n$ 的非主环，非空时 $\mathcal E_n\ll n^2$。不能把 $W_N^*$ 本身当作 $O(n^2)$，其上界按 $N$ 计。

## 2　沿预定子列只需二次深度

取互素的 $u,v$，$|u/v-\log_2 3|<1/v^2$，按 (615) 有无穷多组。则
$$
 \boxed{\begin{aligned}
 N_0(n)&\ll n^{11}\quad\text{对全部 }n,\\
 n=\lfloor v/2\rfloor&\quad\Longrightarrow\quad
              N_0(n)\le n(2v+2)\ll n^2 .
 \end{aligned}}\tag{1387}
$$
第一行只在估深度时用 (434)，$k_\ell\ll \ell^{10}$。第二行对 $1\le\ell\le n$ 有 $a_\ell\le\ell<v$，$|v\ell-u a_\ell|\ge1$，所以
$\ell\ln2-a_\ell\ln3\ge(\ln2)(1/v-a_\ell/v^2)\ge(\ln2)/(2v)$。取 $k=2v+1$ 确保严格大于。上界本身可直接用 (1385) 的整数定义，不需要逼近常数。

沿这条子列，若能在一个无界子序列上同时证明空名单和 (1386) 中的窄区间最大值消失，就得到 (221)。反向，若全部到 1，名单永远为空，且任取 $N\ge n$，该最大值由 (1375) 一致趋零。这里未把二次深度的尾字看作新的独立随机位。
