# XXIV　T211　用短整数时差消掉高度相位

[本轮总览](README.md) · [固定倍率比较](../13-Branching/clocks.md) · [平滑临界常数](critical.md) · [未平滑常数](raw.md) · [长前缀应用](prefix-window.md)

记 $h=\ln3,\ \sigma=h/2,\ d_0=\ln2-h/2$。令 $\mu_u$ 为 $[1,\lfloor e^u\rfloor]$ 上的**概率**均匀律，$\nu_u=h^{-1}\int_0^h\mu_{u+s}ds$，$U$ 为沿 $T$ 的推送。与 (289) 的次概率记号相差 $O(e^{-u})$ 的一范数，这里 $\nu$ 以下标记对数高度。置
$$
 R_{n,w,u}=\frac1w\sum_{j=0}^{w-1} U^{n+j}\mu_u,\quad
 r_M(y)=\sum_{j=0}^{M-1}1_{\{T^j y=y\}},\qquad
 \|z\|_{[M]}^2=\sum_{y\ge3}|z(y)|^2/r_M(y).
$$
取 $u\asymp n,\ M\asymp\sqrt n$，常数可依赖这两组比例的正上下界。下述单点上界在此整个范围一致。对 $w\to\infty,\ w=o(\sqrt n)$，有
$$
 \boxed{\begin{aligned}
 \sup_{j\ge0,\,y\ge1}\frac{(U^{n+j}\mu_u)(y)}{r_M(y)}
     &\ll n^{-1/2},\\
 \|R_{n,w,u}-U^n\nu_u\|_1
      +M\|R_{n,w,u}-U^n\nu_u\|_{[M]}^2&=o(1).
 \end{aligned}}\tag{543}
$$
这里只平均正向连续时差，不要求知道任何分量。$w=1$ 时第二行一般不能由该证明推出。

## 1　一个统一的单点上界

由 [式 (19) 的证明](../13-Branching/clocks.md)，在 $m\ge n-1$，$v=u+O(1)$ 时有
$$
 \|U^{m+1}\mu_{v+\ln2}-U^m\mu_v\|_1+
 \|U^m\mu_{v+h}-U^m\mu_v\|_1
    \ll n^{-1/2}.\tag{544}
$$
这里直接看真实末点。第一项用偶数折半，再用平移 1 配奇数。第二项先将 $3x-2,3x-1,3x$ 配到 $3x$，再用奇 $x$ 时 $Tx=T(3x+1)$，偶 $x$ 时 $T(x+1)=T(3x+4)$。所有固定位移只在整段上用 [式 (246)](../23-Internal/sync.md)。可选 $l=\lfloor c n\rfloor$，$c>0$ 足够小使 $l<m$ 且 $2^l\ll e^{u/2}$，故完整位覆盖误差指数小。比较在末点进行，不涉及是否早就命中过某个目标。

在长 $h$ 的高度积分中，第一项将时间差一换成高度平移 $\ln2$，第二项将移出区间的部分换回。因此对 $\omega=U^m\nu_u$，
$\|\omega-U\omega\|_1\ll n^{-1/2}$。取任意 $y$，定义
$$
 f_y(x)=\sum_{j=0}^{M-1}(1-j/M)1_{\{T^jx=y\}}.
$$
$0\le f_y\le r_M(y)$，因为一条路径在长 $M$ 的段内到同一点的次数至多是这个数。由
$$
 f_y(x)-f_y(Tx)=1_{\{x=y\}}-\frac1M\sum_{j=1}^{M}1_{\{T^j x=y\}}
$$
得到 $\omega(y)\ll r_M(y)(n^{-1/2}+M^{-1})$。最后 $\mu_u\le 4\nu_u$ 对大 $u$ 逐点成立，由推送保序得第一行。这条证明同时处理任意长的周期，不把首次访问与多次回返混用。

## 2　时差平均怎样变成高度平均

令 $s_j$ 为 $-j\ln2$ 在 $[0,h)$ 的代表。按 (544) 逐步减少一次时间，将对应的高度减去 $\ln2$，越出时加回 $h$。所有比较均在有界高度带内，故
$$
 \|U^{n+j}\mu_u-U^n\mu_{u+s_j}\|_1\ll j/\sqrt n .
$$
$\ln2/h$ 无理，故 $s_j$ 在该区间等分布，证法见 [T193 第 3 节](clock-average.md)。并且
$\|\mu_{u+s}-\mu_{u+t}\|_1\ll |s-t|+e^{-u}$。先分固定网格再令格长趋零，得第二行的一范数结论，不要求 $\mu$ 随 $n$ 固定。由第一行及 $\nu_u$ 上同一单点界，再用
$$
 M\|z\|_{[M]}^2\le M\sup_{y\ge3}\frac{|z(y)|}{r_M(y)}\ \cdot\|z\|_1
$$
即得完整 (543)，其中上确界针对整个商。

## 3　恢复精确系数

令 $P_*=\sum_{C\ne C_1,\ C\ {\rm 周期}}q_C^2,\ E_*=\sum_{C\ {\rm 逃逸}}q_C^2$，并记
$\Psi(a)=\int_a^\infty\phi_\sigma(t)dt,\ J(a)=d_0\int_a^\infty\phi_\sigma(t)^2dt$。当 $a_n=(u-d_0 n)/\sqrt n$ 留在固定紧区间，有
$$
 \boxed{\displaystyle
 M\|R_{n,w,u}\|_{[M]}^2
    =\Psi(a_n)^2 P_*+\frac M{\sqrt n}J(a_n)E_*+o(1).}\tag{545}
$$
由 (543) 和 [式 (295)](critical.md) 即得。均匀性可直接在 (290)–(295) 的证明中取 $a=a_n$，高斯尾及导数界在紧区间一致。固定有限源的黎曼和对这些参数及 $M/\sqrt n$ 的正紧区间一致，环上 $M/r_M\to\ell_C$，最后才去掉源截点。对其余所有 $u\asymp n$，由 (543) 第一行和总质量为 1，左边一律 $O(1)$。

不取时差平均时，[式 (344)](raw.md) 的逃逸系数保留非零频率。不能把 (545) 的 $E_*$ 直接代入原始同刻公式。
