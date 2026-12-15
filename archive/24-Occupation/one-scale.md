# XXIV　T206　T28、T58 和第三档在单个原尺度上的共同极限

[本轮总览](README.md) · [完整分量比较](prefix-labels.md) · [T58 原事件](../18-Front/pairs.md) · [T77 第三档](../21-Clock/third.md) · [式 (221)](../22-Balance/limits.md) · [均方差](one-moment.md)

取 $N=i-1$，$k_i=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。在 $[1,2^N]$ 的所有同前缀有序对中等权，含自配对。写 $p=d(C_1),\ q=1-p,\ \beta=(1-\log_2(3)/2)^{-1}$，$b_i=\lfloor\beta i\rfloor$。本页也适用于 $0\le k_i\le(1-\epsilon)N$ 的任意序列。

* $I_i^+(t)$ 是原时限 $t$ 下，首次到 1 超时指标的**类内方差对类的平均**。
* $J_3(i)=\mathbb E|Q_i(x)-Q_i(x')|/2$ 是 [式 (181)](../21-Clock/third.md) 的原第三档，不改权重、奇目标上限及窗口。
* $D_x=h_i^{-1}\sum_{j=b_i}^{b_i+h_i-1}(1_{\{T^j x\equiv3\ (4)\}}-1_{\{T^j x\equiv0\ (4)\}})$。令 $U_i(\xi)=\Pr(D_{x'}<1/8,\ D_x-D_{x'}\ge\xi)$。

对任意 $h_i/\sqrt{i\ln i}\to\infty$、固定 $0<\xi<1/8$ 有
$$
 \boxed{\begin{aligned}
 \lim_i I_i^+(5i)=\lim_i I_i^+(b_i+h_i)
 &=\lim_i J_3(i)=\lim_i U_i(\xi)=p q,\\
 \lim_i\{J_3(i)+J_3(\lfloor0.89i\rfloor)\}
 &=\lim_i\{U_i(\xi)+U_{\lfloor0.89i\rfloor}(\xi)\}=2p q .
 \end{aligned}}\tag{533}
$$
于是 [式 (188)](../21-Clock/coupling.md) 中夹逼的**上端**是确切极限。按 [式 (178)](../21-Clock/constant.md)，若 $\mathcal B_K/K\to b$，第一行的共同极限等于 $(b/d_0)(1-b/d_0)$。该 $b$ 的存在已证，$b=d_0$ 仍待证。

## 1　把有限窗口按真实边缘比较

给定类后的两次独立抽样使方差等于有向分歧概率。永久标签的有向分歧率是 $\langle\pi_c(C_1)(1-\pi_c(C_1))\rangle=pq+O(N^{-\gamma})$，由 [式 (530)](prefix-labels.md)。由 [式 (174)](../21-Clock/renewal.md) 固定低截点再增大，$b_i+h_i$ 和 $5i$ 的主分量迟到率都是 $o(1)$。两端各自原样均匀，用并集界即可把永久标签换成有限时钟。由 (181) 对第三档作同一比较，其 $w_i\asymp i^{3/5}$ 也满足有限迟到的要求。

对 $U_i(\xi)$，在主分量内，首次到 1 以后的模 4 记分逐步为零。因而 $1_{\{x\in C_1\}}|D_x|\to0$ 依概率成立。对非主分量，由 [式 (105) 前的逐点估计](../18-Front/pairs.md) 和 [式 (83)](../18-Front/height.md)，除 $o(1)$ 的质量外，
$$
 D_x\ge 2/\log_2(3+1/32)-1-o(1)>1/4 .
$$
两端同时好时，$U_i(\xi)$ 的事件恰是 $x'$ 在主分量、$x$ 在非主分量。两端都在主分量时，正的固定阈值 $\xi$ 排除了误计。两端都在非主分量时，伴点达不到低分条件。于是得到 (533)。这里不要求各分量自身的记分极限存在。若改用负号，1 出发的记分不再逐步为零，不能这样替换。

## 2　直接接回消失上界

设 $B$ 为 (533) 第一行任一极限。由 [T110](../23-Internal/bridge.md) 有 $p\ge c>0$，由 [式 (466)–(468)](first-pairs.md) 得
$$
 \boxed{\begin{aligned}
 0\le W&\le3d_0^2q^2\le C B^2,\\
 \lim_n\mathcal E_n^{\rm off}/n&\le C B^2,\qquad
 \lim_n\mathcal E_n^{\rm cyc}/n^2\le C B^2/(2\ell_*),\\
 [\text{式 (221) 消失}]
    &\ \Longleftrightarrow\ B=0,\qquad \ell_*=102225496 .
 \end{aligned}}\tag{534}
$$
上界里的 $C$ 没有数值化。甚至仅求一个尺度序列的下极限为零就够，两个原尺度无须配对。只见二次项不存在仍不够，消失需同时排除逃逸。

**剩余问题的方向。** 现已证明不同前缀的主分量比例彼此接近，即 [式 (532)](prefix-labels.md)。要使 T28 类内方差、T58 的事件和 T77 的第三档消失，还必须证明这些彼此接近的比例都趋于 1。若有非主分量，长前缀下得到的是稳定的正共存率。把这两种方差互换会错误地得到式 (221)。
