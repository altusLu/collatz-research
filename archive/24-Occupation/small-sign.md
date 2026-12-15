# XXIV　T416　在平方多个起点上只取一次有符号和，另查低区的重复

[总览](README.md) · [小样本](low-sample.md) · [等权总和](ordinary-sign.md) · [整数超线检验](small-count.md)

先取 $R\ge\max(3,n)$，$1\le m\le n$。$r=r_{n,R}$ 如 (1076)，取
$D=(1+(J_t(R))_+)/m$，这里 $J_t$ 用 (1088) 的全部整数及所有符号，亦可用 (777) 的累计模 4 分数。对 (663) 的任一组参数，如果 $t\ge m+\mu^{-1}\log_2 R$，则
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll(1+r)\left(\frac{mD}n+D^2+R^{-2g}\right)
                         +\frac{n^{2-g}}{R^{1+g}}+\frac1n .}\tag{1094}
$$
证明从 (1077) 的内和取 $s_j^{[R]}+C R^{-g}$，其中 $s_j^{[R]}=\nu\{b\le R:H(b)>j+1\}$。它的头 $m$ 项平方和至多 $2d_0 U_m^{[R]}+O(mR^{-2g})$，后段每项至多 $U_m^{[R]}/m+CR^{-g}$。用 (1088) 第三行、(1073) 以及 (664) 得 (1094)。这里仅用了低处正权的单向比较，省掉 (773) 的相对精度。平方时可整体用三项平方和的三倍，不得漏掉高处与低处同一末点的贡献。

## 1　走到平方根时间，或只走对数时间

取 $R=n^2,\ l=\lceil\log_2 R\rceil$，对充分大 $n$，以下两组都成立
$$
 \boxed{\begin{aligned}
 &(t,m)=(\lfloor\sqrt n\rfloor,\lfloor\sqrt n/2\rfloor)
                                  &&(g=0.046\text{ 或 }0.0571),\\
 &(t,m)=(5l,\lfloor l/20\rfloor)
                                  &&(g=0.046),\\
 &\frac{\mathcal E_n(2^n)}n\ll (1+r)D^2+r n^{-4g}+n^{-3g} .
 \end{aligned}}\tag{1095}
$$
第一组直接由 (1094)，且 $m^2\le n$ 及 $D\ge1/m$。第二组取 $\mu=1/128$，用 (1017) 得 $\Pr_R\{\tau>t-m\}\ll e^{-cl}$，因为 $\beta=\ln2/d_0<4.95$。故
$$
 U_m^{[R]}\ll\mathbb E_R(m\wedge H(b))
           \le L_t(R)+O(m e^{-cl})
           \ll1+(J_t(R))_+ .
$$
首个比较按 (1080)，其余与 (1094) 相同。(1095) 只须在未知的低区重复项上保留 $r$。观测到负总分时仍保留 $1/m$，并未把格点误差设为零。

## 2　晚于临界的标度

对整数 $R\to\infty$，令 $m_*=t-\ln R/d_0\to\infty$ 且 $m_*\gg t$，有
$$
 \boxed{\begin{aligned}
 L_t(R)/m_*&\longrightarrow1-p,\qquad
 \xi(1-p)\le\liminf J_t(R)/m_*\le\limsup J_t(R)/m_*\le1-p,\\
 [\text{式 (221) 消失}]&\iff\liminf J_t(R)/m_*\le0 .
 \end{aligned}}\tag{1096}
$$
此处用 $\mu=1/128$ 即可，因为 $J_t(R)$ 不使用入口。由 (1017) 及 (662)，$\mathbb E_R|\tau-\ln R/d_0|=o(\ln R)$。先改实际时长为 $m_*$，误差除以 $m_*$ 后为 $o(1)$。由 (771) 可将 $(m_*\wedge H(b))/m_*$ 的期望换成固定分布 $\nu/d_0$，再用有界收敛。用 (1088) 和 T110 得余下各项。

特别地，第二组的真实差额只剩约 $0.18116\,l$ 步。原来从 (778) 的 $\ln R=o(t)$ 条件看不出这个时钟是否可用。等价性并不把有限的 $r$ 检验扩展到所有层。若仅知 $D$ 有小量的子列，需先由 (1096) 排除非主密度，再用 T110 排除额外环。
