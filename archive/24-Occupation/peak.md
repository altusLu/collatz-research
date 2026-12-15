# XXIV　T223　按整数高度归一化后的三进制点质量

[本轮总览](README.md) · [有限层极限](joint.md) · [损失](loss-limit.md) · [分量下界](domination.md) · [高处峰值](peak-tail.md)

沿用 [式 (372)](joint.md)。对正整数 $y$，定义
$$
 G(y)=\frac{\mathscr H(y)}y
     =\frac1y\lim_{a\to\infty}3^a\Pr(B_a^*\equiv y\bmod 3^a),\qquad
 g(z)=\frac{1_{\{z\ {\rm 奇}\}}}{3z+1}.
$$
记 $B_y^+=\{x:\exists j\ge1,\ T^j x=y\}$，$\mathcal N$ 为非周期点，$m(y)=d_0d(B_y)$ 为首达权重，$\mathcal L(S)=\sum_{z\in S}g(z)G(z)$。此处 $B_y^+$ 要求**正时间**，与随机几何字的 $B_a^*$ 区别开。

### 1　精确扣除损失

对所有 $y$ 有
$$
 \boxed{\displaystyle
 m(y)=1_{\mathcal N}(y)\,G(y)+\mathcal L(B_y^+).}\tag{573}
$$
若 $y$ 周期，$B_y^+$ 即整个分量，用 (363)。若 $y$ 非周期，令 $G_j=V^j(1/x)$，$V=U(1-g)$ 的记号如 [T138](loss.md)。逐次相减给出
$$
 P_n(y)-G_n(y)=\sum_{i=1}^n (U^i(gG_{n-i}))(y).
$$
每个 $z$ 至多参与一个 $i$，因为第二次到 $y$ 会使其周期。由 (358)，$\sum g(z)\sup_j G_j(z)<\infty$，可逐个 $z$ 取极限，且 $P_n(y)\to m(y)$。证得 (573)。若不先分周期，这个支配就不成立。

### 2　非周期点与周期点分别计量

记 $\Delta_O=\sum_{z\in O,\ z\ {\rm 奇}}\ln(1+1/(3z))$ 为一圈的修正，$O$ 为最小周期轨道。存在绝对常数 $c_0>0$，对每个 $3\nmid y$ 有
$$
 \boxed{\begin{aligned}
 e^{-0.379}m(y)&\le G(y)\le m(y) &&(y\in\mathcal N),\\
 e^{-0.379}m(y)&\le (1-e^{-\Delta_O})G(y)\le m(y) &&(y\in O),\\
 \mathscr H(y)&\ge c_0. &&
 \end{aligned}}\tag{574}
$$
非单位则 $G(y)=0$。证明时在 $G_n$ 中只保留首次到 $y$ 的项。路径在到达之前没有重复。[式 (399)](sharper.md) 对首次到 1 或任意 $y\ge3$ 的路径给修正上界，故每项的保留比例在 $[e^{-0.379},1]$。对 $y=2$，从 $x=1$ 来的一步修正为 $\ln(4/3)<0.379$，其余 $x\ge3$ 在首达 2 以前不能先到 1，亦可按到 1 的前段估计。

非周期时这已经是全部 $G_n$。周期时首达部分为 $G_n(y)-e^{-\Delta_O}G_{n-\ell_O}(y)$，负下标作零。任何非首次的路径恰能去掉末尾一整圈，这一圈的损失与入环点无关。用 (460) 和 (358) 取极限，再用单位目标下界 $m(y)\ge c/y$，即证 (574)。

### 3　环外的每一条偶分支都要算入

有与环长、最小元无关的**正下界**
$$
 \boxed{\displaystyle
 y\in O\quad\Longrightarrow\quad
  G(y)\ge c_*:=\inf_{3\nmid z}\mathscr H(z)>0,\qquad
  d_0 q_{C(O)}\ge c_*(1-e^{-\Delta_O}).}\tag{575}
$$
由 (574) 知 $c_*>0$。若 $x$ 奇，$Tx$ 的另一前驱是 $3x+1$，模 3 为 1。由 (357) 得
$$
 G(Tx)=(1-g(x))G(x)+g(x)\mathscr H(3x+1).
$$
若 $x$ 偶则 $G(Tx)\ge G(x)$。于是对所有步有
$G(Tx)-c_*\ge(1-g(x))(G(x)-c_*)$。从 $y$ 出发绕一圈，乘子为 $e^{-\Delta_O}<1$，故 $G(y)\ge c_*$，再用 (574) 得第二式。

也可直接看不同奇点 $x\in O$ 的环外前驱 $z=3x+1$。这些 $z$ 两两不同且都在环外，否则同一环点在环内有两个前驱。各 $B_z$ 不交，按首次入环前驱区分即可。故
$$
 d_0q_{C(O)}\ge\sum_{x\in O,\ x\ {\rm 奇}} m(3x+1)
 \ge c_*\sum_{x\in O,\ x\ {\rm 奇}}\frac1{3x+1}
 \ge c_*(1-e^{-\Delta_O}).
$$
这条证明说明了为什么即使一圈的修正趋于零，也不能丢掉全圈的分支。单用 $m(y)\gg1/y$ 会在长环上损失这项信息。

**归一化辨别。** [公开第 354 稿](https://rstation.ai/problems/collatz/papers/354) 对几何字讨论 $2^a$ 倍点质量。这里取 $3^a$ 倍后再除以目标高度 $y$。在单个正单位上由 (372)、(574) 可知前一种量恰为 $(2/3)^a(\mathscr H(y)+o_y(1))$。固定点上的指数衰减和后面所需的高整数一致上界可以同时有完全不同的难度。
