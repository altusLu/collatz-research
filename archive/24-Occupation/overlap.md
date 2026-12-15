# XXIV　T116　把周期和逃逸放到同一条有限窗口上界

[本轮总览](README.md) · [向量估计](vector.md) · [原式 (220)–(221)](../22-Balance/limits.md) · [有限复算](checks/occupation.py)

定义
$$
 \mathcal D_n=\|P_n\|_{[n]}^2=\sum_{y\ge3}\frac{P_n(y)^2}{r_n(y)},\qquad
 G_n(x,z)=\frac1n\sum_{y\ge3}\frac{V_n(x,y)V_n(z,y)}{r_n(y)} .
$$
这里 $r_n,V_n$ 见 [式 (275)](vector.md)。求和都计入起点、排除第 $n$ 步。$G_n$ 允许两条轨道在不同的时刻命中同一个目标。由于 $V_n\le r_n$，有 $0\le G_n(x,z)\le1$。即使两条轨道在窗口内都不重复，所遇目标本身也可能有短周期。下文一律按 $r_n(y)$ 计权，即使两条轨道都很晚才到该点也一样。

## 1　极限、等价与误差阶

设 $\lambda_R=w_R/x$ 为 [式 (278)](vector.md) 的正权，$I_R=(R/2,3R/2]\cap\mathbb N$。由 (279) 有
$$
 \boxed{\displaystyle
 \left|\frac{\mathcal D_n}{n}
 -\sum_{x,z\in I_R}\lambda_R(x)\lambda_R(z)G_n(x,z)\right|
 \ll\frac{\ln(2R)}{\sqrt n}+\eta(R).}\tag{286}
$$
这是向量平方的展开。原 $P_n$ 取全部源，右边只走实际的有限轨道。令 $C(x)$ 是按异时相交划分的分量，$C_1$ 是最终到 1 的主分量。写 $q_C=d(C)$，$p=q_{C_1}$，$q=1-p$。则
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}\frac{\mathcal D_n}{n}
 =d_0^2\sum_{C\ne C_1}q_C^2,\qquad
 [\text{式 (221) 的消失条件}]
 \ \Longleftrightarrow\ 
 \liminf_{n\to\infty}\frac{\mathcal D_n}{n}=0 .}\tag{287}
$$
这里没有把 $q^2$ 当作 $\sum_{C\ne C_1}q_C^2$。

**证明。** 固定 $x,z$。不同分量无交。同在主分量时只有有限多个主环外的访问，$G_n\to0$。若同属一个逃逸分量，则两条不重复的轨道在固定有限次前移后共用一条尾轨道，窗口内有 $n-O_{x,z}(1)$ 个公共点，各贡献 $1/n$。若同属一个额外周期分量，设环长为 $l$。每个环上点的两次计数分别为 $n/l+O_{x,z}(1)$，分母为 $\lceil n/l\rceil$，$l$ 个点总贡献趋于 1，环外有限段贡献趋零。由此
$$
 G_n(x,z)\longrightarrow 1_{\{C(x)=C(z)\ne C_1\}} .
$$

先固定 $R$ 再让 $n\to\infty$，(286) 右侧主项趋于 $\sum_{C\ne C_1}\lambda_R(C)^2$。对任意分量的并 $A$，由 [式 (200)–(202)](../22-Balance/kernel.md) 用 $1_A\circ T=1_A$，并如 (277) 保留速率，得
$$
 |\lambda_R(A)-d_0d(A)|\ll\eta(R).
$$
常数与 $A$ 无关。对并集可数可加的证明见 [T94 页首](../22-Balance/limits.md)，也可直接取未遇 $[1,2R]$ 的分量之并，此时 $\lambda_R(A)=0$。取差为正与差为负的分量分别求并，故 $\sum_C|\lambda_R(C)-d_0q_C|\ll\eta(R)$。平方和误差也为 $O(\eta(R))$。让 $R\to\infty$ 得极限。因 $q=\sum_{C\ne C_1}q_C$，右侧为零恰当且仅当 $q=0$。由 [式 (198)](../21-Clock/trace.md) 和 (221) 即得等价。若要进一步排除零密度的个别反例，用 [T110](../23-Internal/bridge.md) 的 $q_C\gg1/\min C$。

### 任意慢增长的直接计算版本

在 (286) 中只要 $R(n)\to\infty$ 且 $\ln R(n)=o(\sqrt n)$ 即可。也可以对左边的 $\mathcal D_n$ 只保留 $B_{n,D(n)}$，其中 $D(n)$ 任意趋于无穷，此时 [式 (281)](descent.md) 给出额外误差。两种截断相互独立。

## 2　一个单边界与一个必要校验

记 $L_R=\sum_x\lambda_R(x)$，$s_{R,j}=\sum_x\lambda_R(x)1_{\{T^j x\ge3\}}$。对 $0\le m<n$，分离起点至时刻 $m-1$ 已进主环的源。一对中只要有一个源到时刻 $m$ 已进主环，其 $G_n$ 就至多为 $m/n$。因此
$$
 \frac{\mathcal D_n}n
 \le s_{R,m}^2+\frac mn(L_R^2-s_{R,m}^2)
 +O\!\left(\frac{\ln(2R)}{\sqrt n}+\eta(R)\right).\tag{288}
$$
也可直接用两端较短的主环外长度，上式前两项改为 $n^{-1}\sum_{j<n}s_{R,j}^2$。这两个式子对所有整数轨道同时成立，不采用后续奇偶位的独立性。

反过来，设 $C$ 为固定的非主分量，取 $R$ 充分大。固定 $R$ 先让 $n$ 变大，(286) 中来自 $C$ 的配对就逼近 $\lambda_R(C)^2$。由 (287)，任何声称仅靠截断或除去回访就能使 $\mathcal D_n/n$ 消失的推导都必须能排除这个固定正项。只让 $s_{R,m}$ 对某个有限 $R$ 变成零，仍留下固定的 $\eta(R)$。这也解释了为何有限轨道全部验证成功不能代替消失上界。
