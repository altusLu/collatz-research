# XXIV　T414　不用识别任何入口的完整有符号和，误差不再含起点位数

[总览](README.md) · [入口前消项](stopped-sign.md) · [任意样本的入口](target-uniform.md) · [时间提前](early-sign.md) · [多项式样本](small-sign.md)

对正整数 $R,t$ 直接计
$$
 J_t(R)=\frac1R\sum_{x=1}^R S_t(x),\qquad
 S_t(x)=\sum_{i<t}\big(2(T^i x\bmod 2)-1\big).
$$
$J_t(R)$ 与 (777) 的 $a_t(R)$ 至多差 1，因为单步模 4 分数等于两相邻符号的平均。以下 $\mu,g,\tau,b=\psi_\mu(x),\nu$ 如 (662)–(665)。取 $\xi=\xi_{2^{48}}$ 如 (764)，或在较小的已验证高度取对应常数。写
$$
 L_t(R)=\mathbb E_R\big[(t-\tau)_+\wedge H(b)\big],
 \quad U_m^{[R]}=\sum_{j=1}^m\nu\{b\le R:H(b)>j+1\},
 \quad U_m=U_m^{[\infty]} .
$$
则一致于 $R,t$ 有
$$
 \boxed{\begin{aligned}
 \xi L_t(R)-C&\le J_t(R)\le L_t(R)+C,\\
 J_t(R)&\le C(1+U_t),\\
 U_m^{[R]}&\le C(1+(J_t(R))_+)
       \quad\left(0\le m\le t-\mu^{-1}\log_2 R\right).
 \end{aligned}}\tag{1088}
$$
这里常数不依赖任一实际轨道的最终归属。尚无结论保证 $J_t$ 总是非正。若换成 $a_t(R)$，三行只改常数。

## 1　主环彻底交替留下的正斜率

在所有 $b$ 和 $j\ge0$ 上
$$
 \boxed{\begin{aligned}
 \xi(j\wedge H(b))-C\ln(2b)
   &\le S_j(b)\le (j\wedge H(b))+1,\\
 S_t(x)&=S_{t\wedge\tau}(x)+S_{(t-\tau)_+}(b).
 \end{aligned}}\tag{1089}
$$
首行按 [式 (764) 的证明](critical-score.md)。在有限首达前用 (399)，在永不到达时每个输入高于已验高度，按实际步数付实乘积修正。首次到 1 以后的奇偶总分只会加 0 或 1。这一步对于有其他零分环的偏移 7237 不成立。第二行中未到达时第二项是零。由 (771)、(663) 对 $\ln(2b)$ 的均值一致有界，结合 (1082) 得 (1088) 第一行。

对 $b\le R$ 的单位由 (1080) 及 (665)，$\Pr_R\{\psi=b\}\asymp\nu(b)$。在第三行条件下 $t-\tau\ge m$，于是
$U_m^{[R]}\le\sum_{b\le R}\nu(b)(m\wedge H(b))\ll L_t(R)$。这一步未把更高的入口当成已经观测的样本。

## 2　非单位入口不能直接除以极限权

对单位入口，用 (771) 和 (665) 得
$\mathbb E_R[1_{\{3\nmid b\}}(t\wedge H(b))]\ll U_t+1$。对 $3\mid b$，极限权 $\nu(b)$ 是零。此时 $b$ 为奇数，$Tb$ 为单位且始终保持单位。令 $v(b)=\psi_\mu(Tb)$，则
$$
 \boxed{\displaystyle
 \sum_{\substack{b\in B_\mu,\ 3\mid b\\v(b)=v}}\frac1b\ll\frac1v
                      \qquad(v\in B_\mu^\times).}\tag{1090}
$$
确实 $v\le Tb\le2b$。在 $v/2\le b\le 2v$，由 (662) 有 $\tau(Tb)\le \mu^{-1}\log_2(2b/v)=O_\mu(1)$，每步最多两个前驱。对 $2^k v<b\le2^{k+1}v,\ k\ge1$，用 (769) 第二行得 $O(2^{-c_\mu k}/v)$，求和即得。

又 $t\wedge H(b)\le1+\tau(Tb)+t\wedge H(v(b))$，首两项按 $\sum_{b\in B_\mu}\ln(2b)/b<\infty$ 计。其余用 (771) 首行和 (1090) 转给单位，得 $L_t(R)\ll1+U_t$。所以 (1088) 上界中也没有 $t R^{-g}$。下界如要从截到 $R$ 的 $U_m^{[R]}$ 恢复完整 $U_m$，一般仍需付 $O(m R^{-g})$。

**与 (777) 的区别。** 首行保留实际剩余时长，不先把每一个起点的时钟错位估成 $\log R$。这使临界的平方根窗口也可使用。上界对所有时限同时成立，即使 $R$ 与 $t$ 互不相干。它仍允许 $U_t$ 线性增长。
