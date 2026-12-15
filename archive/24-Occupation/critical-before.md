# XXIV　T341　临界逆权在速率入口之前和之后只差一个可和尾

[总览](README.md) · [未截停的临界行](critical-row.md) · [带上界递推](critical-errors.md) · [速率入口](rate-gate.md) · [对照代数](critical-free.md)

固定 $\mu=1/128,\ B=B_\mu,\ \nu=w_\mu$，以下用 $\gamma=0.046$ 表示 (663) 的指数，保留 $g(b)$ 表示临界高度。对 $y\ge2$ 定义
$$
 U_n^\circ(y)=\sum_{\substack{T^n x=y,\ \tau_\mu(x)\ge n\\
                         S_i^-\le0\ (i\le n)}}\frac1x .
$$
端点自身允许在 $B$ 中，此前没有速率入口。令 $W^\circ$ 为此行按 (846) 取的极限。则
$$
 \boxed{\begin{aligned}
 U_n^\circ(y)&=W^\circ(y)\sqrt{2/(\pi n)}+O(y^{-1}n^{-3/2}),\\
 0\le \sqrt{n+1}\big(U_n(y)-U_n^\circ(y)\big)&\le C y^{-1-0.008},\\
 0\le W(y)-W^\circ(y)&\le C y^{-1-0.008}.
 \end{aligned}}\tag{872}
$$

## 1　只查更早的入口

第一行的证明为 (842) 的倒数行再删先前入口。虽然目标不用在 $B$ 内，区间与倒数界仍由 $R_i\le1,\ y\ge2$ 保证。故 (845) 后对早入口的删项估计完全适用，(846)–(848) 给第一行。

对差额，按最先出现的速率入口 $b$ 分类，设 $T^j b=y$，$1\le j\le n$，这一段从 $y$ 逆读满足 $S_i^-\le0$ 且 $S_j^-=-t$。那么从 $b$ 再逆读只能用 $L=t$ 的入口行。反过来所有这样的前段都合格，于是
$$
 \boxed{\displaystyle
 U_n(y)-U_n^\circ(y)
   =\sum_{j=1}^n\ 
       \sum_{\substack{b\in B,\ T^j b=y\\
                        S_i^-\le0\ (i\le j)}}
       \sum_{v\ge0} M_{n-j,b}^{-S_j^-}(v).}\tag{873}
$$
从反射的 $u+1$ 个格及峰值界得到 $\|\mathsf P^m\delta_u\|_1\ll (u+1)/\sqrt{m+1}$。对 (842) 的误差，前一半时间用此式，后一半用绝对和，得到
$$
 \sum_{v\ge0} M_{n-j,b}^t(v)
          \ll\frac{t+1}{b\sqrt{n-j+1}} .
$$
乘 $\sqrt{n+1}$ 后至多 $C(j+1)^{3/2}/b$。

## 2　同一近端只有一个短区间

固定 $j$ 及这段的奇步数，令 $A=3^{a_j}2^{-j}\le2^{-dj}$，$d=1-(\log_2 3)/2$。则 $(y-1)/A\le b\le y/A$。若 $y\ge10$，就有
$$
 y/b\le (10/9)2^{-dj}<2^{-j/128}.
$$
因为 $b\in B$，必有 $j>l_{m(b)}\ge\log_2 b>\log_2 y$。由 (663)，该短区间内的入口数至多 $C A^{-1+\gamma}$，故它们的倒数和 $\ll A^\gamma/y$。再乘 $j+1$ 个奇步数选择，得到
$$
 \sqrt{n+1}\big(U_n-U_n^\circ\big)(y)
 \ll y^{-1}\sum_{j>\log_2 y}(j+1)^{5/2}2^{-d\gamma j}
 \ll y^{-1-0.008},
$$
因为 $d\gamma>0.0095$。较小的 $y$ 可从 $j=1$ 起求和。取极限证 (872)。这里用的是 (663) 对**任意短区间**的计数。直接对每个区间用整档的计数会多出 $y^{1-\gamma}$ 因子。
