# XXIV　T301　仅用等权起点和完整的模 4 有符号和控制原量

[总览](README.md) · [固定入口的累计界](critical-sum.md) · [普通起点](target-tail.md) · [势差](critical-score.md) · [直接计访问](sample-occupation.md)

取整数 $X\ge3$，$s(x)=1_{\{x\equiv3\bmod4\}}-1_{\{x\equiv0\bmod4\}}$。下面的有理数不需要判定首次到达、分量或逆字。
$$
 a_k(X)=\frac1X\sum_{x=1}^X\sum_{i=0}^{k-1}s(T^i x),\qquad
 A_k^X=d_0a_k(X),\quad d_0=\ln(4/3)/2 .
$$
把 $s$ 换成 (752) 的 $1_{\mathcal P}$ 时记为 $B_k^X$，仍含 $d_0$。用 (774) 的 $g,\epsilon_X$，(764) 的 $\xi_Y,\kappa_Y$，及 $U_k=\sum_{j=1}^k s_j$，其中 $s_j=\nu\{H>j+1\}$。

## 1　总误差与样本高度

对 $C_k^X=A_k^X$ 或 $B_k^X$，或二者的逐时最小值，任意 $k\ge1$ 都有
$$
 \boxed{\begin{aligned}
 \xi_Y(1-C\epsilon_X)U_k-C(\ln(2X)+kX^{-g})&\le C_k^X,\\
 C_k^X&\le (1+C\epsilon_X)U_k+C(\ln(2X)+kX^{-g}).
 \end{aligned}}\tag{777}
$$
由 (764) 求平均，$k\wedge H$ 的均值与 (774) 的 $\sum_{j=1}^k p_j(X)$ 相差至多 $2d_0$。初始势及截停所需的时间偏移都只付一次。特别地，只要 $X=X_n\to\infty,\ \ln X=o(n)$，就有
$$
 \boxed{\begin{gathered}
 \xi_Y(1-p)\le\liminf_n a_n(X_n)/n
       \le\limsup_n a_n(X_n)/n\le 1-p,\\
 [\text{式 (221) 消失}]
       \ \Longleftrightarrow\ \liminf_n a_n(X_n)/n\le0 .
 \end{gathered}}\tag{778}
$$
用 $U_n/n\to z=d_0(1-p)$ 即得夹逼。等价性再用 [T110](../23-Internal/bridge.md)。连 $X_n=n$ 或 $X_n=\lceil\ln(n+2)\rceil$ 也可用于此判据。但它没有为任一个给定的 $n$ 提供所有环的回访误差。

## 2　原平方和的一个有限上界

固定 $n$，$M_0=0,\ M_k=(\min_{k\le i\le n} C_i^X)_+$。令 $d_j^X$ 为它的最小凹上界在 $[j-1,j]$ 的斜率。置
$$
 F=\ln(2X)+nX^{-g},\qquad G=\kappa_Y(1+C_1\epsilon_X).
$$
存在常数 $C,C_1$ 使对所有 $n$ 和充分大的 $X$ 有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le \mathcal E_n
 &\le CF+G^2\sum_{j=1}^n(d_j^X)^2\\
 &\quad+\min\left\{
 \frac{(G M_n+CF)^2}{102225496},\
 C n^{-1/10}(M_n+F)^{21/10}\right\}.
 \end{aligned}}\tag{779}
$$
由 (777) 得 $U_k\le G M_k+CF$，用的是 $U$ 不减。应用 (766) 的正部积分证明得 $\sum s_j^2\le G^2\sum(d_j^X)^2+O(F)$。再用 (681)–(683) 以及 $nz\le U_n$。这一步没有把 $G$ 当成逐时非负分数的比较因子。

取 $C_i^X=A_i^X$，只需末时刻一项就有 $\sum(d_j^X)^2\le d_0 M_n$，因为斜率属于 $[0,d_0]$ 且和为 $M_n=d_0(a_n(X))_+$。记 $r_n=(a_n(X)/n)_+$。由 (779) 得
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)/n\le\mathcal E_n/n
     &\ll r_n+n r_n^{21/10}+n^{-\delta},\\
 (X,g,\delta)&=((n+2)^9,0.0571,0.07919)\\
     &\quad\text{或}\quad ((n+2)^{11},0.046,0.0626).
 \end{aligned}}\tag{780}
$$
这里 $\delta=(21/10)g\log_{n+2} X-1$，对数项 $n(\ln(2X)/n)^{21/10}$ 及 $F/n$ 更小。第二组不用 (663) 的双素数间距改进。若另知无额外周期，则 (779) 的最小值整项可删，样本高度不再要求这些幂次。

(778) 与 (780) 的强度要分清。只证明 $r_n$ 沿一列趋零，就能先从 (778) 排除额外周期和逃逸。若直接在 (780) 右端取极限，充分的速率为 $r_n=o(n^{-10/21})$。两种用法均保留全部负分。前 $O(\log X)$ 位的完整奇偶字计数不足以证明其中任何一种消失。
