# XXIV　T204　不变标签的统一幂次误差和分量总尾

[本轮总览](README.md) · [两个积分](logarithms.md) · [不变均值](../21-Clock/renewal.md) · [首个失败点](descent.md) · [类内分量](prefix-labels.md)

本页有两件用途不同的估计。只问固定分量的极限时均可不追求这里的速率。若要同时估计所有分量的联合概率，就需要检查误差是否能相加。

## 1　将单侧的对数间距补成双侧

令 $\lambda=\log_2 3$。对正整数 $a$ 有
$$
 \boxed{\displaystyle \|a\lambda\|_{\mathbb R/\mathbb Z}\gg a^{-10}.}\tag{527}
$$
取最近整数 $\ell$，只须考虑充分大的 $a$，于是 $a<\ell<2a$。$\ell\ln 2-a\ln 3>0$ 的一侧正是 [式 (434)](logarithms.md)。若 $\Delta=\ell\ln 2-a\ln 3<0$，沿用该页的 $F(x),N=130s,G(x)=(x-3)F(x)^{2s}$，将 $G$ 改成 $(x+1)G$，$D$ 改成 $\operatorname{lcm}(1,\ldots,N+2)$。仍有 $D\le(3.022)^N$ 对充分大 $N$ 成立。负次系数的整除性保留，分母次数没有改变。

写 $G=\sum_j c_j x^j$。$c_0<0$、$c_{-1}>0$，并且
$$
 |c_0|/c_{-1}\le (N+2)/(2N)<1 .
$$
事实上 $x^N G$ 是次数 $2N+1$ 的多项式，全部根计重在 $[2,4]$。两相邻系数的绝对比是这批根的倒数的第 $N$ 与第 $N-1$ 初等对称和之比。每个 $N-1$ 元组还可乘至多 $N+2$ 个不超过 $1/2$ 的因子，且每个 $N$ 元组恰计 $N$ 次。故新常数项给 $Q=D(c_0+c_{-1})>0$。在 $x=-3$ 用原交错系数的绝对和估计 $|c_0|+|c_{-1}|/3$，仍有 $|Q|\le24(3.022\cdot18)^N$。

在两个积分中乘的 $x+1$ 为正且至多 5，仍按 $\ell-2a,\ell-a$ 加权。得到
$$
 I=Q\Delta+Z,\qquad Z\in\mathbb Z,\qquad
 0<I\le10\ell\,\rho^N,\quad \rho=3.022\cdot0.2217 .
$$
现在 $Q\Delta<0$，所以 $Z\ge1$。取满足 $10\ell\rho^N\le1/2$ 的最小正的 130 倍数 $N$，照 T164 第 4 节得 $|\Delta|\gg\ell^{-10}$。只用原来符号的 $Q$ 时，负侧会留下 $Z=0$ 的可能。

## 2　统一的点态速率

对 $0\le F\le1,\ F(Tx)=F(x)$，令 $\phi_F(u)$ 为 $x\le2^u$ 上平均，$p_F$ 为自然均值。则一致有
$$
 \boxed{\displaystyle
 \phi_F(u)=p_F+O((1+u)^{-1/24}).}\tag{528}
$$
由 [T79](../21-Clock/renewal.md)，在 $u$ 附近每次平移 $1$ 或 $\lambda$ 的均值代价 $O(u^{-1/2})$，常数对 $F$ 一致。给定大整数 $H$，抽屉法取 $1\le a\le H$，$\theta=\|a\lambda\|\le1/H$，由 (527) 又有 $\theta\gg H^{-10}$。用至多 $O(H^{10})$ 个带符号的 $\theta$ 可逼近 $[-1,1]$ 中的任意数至 $1/H$。实现每个 $\theta$ 只需 $O(H)$ 次基本平移。取 $H=\lfloor u^{1/24}\rfloor$，所有中间高度仍为 $u+o(u)$。实数截点变长的代价至多 $O(1/H+2^{-u/2})$，故这段的振幅为 $O(H^{11}/\sqrt u+1/H)$。将 [式 (170)](../21-Clock/renewal.md) 的两个积分均换成长度乘 $\phi_F(u)$，净长度系数是 $\alpha=1-\lambda/2>0$，得 (528)。

## 3　整批大最小元分量

令 $G_R$ 为最小元大于 $R$ 的全部分量之并。写 $g$ 为 [T156](cutoff.md) 的指数。则
$$
 \boxed{\displaystyle
 d(G_R)\ll e^{C\sqrt{\ln R}}R^{-g},
 \qquad
 \Pr_{x\le X}(x\in G_R)\ll d(G_R)\qquad (R\ge3,\ X\ge1).}\tag{529}
$$
第二式用 [式 (203)](../22-Balance/kernel.md)。对第一式，用 [T112 的逐段证明](vector.md) 检验不变标签 $1_{G_R}$，将 $x>Q$ 的核尾压到 $\eta(Q)$。由 [式 (200)](../22-Balance/kernel.md) 与自然密度，完整核和为 $d_0d(G_R)$。具体地，$M_A(1_{G_R})$ 随 $A\to\infty$ 趋于自然顺序的核和，因为它是截点加权平均，右端只留下 $L_A$ 的极限。

取 $J=\lceil e^{K\sqrt{\ln R}}\rceil,\ Q=2^J$，$K$ 充分大使尾误差 $\ll R^{-3}$。对 $x\le Q$，若 $x\in G_R$，沿途从未到过 $[1,R]$，所以 [式 (284)](descent.md) 的首次失败证书必出现。用 [式 (412)](cutoff.md) 的预算，所有这些 $x$ 按 $1/x$ 计的总量为 $O(e^{C\sqrt{\ln R}}R^{-g})$，而 $|\kappa(x)|\ll1/x$。得 (529)。若只需任意正的节省，可用 (280) 取 $g_0$。

尾界也说明 $d(G_R)$ 等于相应分量密度之和，可以先取有限个分量，再按 (529) 控制余者。这是由轨道估计得到的可数可加性。
