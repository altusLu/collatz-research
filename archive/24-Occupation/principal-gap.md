# XXIV　T173–T174　只用到 1 的首次到达层给原平方和上界

[总览](README.md) · [正向表示](positive.md) · [迟到倒数和](second.md) · [单根矩](moments.md) · [有限数据](checks/gaps.csv)

本页给出另一个**逐层上界**。只读主环的两个逆像和，或到 1 的首次到达权重，就能控制全部其他点。取
$$
 h_k=\sum_{H(x)=k}\frac1x,\qquad
 D_n=nd_0-P_n(1)-P_n(2)=nd_0-\sum_{k=0}^{n+1}h_k .
 \tag{456}
$$
这里 $h_0=1$，$d_0=\ln(4/3)/2$。$T^n x\in\{1,2\}$ 当且仅当 $H(x)\le n+1$，所以必须多计一层。$P_n(2)=P_{n+1}(1)$。以下的 $D_n$ 为一个数，区别于 [式 (439)](projection.md) 中的投影。

## T173　主环缺额的线性项与平方项

存在绝对常数 $C>0$ 使 $D_n\ge-C$，且对每个 $n\ge1$，
$$
 \boxed{\displaystyle
 \mathcal E_n(2^n)\le\mathcal E_n
 \le C(1+(D_n)_+)+\frac{(D_n)_+^2}{102225496}.}\tag{457}
$$
若没有额外周期，则末项可去掉。无须假设没有逃逸。只使用没有低区计算的版本时，把分母换成 1 仍成立。常数 $C$ 不依赖于 $n$，未作有效数值估计。

**第一步，未入任何环的项。** 令 $\mathcal P$ 为全部环点、$\mathcal N$ 为全部非周期点。设
$$
 a_n=\sum_{y\in\mathcal N}A_n^+(y),\qquad
 t_n=\sum_{y\in\mathcal P\setminus\{1,2\}}P_n(y).
$$
两者非负。由 [式 (432)](budget.md)，$\mathcal P$ 满足 [式 (454)](positive.md) 的稀疏条件。由 (453)–(454) **只在周期点上**求和，
$$
 \boxed{\displaystyle
 a_n+t_n=D_n+c_0-\sum_{y\in\mathcal P}F(y)+O_B((1+n)^{-B}).}\tag{458}
$$
这给出 $D_n$ 的统一下界。不能对整个 $\mathcal N$ 直接加 $P_n$，那会得到无穷大。由 [式 (212)](../22-Balance/transport.md) 知所有非周期点的 $P_n(y)$ 一致有界。由 (453) 也有 $\sup_{\mathcal N} A_n^+\ll1$。于是
$$
 \mathcal E_n^{\rm off}
 \le2\sum_{y\in\mathcal N}(A_n^+(y))^2+2\|F+E_n\|_2^2
 \ll a_n+1 .
$$

**第二步，所有额外环。** 对各个环的 $P_n$ 振幅有统一常数上界。由 [T167](projection.md) 的第一式取 $R=3$，可任意选择一个代表，故对环上任一点与整圈均值的差，只需再加上 $Z_{n,3}$ 的相应振幅。后者至多为 $1+\sum_{x\le3}|\kappa(x)|$，因为每个源在同一环的两点访问次数相差至多 1。这个论证与环长是否小于 $n$ 无关，(441) 第一式的证明对任意有限批环均适用。

若该环总量为 $s$，则 $\max_{y\in O}P_n(y)\le s/\ell_O+C'$，所以环上平方和至多 $s^2/\ell_O+C's$。用 [式 (326)](cycles.md) 后对所有额外环相加，得到
$$
 \mathcal E_n^{\rm cyc}\le t_n^2/102225496+C't_n .
$$
由 (458)，$a_n+t_n\le(D_n)_++C''$，展开平方即得 (457)。取正部不能误读为 $D_n\le0$ 时原量为零。

**与 (221) 的关系。** 仅由 (457)，若能证明 $(D_n)_+=o(\sqrt n)$ 沿一列成立，就有消失上界。还可先用 [式 (380)](moments.md) 或 (448) 得
$$
 \lim_n D_n/n=d_0(1-p),
$$
其中 $p$ 为主分量密度。由 [T110](../23-Internal/bridge.md)，只要沿一列 $D_n/n\to0$ 就能排除所有额外分量，再在 (457) 中删去平方项，得全序列消失。较弱的充分条件仍是开放目标。

## T174　如果主环缺额有界

有更强结论
$$
 \boxed{\begin{aligned}
 \liminf_n D_n<+\infty
 &\ \Longleftrightarrow\
  \left[\text{全部到 1，且 }
   \sum_{H(x)>\tau\ln x}\frac1x<\infty\right],
 \qquad \tau>1/d_0,\\
 &\ \Longrightarrow\quad
 \lim_{n\to\infty}\mathcal E_n
 =\sum_{y\ge3}\left(\lim_{n\to\infty}P_n(y)\right)^2<\infty .
 \end{aligned}}\tag{459}
$$
第一行对任意一个上述 $\tau$ 都有效。没有主张原判据 (221) 足以推出这里的有界性。

**证明。** 若下极限有限，由上一节先得 $p=1$，再由 T110 得全部到 1。此时取 $A_i=\{1,2\}$，对应 $s_{n,i}=P_n(1)+P_n(2)$。集合首次到达时间 $H_i$ 与 $H$ 相差至多 1。由 [式 (449)–(450)](second.md)，$D_n$ 有有限极限当且仅当给定的迟到者倒数和有限。时限相差 1 可以通过在 $1/d_0$ 和 $\tau$ 之间另取一个常数并使用 (450) 对所有时限的等价来吸收。若迟到和发散，则 $D_n\to+\infty$，不可能仅偶尔有界。

在全部到 1 且缺额有界时，对 (455) 仅看 $y\ge3$ 的部分。$Z_n$ 的一次范数恰为 $d_{n,i}$，因从时刻 $j$ 仍未入主环的源才有贡献。它单调增到可和向量，且在一次范数下收敛。$Y_n$ 在这里的一次范数恰为 $b_{n,i}$，由 (449) 的证明趋零。再加上固定的 $F$ 与平方范数趋零的 $E_n$，得到 $P_n$ 在主环外的平方范数收敛，故可逐点取极限后再求平方和。

## 如何只用有限矩

按 [式 (401)](sharper.md) 取 $N=\lceil2\log_{10}(n+2)\rceil$。在 (456) 的每一层用 $\Xi_k(P^{[N]}_{10})/(1+\epsilon_{N,10})$ 给 $h_k$ 下界。所得缺额上界只比 $D_n$ 大 $O(1/n)$，由 $\sum_{k\le n+1}h_k=O(n+1)$ 及相对误差得出。这里使用同一有限时限内的矩，无需先把有限层换成极限矩。[数据表](checks/gaps.csv) 核对第 0 至 61 层，保留上下端点和严格不交的波动。表内精度不涉及 (457) 的未知常数。
