# XXIV　T125　只用两个有限整数区间的最大单点差

[本轮总览](README.md) · [两窗增量](increment.md) · [临界试验](critical.md) · [首次越界](window.md)

取 $X_n=2^{\lfloor d_0n/\ln2\rfloor}$，$Q_n=U^n\nu_{X_n}$，$\nu_X$ 由 [式 (289)](window.md) 给出。定义
$$
 D_n(y)=\sqrt{2n}\,Q_{2n}(y)-\sqrt n\,Q_n(y),\qquad
 c_*=\frac{2(\sqrt2-1)}{d_0\phi_\sigma(0)},\qquad
 M=\lfloor c_*\sqrt n\rfloor .
$$
这里 $D_n(y)$ 是端点函数，区别于 [T120](fibres.md) 的纯字计数 $D_b$。$Q_{2n}$ 使用自己的 $X_{2n}$。两次都以实际正整数生成有限支集。

有
$$
 \boxed{\displaystyle
 \lim_n\sup_{y\ge3}\frac{(D_n(y))_+}{r_M(y)}
  =\frac{d_0\phi_\sigma(0)}4\max_{C\ne C_1}q_C,
 \qquad
 \lim_n\sup_{y\ge3}\frac{(-D_n(y))_+}{r_M(y)}=0.}\tag{317}
$$
所以只需证明右向差的统一上界
$$
 \liminf_n\sup_{y\ge3}
     \big(\sqrt{2n}\,Q_{2n}(y)-\sqrt n\,Q_n(y)\big)_+=0
 \tag{318}
$$
也等价于 (221) 的消失。充分性由 (317)，必要性由 [T110](../23-Internal/bridge.md) 及主环外全部 $r_M=1$。有限目标的个数最多是 $3X_n+3X_{2n}$。取同一个固定 $y$ 验证 (318) 不能控制移动的最大值。

## 1　将两层的固定首项消掉

定义 $g(t)=\phi_\sigma(d_0 t/\sqrt2)-\phi_\sigma(d_0t)$，$t\ge0$。该函数非负，$g(0)=0$，有
$$
 \max g=\phi_\sigma(0)/4,\qquad
 \int_0^\infty g(t)\,dt=(\sqrt2-1)/(2d_0).
$$
前一式把 $z=e^{-d_0^2t^2/(4\sigma^2)}$ 代入，再最大化 $z-z^2$。后式由换元。记 $g_j=g(j/\sqrt n)$，$0\le j<2n$，其余下标取零。对任意 $R\ge3$，
$$
 \boxed{\displaystyle
 \sup_{y\ge3}\frac{\left|D_n(y)-
                 \sum_{j<2n}g_j(U^j\lambda_R)(y)\right|}{r_M(y)}
 \ll \frac{(n^{1/10}+\ln^2 n)\ln n+\ln(2R)}{\sqrt n}+\eta(R).}\tag{319}
$$
必须提高 (290) 的单点精度才能得到此式，直接将 (290) 的 $\ell^2$ 余项乘 $\sqrt n$ 并不足够。

### 终端入点前的误差

在 $n,2n$ 两个 [式 (292)](window.md) 中同时取 $L=n^{1/10}$，用同一个 $\rho_L$。未越界项与远端时间的总范数乘 $\sqrt{2n}$ 后仍比任意负幂小。设 $s\in[0,\ln2]$ 固定。在近端 $0\le j\le\sqrt{2n}\ln(2n)$ 内，(292) 中逐时刻的概率误差为 $O((L+\ln^2 n)/n)$。对任一 $y$，
$$
 \sum_{j\le\sqrt{2n}\ln(2n)}(U^j\mu_{L-s})(y)
       \ll (\ln n) r_M(y).
$$
因为每段长 $M$ 的时窗对任一源至多保留 $r_M(y)$ 次。于是相减后，可先以 $\sum_{j<2n}g_j U^j\rho_L$ 代替 $D_n$，在 (319) 的范数下只损失首个误差项。将较短的高斯项补到 $2n$ 的代价指数小。

### 换成原核时保留边界向量

令 $v(x)=1/x$，$v^L(x)=v(x)-1/\max(e^L,x)$，有 $\|v^L\|_1\ll1+L$。令
$$
 b_l(s)=\Pr(\min_{1\le i\le l}S_i>s),\qquad
 \gamma_l=\int_0^{\ln2}(b_l(s)-b(s))\mu_{L-s}\,ds .
$$
则 $\|\gamma_l\|_1\ll e^{-cl}$。对无界区间 $(L,\infty)$ 重读 (292)，得到比 (293) 更详细的分解
$$
 K_j(\rho_L-\kappa)=v-U^j v^L-\sum_{l=1}^{j}U^{j-l}\gamma_l
                          +O_{\ell^2}(\varepsilon_{2n}),\qquad 1\le j\le2n.
$$
在 $\sum_{j=1}^{2n}(g_{j-1}-g_j)K_j(\rho_L-\kappa)$ 中，$v$ 的总系数是 $g_0=0$。其余使用
$$
 |g_{j-1}-g_j|\le \frac C{\sqrt n}(1+j/\sqrt n)e^{-c j^2/n}.
$$
对 $U^j v^L$ 按长 $M$ 的块求和，每个块中每源在 $y$ 至多出现 $r_M(y)$ 次，块上最大系数之和 $O(n^{-1/2})$。对任意固定 $l$ 的 $U^{j-l}\gamma_l$ 同样成立，起点时移不影响块内次数。再对 $l$ 求和。总误差除以 $r_M$ 后为 $O((1+L)/\sqrt n)$。

### 从原核换成有限正源

在 [式 (278)](vector.md) 所用的源分解中，$\kappa-\lambda_R=(U-I)v_R-e_R+a_R$。第一项按相邻 $g_j$ 的差求和，因 $g_0=0$，以上估计给 $O(\ln(2R)/\sqrt n)$。第二项用 $\|e_R\|_1\ll1/R$，每块的 $\sup g_j$ 之和有界。对 $a_R$ 用 [式 (316)](increment.md) 的分段法，每个源段的前 $l$ 步的 $\ell^2$ 范数之和 $\ll X^{-3/8}$，后续以 $U^l a_X$ 的 $\ell^1$ 范数乘各块最高权重之和。得 $\eta(R)$，即证 (319)。

## 2　确定最大值

先固定 $R$。同一周期分量的环上点，按步长 $l_C/\sqrt n$ 作黎曼和，再除以 $r_M\sim c_*\sqrt n/l_C$，每个源都留下
$c_*^{-1}\int g=\phi_\sigma(0)/4$。最终入环的有限首段因 $g(0)=0$ 消失。

同一逃逸分量的有限源，对各目标都至多贡献自身质量乘 $\max g$。取 $t_*>0$ 使 $g(t_*)=\max g$，从同一分量固定代表前移 $\lfloor t_*\sqrt n\rfloor$ 步，其他有限源命中时间只差固定平移。因此该点达到极限上界。不同分量互不相交，取最大值后用 [式 (287) 证明中的一致估计](overlap.md) 放大 $R$，即得 (317)。

**算术问题。** (319) 对全部目标给出同一方向的近似非负性。尚无反方向的统一上界。要使 (318) 成立，必须解释为何没有末点能在更大区间的第 $2n$ 步持续多获得 $n^{-1/2}$ 量级的质量。
