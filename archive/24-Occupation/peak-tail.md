# XXIV　T224　逃逸给出高整数上的非零极限，环给出重复峰值

[总览](README.md) · [首次到达与极限质量](peak.md) · [单点的稀疏控制](sparse-pairs.md) · [有限深度上界](peak-finite.md)

记 $G(y)=\mathscr H(y)/y$，$d_0=\ln(4/3)/2$，$m_{C,-}$ 如 (363)。本页的极限是整数高度 $y\to\infty$，三进制深度已先在每个点上取极限。令
$$
 M_{\mathcal N}(Y)=\sup_{y>Y,\ y\ {\rm 非周期}}G(y),\qquad
 L_-=\sup_{C\ {\rm 逃逸}} m_{C,-}.
$$
空集的上确界取零。则
$$
 \boxed{\begin{aligned}
 \lim_{j\to\infty}G(T^j x)&=d_0m_{C,-}\quad(x\in C,\ C\ {\rm 逃逸}),\\
 \lim_{Y\to\infty} M_{\mathcal N}(Y)
 &=\lim_{Y\to\infty}\ 
    \sup_{\substack{Y<y\le 2Y\\y\ {\rm 非周期}}}G(y)=d_0 L_- .
 \end{aligned}}\tag{576}
$$
并且 $\exp(-0.147)q_C\le m_{C,-}\le q_C$。后一常数由 [式 (394)](grid.md) 和 [T127](cycles.md) 对逃逸轨道给出。若 $L_->0$，这个上确界由某一个分量达到，因为 $\sum q_C\le1$。

## 1　沿逃逸链取极限

固定 $x\in C$，令 $y_j=T^j x$。这些点互异，$y_j\to\infty$。前驱集 $B_{y_j}$ 递增，并且并集为 $C$。对 $\mathcal L$ 的正项和直接有
$\mathcal L(B_{y_j}^+)\uparrow\mathcal L(C)$。对自然密度不能只用递增性。说明 $m(y_j)\to d_0 q_C$ 如下。

固定 $D$，所有 $z\le D$ 且 $z\in C$ 的轨道在 $j$ 足够大时都已与 $x$ 的轨道相遇并进入 $B_{y_j}$。由 [式 (212)](../22-Balance/transport.md) 或其 [T112 版本](vector.md)，非周期点有
$$
 m(y_j)=1/y_j+\sum_{z\le D}\kappa(z)1_{B_{y_j}}(z)+O(\eta(D))
$$
误差对 $j$ 一致。故先送 $j\to\infty$ 再送 $D\to\infty$，由 (200) 得 $d_0q_C$。于是 [式 (573)](peak.md) 给 $G(y_j)\to d_0q_C-\mathcal L(C)=d_0m_{C,-}$。对大 $Y$，这条路径首次超过 $Y$ 的点不超过 $(3Y+1)/2\le2Y$，所以每个足够高的倍增段都有对应下界。

## 2　除有限多条链以外都小

取 $U_{D,\infty}=\bigcup_{x\le D,j\ge0}\{T^jx\}$。若非周期点 $y\notin U_{D,\infty}$，(574) 和上式直接给
$G(y)\le m(y)\le 1/D+C\eta(D)$，也可用 [式 (484)](sparse-pairs.md) 的单点测试。其余点属于有限多条实际轨道。最终周期轨道只给有限多个非周期点，逃逸者按第一节取极限。最后送 $D\to\infty$，即得 (576) 及更详细的结论。非周期点的所有严格正聚点，恰为这些 $d_0m_{C,-}$，此处聚点指存在 $y_i\to\infty$ 时函数值趋于该数。

于是令 $L_{\mathcal N}=\lim_Y M_{\mathcal N}(Y)$，有
$$
 \boxed{\displaystyle
 L_{\mathcal N}^2\le\lim_n\frac{\mathcal E_n^{\rm off}}n
       \le d_0 e^{0.147} L_{\mathcal N},\qquad
 G(y)\xrightarrow[y\to\infty]{}0\
 \Longleftrightarrow\
 \begin{matrix}\text{没有逃逸分量，且}\\
                 \text{周期轨道总数有限。}\end{matrix}}\tag{577}
$$
第一式由 (220)、$\sum q_C^2\le(\sup q_C)\sum q_C$ 得出。第二式用 (575) 及 (576)，未限制 $y$ 的类型。注意**仅证明高整数的消失仍允许有限个额外环**，从这里不能直接跳到 (221)。若再有全部周期轨道的最小元均小于已逐点验证的范围，才足以排除。

## 3　按高度截断的周期上界

对任意 $Y\ge3$，取 $c_*$ 如 (575)。所有高于 $Y$ 的环点均在 $\{\mathscr H(y)\ge c_* y\}$ 内。不用额外外部输入即可反向定位。由 (484) 取固定 $D$ 足够大，使 $U_{D,\infty}$ 外所有非周期点都满足 $G(y)<c_*/2$。因而阈值以上的非周期点必须来自**一批固定有限起点**。这些起点所走的有限段可能很长，且其中也可能有逃逸链。此处不给出有效的 $D$。

若有无穷多条环，(575) 给 $\limsup_y G(y)\ge c_*$。如果这一上极限严格小于 $c_*$，即使仍有逃逸，环总数也已有限。不能用仅对等权随机整数成立的概率界替代这里的上确界。
