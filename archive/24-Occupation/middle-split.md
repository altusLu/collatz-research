# XXIV　T527　沿起点一刀分开，分别读出额外周期密度和逃逸密度

[总览](README.md) · [完整有符号和](middle-flow.md) · [逐周期常数](middle-limits.md) · [截距](intercept.md) · [带误差的拆法](middle-ramp.md)

继续用 (1409) 的 $U_n^0,L_n^0,V_n^0$，只需比较 $3^{n^2}x$ 与 $2^{2n^2}$。令 $O$ 遍历非主环，$C(O)$ 为其整个分量，记
$$
 z_{\rm per}=\sum_O\nu'(C(O)),\qquad
 z_{\rm esc}=\nu'\{b:\text{正向轨道无重复}\}.
$$
它们分别等于对应的自然密度乘 $d_0$，且 $z=z_{\rm per}+z_{\rm esc}$，由 (1109) 应用于两个不变集。并不需要先知道各分量是否有限多个。

## 1　左段没有未回返的非零贡献

对 $s_N(x)=0$ 写 $y=T^N x$，有
$$
 \boxed{\begin{aligned}
 x<X,\ y\ge3
 &\quad\Longrightarrow\quad
 \Delta_N(x)=\ln(Xy/x)>\ln3,\quad
 y\text{ 已重复},\quad \tau'(x)<N,\\
 \lim_{n\to\infty}
 \sum_{\substack{x<X,\ s_N(x)=0\\T^N x=y}}\frac1x
 &=\frac{\nu'(C(O))}{2r_O-\ell_O}\qquad(y\in O).
 \end{aligned}}\tag{1415}
$$
由 (399) 或 (1380)，末点已重复，且不在主环。若 $\tau'\ge N$，则末点以前无入口，重复以后会永远没有入口，与 (1109) 的有限时限矛盾。对次行，用 (1407) 后扣去 $x\ge X$。所扣至多 $m_{N,n^2}(y)/X=yD_n^+(y)/n=O_y(1/n)$，由 (1397)。主环在任何一侧都给零分。

## 2　可对所有周期同时取极限

设 $\mathcal A$ 为任意一批非主环，$C(\mathcal A)$ 为其分量之并。由首行中的 $\tau'<N$，以及 (1403) 对这部分的一次误差，
$$
 \boxed{\displaystyle
 \sum_{\substack{x<X,\ s_N(x)=0\\T^N x\in\bigcup_{O\in\mathcal A}O}}
     \frac1x
 \ll \nu'(C(\mathcal A))+\frac1n .}\tag{1416}
$$
确实先扩大到所有 $\tau'<N$ 的相应源。每个 $b$ 的高斯和至多 $C(n+\ln(2b))$，因为目标至少为 3 时 $s_j\ge c_1j-c_2\ln(2b)$。乘 $\nu'(b)/n$ 后相加，含 $\ln(2b)$ 的项用 (1355) 处理。不能在 (1415) 对每个固定 $y$ 的误差上直接对无穷多个 $y$ 求和。

每圈 $\sum_{y\in O}\omega(y)=2r_O-\ell_O$，正好消去 (1415) 分母。先取有限多个环再用 (1416) 控制其余，得
$$
 \boxed{\begin{aligned}
 L_n^0&\longrightarrow z_{\rm per},\qquad
 V_n^0\longrightarrow z_{\rm esc},\\
 \liminf_n\mathcal E_n(2^n)/n=0
 &\quad\Longleftrightarrow\quad
 \liminf_n L_n^0\le0\quad\text{且}\quad\liminf_n V_n^0\le0 .
 \end{aligned}}\tag{1417}
$$
右段结论由 (1414) 相减。两个下极限可沿不同子列检验。无额外周期时左段逐层恒为零。若存在任何一个额外周期，则 $\nu'(C(O))>0$，左段从某层起有严格正的下界。右段在有限层仍可能含周期轨道，也含尚未入主环的主分量源。分离是在极限中完成的。

作为单边核验，将左段的 $\omega$ 改成 $1_{\{y\equiv3\bmod4\}}$，所得极限是 $\sum_O\nu'(C(O))\,\#\{y\in O:y\equiv3\bmod4\}/(2r_O-\ell_O)\ge z_{\rm per}$。但对右段这样丢掉负项，(1410) 所用的零均值就丢失了。
