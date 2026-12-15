# XXIV　T297　保留负分的累计模 4 上界，直接用于原平方和

[总览](README.md) · [整数势](critical-score.md) · [原投影](deficit-square.md) · [返回时间](critical-time.md) · [有限化](critical-finite.md)

设 $\nu=w_{1/128}$，$s_j=\nu\{H>j+1\}$，$U_k=\sum_{j=1}^k s_j$。用 (763) 的 $s(x)$、$\mathcal P$ 定义两个累计量
$$
 A_k=\sum_x \nu(x)\sum_{0\le i<k}s(T^i x),\qquad
 B_k=\sum_x \nu(x)\sum_{0\le i<k}1_{\mathcal P}(T^i x).
$$
$A_0=B_0=U_0=0$。注意 $B_k$ 是累计的临界访问量，与 (758) 中按压缩步数写的尾 $B(l)$ 不同。由 (764) 和 $\sum\nu(x)\log_2(2x)<\infty$，
$$
 \boxed{\displaystyle \xi_Y U_k-C\le A_k,\ B_k\le U_k+C,\qquad
        \xi_Y z\le \liminf_k A_k/k\le\limsup_k A_k/k\le z.}\tag{765}
$$
第一对不等式对两个量分别成立，第二组对 $B_k/k$ 也成立。确实 $\sum_x\nu(x)(k\wedge H)=\sum_{i=0}^{k-1}\nu\{H>i\}$ 与 $U_k$ 相差至多 $2d_0$。这里没有删掉每一步的负分。

## 1　从累计上界到平方和

任选 $C_k=A_k$ 或 $B_k$，也可逐个 $k$ 取二者之小。固定 $n$，令
$$
 M_0=0,\qquad M_k=\left(\min_{k\le i\le n} C_i\right)_+
       \quad(1\le k\le n).
$$
这是对**已经求和**的分数取正部。令 $\widehat M$ 为点 $(k,M_k)$ 在 $[0,n]$ 的最小凹上界，$d_j=\widehat M(j)-\widehat M(j-1)$。它是有限点集的上凸包折线，保持两端，且 $0\le d_n\le\cdots\le d_1\le d_0^{\,\rm mass}$，其中 $d_0^{\,\rm mass}=\ln(4/3)/2$，因为 $M$ 不减且 $M_j\le j d_0^{\,\rm mass}$。以下用 $d_0$ 仍表示这个总质量。则
$$
 \boxed{\begin{aligned}
 \xi_Y U_k-C&\le M_k\le\widehat M(k)\le U_k+C\qquad(k\le n),\\
 \sum_{j=1}^n d_j^2-C&\le\sum_{j=1}^n s_j^2
                           \le\kappa_Y^2\sum_{j=1}^n d_j^2+C .
 \end{aligned}}\tag{766}
$$
第一行用 $U$ 不减且凹，可在 $k\ge1$ 上统一加 $C$ 而保持零起点与凹性。对第二行，若非负不增列 $u_i,v_i$ 满足 $\sum_{i\le k}u_i\le\sum_{i\le k}v_i+C$ 对所有 $k$ 成立，则
$$
 \sum_i(u_i-t)_+=\max_{0\le k\le n}\left(\sum_{i\le k}u_i-kt\right)
       \le C+\sum_i(v_i-t)_+\qquad(t\ge0).
$$
对 $0\le t\le\max_i u_i$ 积分乘 2，代价仅为 $2C\max_i u_i$。分别比较 $(d_j,s_j)$ 和 $(s_j,\kappa_Y d_j)$ 即得。等价地，$\sum d_j^2=2\int_0^\infty\max_{0\le k\le n}(M_k-kt)\,dt$，因为线性函数在上凸包顶点处取极值。无需假设实际单步分数单调或非负。

## 2　回到式 (221)

用 (681)–(683)，对上述任一种选择都有
$$
 \boxed{\displaystyle
 \mathcal E_n(2^n)\le\mathcal E_n\le C+\kappa_Y^2\sum_{j=1}^n d_j^2
      +\min\left\{\frac{(\kappa_Y M_n+C)^2}{102225496},
                   C n^{-1/10}(1+M_n)^{21/10}\right\}.}\tag{767}
$$
逐环均值的部分用 $nz\le U_n\le\kappa_Y M_n+C$。若无额外周期则可删去此项。$\kappa_Y$ 来自 (764)，只在可能多次绕圈时需要保留这个极小的高位修正。因为 $Y=2^{48}$，$\kappa_Y<3.819$。

尤其对固定的这份 $\nu$ 有
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \ \Longleftrightarrow\ \liminf_n A_n/n\le0
 \ \Longleftrightarrow\ \liminf_n B_n/n=0 .}\tag{768}
$$
由 (765) 先得 $z=0$，再排除额外周期，用 (766) 或 $\sum d_j^2\le d_0 M_n$ 即得消失。反向由 T110。与 [T33](../14-Variance/mod4.md) 比较，此处测试的起点分布固定不动，正负号在时间求和中保留，而且 (767) 控制的是未去掉可能回访的原量。仍需证明某一列累计均值确实降至零。
