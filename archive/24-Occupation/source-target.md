# XXIV　T397　同时限制起点和末点时的指数界

[总览](README.md) · [最低点两侧](minimum-column.md) · [只限起点](source-exponent.md) · [有限计算](column-tail.md)

记 $c_+=\ln(3/2)$。令 $P_{n,>X}$、$C_s$ 如 (1007)，$0<s<1/2$。对所有 $X,Y\ge1$，
$$
 \boxed{\displaystyle
 \|1_{\{y\ge Y\}}P_{n,>X}\|_2
 \le X^{-s}e^{o_s(n)}
    \max_{0\le l\le n} C_s^{n-l}
         \max(1,Y e^{-c_+ l})^{-(1/2-s)} .}\tag{1037}
$$
确实沿真实轨道取首次最低点 $z$，其后还有 $l$ 步。若 $T^l z\ge Y$，必有 $z+1\ge(Y+1)e^{-c_+ l}$，故 $z\ge\frac12\max(1,Y e^{-c_+ l})$。在 (1008) 的第 $n-l$ 项上，先对这个范围的 $z$ 求平方和，再用 (1005)。$\sum_{z\ge R}z^{2s-2}\ll_s R^{2s-1}$ 对 $R\ge1/2$ 成立，$l$ 的求和只花多项式。

取 $X=e^{un},\ Y=e^{vn},\ u,v\ge0$，记 $r_s=1/2-s$。右边取对数除 $n$ 的上极限至多
$$
 \boxed{\displaystyle
 -su+\begin{cases}
 \ln C_s-v\min(r_s,\ln C_s/c_+),&0\le v\le c_+,\\
 \max(\ln C_s-r_s v,-r_s(v-c_+)),&v\ge c_+ .
 \end{cases}}\tag{1038}
$$
对 $l/n$ 是在折点 $v/c_+$ 两侧各自线性的函数，检查端点与区间内的折点即可。当 $v\le c_+$ 且 $u>d_0(1-v/c_+)$ 时，取充分小的正 $s$，由 $\ln C_s=s d_0+O(s^2)$ 得严格负数。$v>c_+$ 时对 $u\ge0$ 一律可取到负值。若需加上 $x=1$，它不会进入指数高的末点。取固定 $u>d_0$，在 $v=0$ 重新得到 (1009)。

## 实数高度对最大列的限制

对 $0\le\alpha<1$，$q=1/(1+3^{\alpha-1})$，有
$$
 \boxed{\begin{aligned}
 \sup_{y\ge Y}y^{-\alpha}
    \sum_{T^n x=y}3^{\alpha A_n(x)}
 &\le(1+3^{\alpha-1})^n e^{o_\alpha(n)}
       Y^{-\lambda_\alpha},\\
 \lambda_\alpha&=\min\left(\alpha,\frac{\ln C_{1-\alpha}}{c_+}\right),
 \qquad C_r=2^{r-1}(1+3^{-r}).
 \end{aligned}}\tag{1039}
$$
对固定 $y$ 和最低点后步数 $l$，由 (1005) 只有多项式多个 $z$。最低点以前取 $p=1-q\le1/2$，由 (1000) 每个 $z$ 的归一化列和 $\sum q^{n-l}3^{\alpha A_{n-l}}$ 至多 $e^{o_\alpha(n)}$。对后段用 $y\ge z3^{A_l(z)}/2^l$，于是
$$
 y^{-\alpha}q^l3^{\alpha A_l(z)}
    \le C_{1-\alpha}^{-l} z^{-\alpha}
    \ll C_{1-\alpha}^{-l}\max(1,Y e^{-c_+ l})^{-\alpha}.
$$
$\ln C_{1-\alpha}>0$，在 $l=0$ 与 $l=\ln Y/c_+$ 之间及之后分别取界，得到 (1039)。特别在 $\alpha=0$ 恢复最大原像数的上指数，而 $\alpha>0$ 时真实的高度因子允许跨过 (999) 的 $p=1/3$。式 (1039) 不含可用于 (1034) 的显式有限常数。

这条界排除了下降之后以超过可用时长的速度重新升高的部分。对于固定小入口出发的缓慢逃逸和重复回访，$v$ 可以任意接近零，不能只凭此处的指数间隙排除。
