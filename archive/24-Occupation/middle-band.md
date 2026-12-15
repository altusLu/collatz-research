# XXIV　T533　逃逸检验只需一个三进制周期开头的短区间

[总览](README.md) · [一列重数](middle-trits.md) · [精确极限](middle-loss.md) · [高处权](middle-energy.md) · [两端进位](middle-carry.md)

仍取 $N=2n^2,k=n^2,X=(4/3)^k,q=3^k$。对 $1\le Y<Z\le q$ 写
$$
 W_n(Y,Z)=X^{-1}\sum_{Y<y\le Z}\frac{m_{N,k}(y)}y\,\omega(y).
$$
此处上下端可随 $n$ 变动。两端可以用不同的理由删除。低端用绝对值，高端需要符号。

## 1　统一的两端误差

对 $n\ge2$，有绝对常数 $c>0$ 使
$$
 \boxed{\begin{aligned}
 X^{-1}\sum_{1\le y\le Y}\frac{m_{N,k}(y)}y\,|\omega(y)|
    &\le \frac1n\sum_{3\le y\le Y}D_n^+(y)
        =o(Y/n) \qquad(Y\to\infty),\\
 |W_n(Z,q)|&\ll n^{-1}+
             \exp\{-c(\ln Z/n)^2\}+Z^{-c}.
 \end{aligned}}\tag{1433}
$$
允许空区间。第一行用 (1397)，把 $D_n^+(y)$ 先扩大到所有 $n$ 上的上确界，再把可和级数在任意固定位置切开。

高端先按末点加到无穷。越过 $q$ 的误差是 (1424) 的尾。保留 $y>Z$ 不影响 (1410) 的上界，故未入门部分按 (1411)、(1425) 仍为 $O(1/n)$。已入门部分按 (1426) 的证明，多乘 $1_{\{T^j b>Z\}}$，替换的一次误差不变。现在可以取绝对值。对 $b>Z^\epsilon$，高斯和至多 $C(n+\ln(2b))$，由 (1355) 得 $O(Z^{-c})$。其余 $b$ 因 $T^j b\le 2^j b$，必有 $j>(1-\epsilon)\log_2 Z$。取固定 $\epsilon>0$ 足够小，(1397) 的线性下界给 $s_j\ge c'j-O(1)$，对高斯尾求和即得。不能把未入门部分也作这种绝对值估计。

## 2　低端还可超过一次幂

取 $\sigma=1-0.06603$，有
$$
 \boxed{\displaystyle
 X^{-1}\sum_{1\le y\le Y}\frac{m_{N,k}(y)}y\,|\omega(y)|
              \ll \frac{Y^\sigma}{n}+o(1)\qquad(n\to\infty).}\tag{1434}
$$
这里的 $o(1)$ 与 $Y$ 无关，但不主张有给定幂次。对未入门部分，直接用 $e^{-\Delta_N}\le1$、(922) 及柯西，得 $O(\sqrt Y/n)$。其余用 (1426) 对应的绝对权形式，仍有 $O(1/n)$ 的替换误差。对每个 $b$，第一次到 $y\in[3,Y]$ 的时刻共 $O(Y^\sigma)$ 个，见 (1283)、(1355)。所有非首次的贡献只来自通往额外环的 $b$。对每个这样的固定 $b$，$u_j(b)$ 自入环以后按圈几何下降，故 $\sum_j u_j(b)g(s_j/n)/n\to0$。对所有 $b$ 用 $C(1+\ln(2b))$ 支配并乘 $d_-(b)$ 求和即得。此处没有把可能很长的循环等待时间当作统一常数。

例如取 $Y=n^{1.07}$、$Z=\min(q,2^{n\lceil\log_2 n\rceil})$，因 $1.07\sigma<1$，
$$
 \boxed{\displaystyle
 \lim_n W_n(Y,Z)=d_0-\mathcal L,\qquad
 \liminf_n W_n(Y,Z)\le0
        \quad\Longleftrightarrow\quad\text{无逃逸分量}.}\tag{1435}
$$
较一般地只要求 $Y^\sigma=o(n)$ 及 $\ln Z/n\to\infty$。末点所用三进制位数从 $n^2$ 降到 $O(n\ln n)$，而余数重数仍由整条 $2n^2$ 位字定义，不是缩短逆字。要使这个范围的有符号和趋零，还缺针对这段特定整数的消项。
