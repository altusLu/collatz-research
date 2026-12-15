# XXIV　T132–T133　未平滑的完整均匀区间有何精确常数

[本轮总览](README.md) · [高斯时间窗](window.md) · [平滑常数](critical.md) · [原像的频率分解](harmonic.md) · [系数之间的严格间隔](gap.md)

记 $u=d_0n+a\sqrt n+O(1)$，$a$ 固定，$X=e^u$，$\mu_u=e^{-u}1_{[1,e^u]}$。令
$$
 R_n=U^n\mu_u,\qquad J(a)=d_0\int_a^\infty \phi_\sigma(t)^2dt,\qquad
 \Psi(a)=\int_a^\infty\phi_\sigma(t)\,dt .
$$
$R_n$ 是本页的末点向量，不是数值截点。特别允许取式 (297) 的二次幂 $X$。沿用 $h=\ln3,\ \omega_r=2\pi r/h,\ \lambda_r=2^{i\omega_r}$。

## T132　保持高度相位的首次越界

置 $M=\lfloor c_1\sqrt n\rfloor$，其中 $c_1>0$ 固定。对整数 $r$ 取
$$
 Q_{n,r}=\frac1h\int_u^{u+h}e^{i\omega_r(v-u)}U^n\mu_v\,dv,
 \qquad f_j=n^{-1/2}\phi_\sigma(a+d_0j/\sqrt n).
$$
$Q_{n,0}$ 即 [T118](critical.md) 的 $Q_n$。有两个估计
$$
 \boxed{\displaystyle
 \left\|Q_{n,r}-
 \frac{\lambda_r^n e^{-i\omega_r u}}{1-i\omega_r}
       \sum_{j<n} f_j\lambda_r^{-j}U^j\kappa_r
 \right\|_2=o_r(n^{-1/4}),}\tag{342}
$$
$$
 \boxed{\displaystyle
 \sup_{|s|\le h}\sup_{y\ge3}
       \frac{(U^n\mu_{u+s})(y)}{r_M(y)}\ll_{a,c_1} n^{-1/2}.}\tag{343}
$$
第一式为普通范数，第二式才除以回访数。

### 首次越界时的精确相位

在 [T117 式 (292)](window.md) 中，在积分内乘 $e^{i\omega_r v}$，该因子模为 1。反读辅助增量后，首次越界时间 $k$ 处 $v=L+S_k-s$，$L=n^{1/10}$，$s\in[0,\ln2)$。因为 $S_k\in k\ln2+h\mathbb Z$，有
$$
 e^{i\omega_r v}=\lambda_r^k e^{i\omega_r(L-s)} .
$$
记 $\rho_{L,r}=\int_0^{\ln2}b(s)e^{i\omega_r(L-s)}\mu_{L-s}\,ds$。于是取 $I=[u,u+h)$，单格点概率的计算完全同 T117，给出
$$
 Q_{n,r}=\lambda_r^n e^{-i\omega_r u}
       \sum_{j<n} f_j\lambda_r^{-j}U^j\rho_{L,r}
       +O_{\ell^2}\big((L+\ln^2 n)\ln n/\sqrt n\big).
$$
权重依赖的是越界前的原高度。若在越界以后直接把相位均匀化，就会漏掉 $\lambda_r^{-j}$。

另取 $I=(L,\infty)$，用
$$
 \int_L^\infty e^{i\omega_r v}\mu_v(x)\,dv
 =\frac{\max(e^L,x)^{-1+i\omega_r}}{1-i\omega_r}.
$$
积分与 $v_r/(1-i\omega_r)$ 的 $\ell^1$ 差为 $O(1+L)$。按 (292) 的证明对每个 $m\le n$ 作比较，除以 $\lambda_r^m$ 并换成无限时的 $b(s)$，由 [T131 的核恒等式](harmonic.md) 有
$$
 \sup_{m\le n}
 \left\|K_{m,r}\left(\rho_{L,r}-\frac{\kappa_r}{1-i\omega_r}\right)\right\|_2
 \ll_r1+L .
$$
对 $f_j$ 分部求和即得 (342)。

### 一致的单点上界

先对 $Q_{n,0}$ 在替换 $\rho_{L,0}$ **之前**的 (292) 使用单格点计算。固定越界余量 $s$。在 $j\le\sqrt n\ln n$ 时，概率不超过 $C_a n^{-1/2}e^{-c_a j^2/n}+C_a(L+\ln^2 n)/n$。按长 $M$ 的窗口求和，在每窗
$\sum_j(U^j\mu_{L-s})(y)\le r_M(y)$。各窗高斯最大值之和有固定上界，余项只花 $O((L+\ln^2 n)\ln n/n)$。其余 $j$ 及转移误差在普通范数上比任意负幂小。积分得 $Q_{n,0}(y)\ll r_M(y)/\sqrt n$，估计对高度再平移有界量一致。由 $\mu_v\le(3h/2)\nu_{e^v}$ 推出 (343)。不能把 (342) 的余项直接当成此单点精度。

## T133　去掉区间平滑

令 $\mathcal P$ 为主环外的环上点，$\mathcal N$ 为所有非周期点，令
$$
 \mathcal K_C=\sum_{r\in\mathbb Z}\frac{|p_{C,r}|^2}{1+\omega_r^2}
 \qquad(C\ {\rm 逃逸}).
$$
由 (335) 各项绝对收敛，总和也收敛。则
$$
 \boxed{\begin{aligned}
 \lim_n\sum_{y\in\mathcal P}R_n(y)^2
   &=\Psi(a)^2\sum_{\substack{C\ne C_1\\ C\ {\rm 周期}}}q_C^2/l_C,\\
 \lim_n\sqrt n\sum_{y\in\mathcal N} R_n(y)^2
   &=J(a)\sum_{C\ {\rm 逃逸}}\mathcal K_C,\\
 \lim_n M\sum_{y\ge3} R_n(y)^2/r_M(y)
   &=\Psi(a)^2\sum_{\substack{C\ne C_1\\ C\ {\rm 周期}}}q_C^2
       +c_1 J(a)\sum_{C\ {\rm 逃逸}}\mathcal K_C .
 \end{aligned}}\tag{344}
$$
若按 $\lfloor X\rfloor$ 作实际概率归一化，右边不变。周期项与 (294)–(295) 相同，逃逸项有一个确定的频率修正。特别地，任何未平滑区间出现的极限均与 $u$ 的有界余项无关。

### 第一步　有限个频率的联合极限

固定有限个频率 $r$，考虑这些 $Q_{n,r}$ 的任一固定复线性组合。用 (342)，再将 $\kappa_r$ 限于 $x\le D$，由 (338)、$r_k(y)\le(1+k/M)r_M(y)$ 及对 $f_j$ 分部求和，在 $\sqrt M\|\cdot\|_{[M]}$ 下误差至多 $o_r(1)+O_{r,c_1}(\eta(D))$。具体地，尾和估计中要乘的总因子为
$$
 \sqrt M\sum_{k=1}^n |f_{k-1}-f_k|\sqrt{k(1+k/M)}=O_{a,c_1}(1),\qquad f_n=0.
$$
这同时控制非周期点上的 $n^{1/4}\|\cdot\|_2$ 和环上普通范数，因 $1\le r_M\le M$。

固定 $D$，每个有限首段的项为 $O_D(n^{-1/2})$。在环上，非零频率按周期抽样的等比和有界，对 $f_j$ 分部求和给 $O_{r,D}(n^{-1/2})$。于是只有 $r=0$ 在环上有贡献，系数由 (294)–(295) 给出。逃逸分量中每个源的时间只相差固定平移。舍去有限首段，$f_{t-\chi_C(x)}$ 可换为 $f_t$，差在 $n^{1/4}\ell^2$ 中趋零。由此同一频率的非周期平方和乘 $\sqrt n$ 后极限为
$$
 \frac{1}{d_0(1+\omega_r^2)}
        \int_a^\infty\phi_\sigma(t)^2\,dt
           \sum_{C\ {\rm 逃逸}}|A_{C,r}(D)|^2 .
$$
不同频率的交叉项含公比 $\lambda_r/\lambda_s\ne1$。$\sqrt n f_t^2$ 的最大值和总变差均为 $O(n^{-1/2})$，分部求和即消失。外部模长为 1 的因子不影响上界。用 (340) 送 $D\to\infty$，每个频率的非周期贡献恰为 $J(a)\sum_C |p_{C,r}|^2/(1+\omega_r^2)$。对零频率同一分量计算也适用。

### 第二步　从三角多项式恢复一个端点

给实函数 $w$ 取向量 $h^{-1}\int_0^h w(s)U^n\mu_{u+s}\,ds$。对三角多项式，上段已证明各频率的权重为其傅里叶系数的模平方。令 $w_\epsilon$ 为支撑在 $[0,\epsilon]$、两端为零、在中点取最大值的非负分段线性三角形，归一化为 $h^{-1}\int w_\epsilon=1$，并以 $h$ 为周期。固定 $\epsilon$，可用三角多项式一致逼近。具体可与
$N^{-1}|\sum_{j=0}^{N-1} e^{i\omega_j s}|^2$
按归一化测度作卷积。核非负、均值 1、在零点任意固定邻域外的积分是 $O(1/N)$，由一致连续性即得。函数的统一误差乘 $Q_{n,0}$ 就控制向量误差，(295) 给所需范数有界。极限中的级数由 $|p_{C,r}|\le q_C$ 支配。

最后 $U^n$ 在 $\ell^1$ 中收缩，且对 $0\le s\le\epsilon$ 有 $\|\mu_{u+s}-\mu_u\|_1\le2s+O(e^{-u})$。因此三角形加权的向量与 $R_n$ 之差 $D_n$ 满足
$$
 M\|D_n\|_{[M]}^2
 \le M\sup_{y\ge3}\frac{|D_n(y)|}{r_M(y)}\,\|D_n\|_1
 \ll\epsilon+e^{-u}
$$
其中用了 (343)。每个固定频率的系数趋于 1，所有系数模长至多 1。令 $\epsilon\downarrow0$，按绝对收敛的级数取极限，得到 (344)。这一步只从右边逼近高度，未把区间的两个端点视为同一个点。
