# XXIV　T176–T177　不预设周期类型的一步增量与固定截点检验

[总览](README.md) · [首达支配](domination.md) · [原式 (216)](../22-Balance/energy.md) · [原式 (222)](../22-Balance/limits.md) · [去回返乘积](first-pairs.md)

令 $\mathcal N$ 是全部非周期点，$\mathcal P$ 是全部周期点，$\Gamma=\{z\in\mathcal N:Tz\in\mathcal P\}$。对 $k\ge1$，写
$$
 y_k=3k+2,\qquad a_k=2k+1,\qquad b_k=6k+4 .
$$
这是 $y_k\ge3$ 时有两个原像的全部情形，且 $T a_k=T b_k=y_k$。令 $m(y)=d_0d(B_y)$ 如 [式 (460)](domination.md)，$q_C$ 为分量密度。$P_n$ 使用全部原像，不扣回返。

## T176　非周期部分的一步增量

先对不可能回返的合并点求和。有
$$
 \boxed{\begin{aligned}
 2\sum_{k:\ y_k\in\mathcal N}m(a_k)m(b_k)&\le d_0^2,\\
 \lim_{n\to\infty}(\mathcal E_{n+1}^{\rm off}-\mathcal E_n^{\rm off})
 &=2\sum_{k:\ y_k\in\mathcal N}m(a_k)m(b_k)
                -\sum_{z\in\Gamma}m(z)^2\\
 &=d_0^2\sum_{C\ {\rm 逃逸}} q_C^2 .
 \end{aligned}}\tag{462}
$$
不同于 (222)，这里允许任意多额外周期，需把进入每条环的入口都扣掉。两组级数都绝对收敛。

**先证支配所需的乘积可和。** 对每个非周期 $y_k$，$B_{a_k}\times B_{b_k}$ 及其交换次序的矩形在正整数对空间两两不交。一个非周期合并点被这对源的两条轨道从两个不同前驱进入，因而只能是沿两条轨道最先共有的点。若在该点以前已相遇，后续相同且不能第二次经过这个点，进入它的前驱就必须相同。若还有另一处满足条件，必在这处之前或之后，因为两条轨道在非周期部分的公共点次序相同。因此不可能有两处。对任意有限批矩形在 $[1,X]^2$ 中计数，除以 $X^2$ 取极限，用 (460) 即得第一行。再对有限批取上确界。对 $z\in\Gamma$，集合 $B_z$ 也两两不交，因第一次入环的前驱只有一个。因此 $\sum_{\Gamma}m(z)\le d_0$。

**再取一步差。** 展开 [式 (208)](../22-Balance/transport.md) 并只在 $\mathcal N$ 上求平方，得
$$
 \mathcal E_{n+1}^{\rm off}-\mathcal E_n^{\rm off}
 =2\!\sum_{k:\ y_k\in\mathcal N}P_n(a_k)P_n(b_k)
                     -\sum_{z\in\Gamma}P_n(z)^2 .
 \tag{463}
$$
非周期点的前驱一定非周期。若两前驱均为单位，乘积由 (460) 的常数倍 $m(a_k)m(b_k)$ 支配。$b_k$ 总为模 3 单位，而 $3\mid a_k$ 时 $P_n(a_k)=2^{-n}/a_k$，此部分总和由柯西不等式及 $\|P_n\|_2\le 2^{n/2}\|v\|_2$ 得 $O(2^{-n/2})$。入口平方和由 $C^2m(z)^2+z^{-2}$ 支配。逐项取极限即得第二行。最后一行用 [式 (220)](../22-Balance/limits.md) 的第二式，因为一步差已有极限，其算术平均给出同一极限。

## T177　原量的一步差只要任意慢增长的截点

定义
$$
 V_n(K)=2\sum_{1\le k\le K}P_n(a_k)P_n(b_k)-P_n(4)^2 .
$$
$K=\infty$ 时为未作回访归一化的原差 $\mathcal E_{n+1}-\mathcal E_n$。对任意 $K(n)\to\infty$，也允许取无穷，有
$$
 \boxed{\begin{aligned}
 \lim_n V_n(K(n))&=
 \begin{cases}
 +\infty &\text{有额外周期},\\
 d_0^2\displaystyle\sum_{C\ {\rm 逃逸}} q_C^2
         &\text{无额外周期},
 \end{cases}\\
 \lim_n \frac{V_n(K(n))}{n}
       &=2d_0^2\!\!\sum_{C\ne C_1,\ C\ {\rm 周期}}
                         q_C^2/\ell_C .
 \end{aligned}}\tag{464}
$$
这里的第一式对原一步增量给出无条件的扩展实数极限，不用先给出额外周期是否存在的判定程序。即使选择 $K(n)=\lfloor\ln\ln(n+3)\rfloor$，两式也成立。只是断言两种极限，未证明当有额外周期时未截断的差与截断的差相差 $o(1)$。

### 1　每条环恰好有多少流入

对周期分量 $C$ 令 $\Gamma_C=\{z\in\Gamma:Tz\in O_C\}$，$O_C$ 是该环。它是有限集。所有 $x\in C$ 除环点外，按首次入环的前驱恰分成不交的 $B_z$。故
$$
 \sum_{z\in\Gamma_C}m(z)=d_0q_C,\qquad
 \sum_{z\in\Gamma_C}m(z)^2\le d_0^2 q_C^2 .
$$
每个 $z\in\Gamma_C$ 与环内唯一前驱 $w(z)$ 合为一对。主环入口只有 $z=4$，与 1 合成 $y=2$，已从 $k\ge1$ 排除。于是 $m(4)=d_0p$。对额外环，$m(w(z))=d_0q_C$，按 [式 (219)](../22-Balance/limits.md) 有
$$
 P_n(w(z))/n\to d_0 q_C/\ell_C,\qquad P_n(z)\to m(z).
$$
由 [T110](../23-Internal/bridge.md)，非空分量的 $q_C$ 严格为正，因此若存在额外环，至少有一个固定 $z$ 使上述乘积线性增长。任意趋于无穷的截点最终都会纳入这同一项，负项 $P_n(4)^2$ 有界。

### 2　处理全部环和其他点

在 $y_k$ 非周期的部分，(462)–(463) 的支配证明允许同时乘 $1_{\{k\le K(n)\}}$。若没有额外环，$\Gamma=\{4\}$，故得 (464) 第一式的有限情形。

在 $y_k$ 为额外环点的部分，$w(z)$ 必为模 3 单位，因模 3 的倍数不在环上。对单位 $z$，(460)–(461) 给
$$
 P_n(w(z))P_n(z)/n\le 2C^2 m(w(z))m(z)\quad(n\ge1).
$$
对同一环求和得到至多 $2C^2d_0^2q_C^2$，再对各环求和可收敛。非单位 $z$ 仍用上面 $O(2^{-n/2})$ 的柯西估计。取得极限后，对 $\Gamma_C$ 的和给 $d_0^2 q_C^2/\ell_C$，乘 2 即得 (464) 第二式。未将无穷个周期的逐项余量当成统一余量。

### 3　直接回到式 (221)

因此不需要时间平均，也不需要令 $K$ 和 $n$ 按固定比例增长。更进一步，
$$
 \boxed{\begin{aligned}
 [\text{式 (221) 消失}]
 &\ \Longleftrightarrow\ \liminf_n V_n(K(n))\le0\\
 &\ \Longleftrightarrow\
     \text{对每个固定整数 }K\ge1,\quad\limsup_n V_n(K)\le0 .
 \end{aligned}}\tag{465}
$$
第一条用 (464) 与 T110。第二条的必要性用 $V_n(K)\le V_n(\infty)$。充分性也可不用 (464) 的交换极限。每个固定 $K$ 若有 $\limsup V_n(K)\le0$，逐个选择递增的门槛 $N_K$，使 $n\ge N_K$ 时有 $V_n(K)\le1/K$。在 $[N_K,N_{K+1})$ 固定截点 $K$，得到第一条判据。

**尚缺的算术不等式。** 现在可以对每一个有限 $K$ 分开研究，但必须对所有 $K$ 都证明。一个有限截点的证书不能推出 (465)。[下一页](first-pairs.md) 去掉重复绕圈，给一个所有情形下都收敛的正项级数及严格余量。
