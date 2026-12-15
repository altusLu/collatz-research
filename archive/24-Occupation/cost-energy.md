# XXIV　T440　按两个源同时超过起点的权重，累计原平方和的净时差

[总览](README.md) · [首次未相遇点及净时差](branch-cost.md) · [高处环长](high-period.md) · [另一种计费](branch-energy.md) · [幂次选择](cost-scale.md)

取 (1156) 的 $M,e_t$，$g=313/5000$。令 $P$ 为任何已证的全局非主周期下界，可以取 (1112) 的 $L(M)$。还可以与 (1145)、(1153) 所用的周期下界以及已复核的固定周期下界取大。任给正整数 $n$，有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\ll \frac1n+\frac{n}{P}1_{\{P<n\}}M^{-2g}\\
 &\quad+\min_{Y\le X\le M}
   \left\{X^{-2g}+\frac1n
           \sum_{Y<b\le X,\ 3\nmid b} b^{-2g}e_t(b)\right\}.
 \end{aligned}}\tag{1159}
$$
变量 $X$ 可按计算结果任取整数。$X$ 管暂态，$M$ 管可能反复经过的环点。特别地，若 $e_t$ 全为零，右方为 $O(1/n+(1+n/P)M^{-2g})$。此处不会为提供见证的时限 $t$ 另付 $t/n$。若给定每个 $b$ 的任意一份合法见证，可以直接用它的费用代替最小值。

## 1　平方内先取两条路径的较短时间

以 (1124) 的固定入口权 $\nu$，$s_j''=\sum_{H(x)>j+1}\nu(x)$。由二范数有界误差和 (630) 的逐对计数，
$$
 \frac{\mathcal E_n}n\ll\frac1n+
    \frac1n\sum_{j=1}^n(s_j'')^2+
    \frac{n}{P}1_{\{P<n\}}z^2,\qquad z=\nu\{H=\infty\}.
$$
的确，每一对路径共同的非重复部分至多贡献较短的访问时长。若最后在同一环上访问了 $a,d$ 步，则两张环表的内积至多 $\min(a,d)+ad/|O|$。当 $|O|\ge n$ 时可去掉乘积项。多出来的项只对两个非主分量源出现。再用 (1157)。

展开 $\sum_{j=1}^n(s_j'')^2$。对于 $u=\min(x,y)\le X$ 的源对，两个指示函数的共同长度至多 $H(u)$。其余源对用 $n$。代入 (1157) 得
$$
 \boxed{\begin{aligned}
 \sum_{j=1}^n(s_j'')^2
 &\le \sum_{x,y}\nu(x)\nu(y)(h_Y+c\log_2\min(x,y))\\
 &\quad +\sum_{Y<b\le X,\ 3\nmid b}
                  e_t(b)\left(\sum_{x\ge b}\nu(x)\right)^2
                       +n\left(\sum_{x>X}\nu(x)\right)^2 .
 \end{aligned}}\tag{1160}
$$
首项是常数，因为 $\nu$ 有正幂次尾。每一笔费用只由**两个源都不小于该起点**的乘积权承担。由 $\nu(x\ge b)\ll b^{-g}$ 即得 (1159)。以一次矩上界平方会漏掉这一处指数的加倍。

## 2　不用计算净时差时

若 $t\ge L_{\lceil\log_2 M\rceil}^{\rm read}$，则由 (1158) 按二进制档求和有
$\sum_{b\le X}b^{-2g}e_t(b)\ll t X^{1-3g}$，其中只数 (1156) 的定义域。取 $X$ 为 $(n/t)^{1/(1-g)}$ 向下取整后截在 $[Y,M]$ 之间。得到
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n}n\ll
    \left(\frac tn\right)^{626/4687}
         +\left(1+\frac nP1_{\{P<n\}}\right)M^{-626/5000}.}\tag{1161}
$$
若 $X=M$ 是上端截断，$t M^{1-3g}/n\le M^{-2g}$。若下端被截，用 $X=Y$ 的空和。不给阅读长度保证时，只用 $e_t\le t$，同法可将第一项的指数改为 $2g$。两种情形下，都无需将表内所有未相遇点的重量乘上 $t$ 的大次幂。若 $M$ 一直停在固定反例之前，则 (1161) 的第二项无法据此消失。
