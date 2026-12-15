# XXIV　T316　速率入口的到达时刻与到达前的最低高度

[总览](README.md) · [原移位比较](../23-Internal/descent.md) · [有限合流](prefix-entropy.md) · [迟到的对数代价](entropy-delay.md) · [二项尾](entropy-binomial.md)

取 $\mu=1/128$，$\tau=\tau_\mu$。定义
$$
 \lambda=\log_2 3,\quad \alpha=1-\lambda/2,\quad
 \beta=1/\alpha,\quad \sigma_0=\lambda\beta^{3/2}/2 .
$$
本页 $A>0$ 任意固定，隐常数可依赖 $A$。所有概率首先是**普通整数样本**上的计数。辅助位只用于已有总变差估计 (258) 中的另一份实验。

## 1　到达时刻与一条辅助路径相差多少

设 $1\le r\le 2N$，$x$ 在 $1,\ldots,\lfloor2^r\rfloor$ 等权。则
$$
 \boxed{\displaystyle
 \Pr\big\{|\tau(x)-\beta r|>C_A(N^{1/10}+\sqrt{r\ln N})\big\}
                          \ll_A N^{-A}.}\tag{813}
$$
取 $L=N^{1/10}$，$R=N^B$，$B$ 充分大。$r<L$ 时由 (662) 即足够。否则 (258) 适用。以 $\tau_R$ 表首次到达不超过 $R$ 的奇数。由 (771) 的逐点上界及 (663)，任意普通整数样本中 $\Pr(\psi_\mu>R)\ll R^{-0.046}$。若 $\psi_\mu\le R$，则
$$
 \tau_R\le\tau\le\tau_R+128\log_2 R.
$$
这是因为入口本身为奇数，且从所遇小奇数重新用 (662) 即可。

定义辅助路径 $U_i=r-i+\lambda B_i$，$B_i$ 为辅助公平实验前 $i$ 位中的 1 数，$\sigma=\min\{i:U_i\le L\}$。在 (258) 的终端普通区间上，除 $O_A(N^{-A})$ 的概率外也有 $\tau_R\le\tau\le128L$。所以可将 $\tau$ 和辅助 $\sigma$ 放在一个联合实验中，使
$$
 \Pr(|\tau-\sigma|>C_A N^{1/10})\ll_A N^{-A}.
$$
只用总变差内的共同部分取同一值，其余质量任意配对。后面可按给定的 $\tau$ 和 $\sigma$ 各自恢复整数及辅助路径的条件分布。对 $\sigma$ 的上下尾，早到时对 $i\le\beta(r-L)-h$ 逐时刻用二项指数矩，晚到时只需在 $\lfloor\beta(r-L)+h\rfloor$ 一点检查。取 $h=C_A(\sqrt{r\ln N}+\ln N)$，求和后误差为 $O_A(N^{-A})$，证明 (813)。

特别取 $r=N$，$|t-\beta N|\le C\sqrt{N\ln N}$。除 $O_A(N^{-A})$ 的概率外，
$$
 \boxed{\displaystyle
 |\,\tau-t-\beta(\lambda(B_t-t/2)-\alpha(t-\beta N))\,|
                            \le C_A N^{3/10}.}\tag{814}
$$
确实 $\sigma,t$ 都在 $\beta N$ 周围 $C_A\sqrt{N\ln N}$ 的窗口内。在该窗口中对每个 $i$ 与 $t$ 之间的辅助增量作二项估计，偏离均值超过 $N^{3/10}$ 的概率在对所有 $i$ 相加后仍小于任何负幂。用 $U_\sigma\in[L-1,L]$ 和 $U_t=\lambda(B_t-t/2)-\alpha(t-\beta N)$ 即得。没有把 $B_t$ 认成真实轨道前 $t$ 步的奇输入数。

## 2　真实轨道到达前的当前高度

仍取 $x\le2^N$ 等权，令 $Y_t=T^t x,\ Z_t=\min_{0\le i\le t}T^i x$。对上述窗口中的 $t$，除 $O_A(N^{-A})$ 的普通样本以外，在 $\tau>t$ 上有
$$
 \boxed{\begin{aligned}
 0&\le\log_2 Y_t-\log_2 Z_t\le C_A\ln N,\\
 |\,\tau-t-\beta\log_2 Z_t\,|&\le C_A N^{3/10}.
 \end{aligned}}\tag{815}
$$

先取第一次见到 $z=Z_t$ 的时刻 $i$。对固定 $z$ 和 $i$，从起点到这里所有输入不小于 $z$，故 (274) 的短区间法给普通概率至多 $C(i+1)^2/z$（每个源的等权 $2^{-N}\le1/x$）。所以任一档内比例至多 $N^{-D}$ 的例外 $z$，在 $N+1$ 个档、$O(N)$ 个时刻上相加后，代价仍至多 $O(N^{4-D})$。$D$ 可先取足够大。由此可对这个随机选出的 $z$ 使用 (813)，将 $r$ 取为档号，与 $\log_2 z$ 差至多 1。这里不是在选取最小值后重新假设每个 $z$ 等可能。

还要排除 $t-i$ 很长。取 $h=\lceil C_D\ln N\rceil$。若 $z\le2^h$，则 $\tau(z)\le128h$，而 $t-i<\tau(z)$。若 $z>2^h$ 且 $t-i\ge h$，要求前 $h$ 步完全不低于 $z$。按 (709) 的初等字计数及每个高档对 $2^h$ 的整覆盖，其档内比例 $\ll2^{-0.046h}$。令 $C_D$ 足够大即可排除。这证明 $t-i=O_A(\ln N)$，由增长界得首行。

最后 $\tau(x)=i+\tau(z)$，且 (813) 在原样本上给 $\tau-t\ll_A\sqrt{N\ln N}$。在 $z$ 上的 (813) 于是先给 $\log_2 z\ll_A\sqrt{N\ln N}$（将根号项吸收到主项），再代回得到 $\sqrt{(1+\log_2 z)\ln N}=O_A(N^{3/10})$。得第二行。
