# XXIV　T166–T167　把整圈均值取出，直接估计平方和之差

[总览](README.md) · [向量近似](vector.md) · [短周期筛选](short.md) · [合并后的上界](additive.md)

[式 (438)](short.md) 的误差在平方根上。若有额外环，$\mathcal E_n/n$ 可能线性增长，直接平方会把误差放大。本页给出**对原量的加性误差**，不预设任何轨道的最终行为。

以下只在 $y\ge3$ 的坐标空间计算范数。$P_n=U^nv$，$v(x)=1/x$，$\kappa=Uv-v$，$K_n=\sum_{j<n}U^j$。用 $\mathcal O_n$ 表示所有主环外、最小周期 $\ell_O<n$ 的环。对每个 $O$ 记 $\bar f_O=\ell_O^{-1}\sum_{y\in O}f(y)$。令 $\Pi_n f$ 在各该环上等于 $\bar f_O$，其余坐标为零，令 $D_n=I-\Pi_n$。这里 $D_n$ 为正交投影，不是 [T125](maximum.md) 的两尺度差。任一输入位置能否在 $\mathcal O_n$ 的环上，只须前走 $n-1$ 步查是否回到自身。不需要先知道所有环。于是
$$
 \frac{\mathcal E_n}{n}=\frac{\|D_nP_n\|_2^2}{n}
     +\frac1n\sum_{O\in\mathcal O_n}\ell_O\,\bar P_{n,O}^2,
 \qquad \bar P_{n,O}=\overline{(P_n)}_O .
 \tag{439}
$$

## T166　没有增长的那一部分只用有限正源

记 $\lambda_R$ 为 [T113](vector.md) 的正源，质量 $d_0+O(1/R)$，支集在 $(R/2,3R/2]$。令
$$
 B_{n,R}^{\perp}=\frac1n\|D_n K_n\lambda_R\|_2^2,\qquad
 \eta(R)=\exp[-c\ln^2(2+\ln R)] .
$$
$B_{n,R}^{\perp}$ 是一个数，与之前的末点集合 $B_{n,R}$ 区分。对 $R\ge3$ 有
$$
 \boxed{\displaystyle
 \left|\frac{\|D_nP_n\|_2^2}{n}-B_{n,R}^{\perp}\right|
 \ll\frac{\ln(2R)}{\sqrt n}+\eta(R),\qquad
 \lim_n\frac{\|D_nP_n\|_2^2}{n}
       =d_0^2\sum_{C\ {\rm 逃逸}}q_C^2 .}\tag{440}
$$
左边的 $B_{n,R}^{\perp}$ 只需正向计算。每个实际出现的环上若有未访问的坐标，在求平均时补零。

**关键单源不等式。** 对任意 $k\le n$、任意源 $x$，
$$
 \|D_n K_k\delta_x\|_2^2\le k .
$$
若没有入 $\ell<n$ 的环，各点至多一次。若已入，在环上扣去整数个完整绕圈后剩一条长度 $h<\ell$ 的弧。整圈常数被 $D_n$ 消掉，余弧给 $h-h^2/\ell\le h$，入环前各点仍至多一次。主环点从头排除。这也覆盖很晚入环或只触及环上一个点的情形。故 $\|D_n K_k f\|_2\le\sqrt k\,\|f\|_1$。

在 [式 (277)](vector.md) 的倍增段证明中，平滑步数以前仅用普通平方范数及 $D_n$ 的压缩性，平滑以后用上式。对该页的尾乘子 $b$ 得
$$
 \|D_n K_n(\kappa b1_{x>R})\|_2\ll\sqrt n\,\eta(R).
$$
代入 (278)，$v-v_R,U^nv_R$ 只需普通范数界，$K_ne_R$ 也用单源不等式，得
$\|D_n(P_n-K_n\lambda_R)\|_2\ll\ln(2R)+\sqrt n\,\eta(R)$。两边被比较的向量的范数都为 $O(\sqrt n)$，前者可先固定 $R=3$。乘以两范数之和并除以 $n$ 得 (440) 第一式。这里不要求 $D_n$ 和 $U$ 交换。

固定 $R$，任何有限源最终入环时，入环以前的点数与 $n$ 无关，整圈常数全被去掉，剩余弧长至多固定环长。故归一后这类源不贡献极限。逃逸源在共同分量内两两异时相交，窗口中留下 $n-O_R(1)$ 个共同点，$D_n$ 对它们是恒等映射。故 $\lim_n B_{n,R}^{\perp}=\sum_{C\ {\rm 逃逸}}\lambda_R(C)^2$。再用 [T116](overlap.md) 的一致分量估计，令 $R\to\infty$，即得第二式。**这里没有把所有非周期点的未来判定为逃逸。** 有限 $n$ 时暂态仍保留。

## T167　一点恢复整圈均值

定义有限计算用的函数
$$
 Z_{n,R}(y)=\frac1y+\sum_{x\le R}\kappa(x)V_n(x,y),\qquad
 c_{n,R}(O)=\bar Z_{n,R,O}-Z_{n,R}(y_O),\quad y_O=\min O .
$$
$V_n$ 是 [式 (275)](vector.md) 的访问次数。计算 $c_{n,R}$ 只须走 $x\le R$ 的前 $n$ 个时刻，再算一圈倒数。环上没有来自这些小源的访问时，修正简化为 $\overline{(1/y)}_O-1/y_O$。任意选择环上其他代表也可以。

对任意一批 $\mathcal A\subseteq\mathcal O_n$，设
$$
 b_O=\bar P_{n,O}-P_n(y_O)-c_{n,R}(O).
$$
则一致有
$$
 \boxed{\displaystyle
 \sum_{O\in\mathcal A}|b_O|^2\ll\eta(R)^2,\qquad
 \frac1n\left|\sum_{O\in\mathcal A}\ell_O
   \left(\bar P_{n,O}^2-\left(P_n(y_O)+c_{n,R}(O)\right)^2\right)
   \right|\ll\eta(R).}\tag{441}
$$
这是有符号核在大源上的消项与**同一环内**整圈消去的组合。只用逐点误差乘所测环数会损失本来不需要的因子。

**证明第一式。** 令 $(Af)_O=\bar f_O-f(y_O)$，有 $\|Af\|_{\ell^2(\mathcal A)}\le2\|f\|_2$，因为不同环不交。在任一时间窗口内，单个源至多碰到一条环，且在这条环不同点的访问次数之差至多 1。于是还具有
$$
 \|A K_k f\|_{\ell^2(\mathcal A)}\le\|f\|_1
 \qquad(k\ge0).
$$
分解 $P_n-Z_{n,R}=K_n(\kappa 1_{x>R})$，将源限制在 $X<x\le2X$，$X=2^jR$。平滑以前用第一个算子界与 [T112](vector.md) 的 $O(X^{-3/8})$。平滑以后用第二个算子界与 $O(\eta(X))$ 的一次范数。对 $j$ 相加得第一式，允许减小 $c$。

**证明第二式。** 要控制交叉项，需要不依赖环长的总一次和。每个最小周期 $\ell<n$ 的环满足
$$
 \min O\le \frac{2^{\ell}}{2^{\ell}-3^{a_O}}
                 \frac{a_O}{3}\le n2^n .
$$
的确 $\delta_O\ge(2^\ell-3^{a_O})/2^\ell$，而 $\delta_O\le a_O/(3\min O)$。
由 $Tz+1\le(3/2)(z+1)$，所有这些环点不超过 $(3/2)^n(n2^n+1)$。所有 $n$ 步原像都至多再乘 $2^n$，故
$$
 \sum_{O\in\mathcal O_n}\ell_O\bar P_{n,O}\ll n
$$
由调和和即得。这对尚未按 (438) 筛选的全体短环适用。上式乘 $\sup_O |b_O|\ll\eta(R)$，再用 $\ell_O/n\le1$ 及第一式控制误差平方，即得 (441)。

### 哪些量已经是有限的

若保留全部 $\ell<n$ 的环，在 (439) 中代入 (440) 和 (441) 即可直接得到有限和近似，但环的数目尚未压低。[下一页](additive.md) 用 (437) 只留下少量代表，$Z_{n,R}$ 的正向修正使用多项式范围内的源。若没有任何额外短周期，所需的完整逆像和数目恰为零，仍须控制的量是 $B_{n,R}^{\perp}$。
