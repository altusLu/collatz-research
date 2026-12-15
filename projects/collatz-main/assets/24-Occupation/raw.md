# T132 · 首次越界

> 分库摘编　T132 · 首次越界。原稿中的轮次、脚本路径和历史依赖沿用原记法。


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
$Q_{n,0}$ 即 T118 的 $Q_n$。有两个估计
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
积分与 $v_r/(1-i\omega_r)$ 的 $\ell^1$ 差为 $O(1+L)$。按 (292) 的证明对每个 $m\le n$ 作比较，除以 $\lambda_r^m$ 并换成无限时的 $b(s)$，由 T131 的核恒等式 有
$$
 \sup_{m\le n}
 \left\|K_{m,r}\left(\rho_{L,r}-\frac{\kappa_r}{1-i\omega_r}\right)\right\|_2
 \ll_r1+L .
$$
对 $f_j$ 分部求和即得 (342)。

### 一致的单点上界

先对 $Q_{n,0}$ 在替换 $\rho_{L,0}$ **之前**的 (292) 使用单格点计算。固定越界余量 $s$。在 $j\le\sqrt n\ln n$ 时，概率不超过 $C_a n^{-1/2}e^{-c_a j^2/n}+C_a(L+\ln^2 n)/n$。按长 $M$ 的窗口求和，在每窗
$\sum_j(U^j\mu_{L-s})(y)\le r_M(y)$。各窗高斯最大值之和有固定上界，余项只花 $O((L+\ln^2 n)\ln n/n)$。其余 $j$ 及转移误差在普通范数上比任意负幂小。积分得 $Q_{n,0}(y)\ll r_M(y)/\sqrt n$，估计对高度再平移有界量一致。由 $\mu_v\le(3h/2)\nu_{e^v}$ 推出 (343)。不能把 (342) 的余项直接当成此单点精度。
