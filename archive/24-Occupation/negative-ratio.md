# XXIV　T400　用多项式小的负尾直接读出主分量密度

[总览](README.md) · [固定负尾](negative-law.md) · [实际入口时限](negative-clock.md) · [原量上界](negative-bound.md)

对 $l\to\infty$ 取 $Y=2^l,\ N=\lfloor\beta l\rfloor$，仍有 $\beta=\ln2/d_0$。以下取
$$
 r_N=\left\lceil\sqrt{N\lfloor\log_2 N\rfloor}\right\rceil,\qquad
 u_N=r_N/\sqrt N,\qquad
 b_N=2^{-N}\!\sum_{a\le(N-r_N)/2}\binom Na .
$$
$S_N=2A_N-N$。定义一个只用整数和分数的比例
$$
 \boxed{\begin{aligned}
 R_l&=\frac{2^{N-l}\#\{1\le x\le2^l:S_N(x)\le-r_N\}}
                 {\sum_{a\le(N-r_N)/2}\binom Na},\\
 \lim_{l\to\infty}R_l&=p,\qquad
 [\text{式 (221) 消失}]\ \Longleftrightarrow\
                  \limsup_l R_l\ge1 .
 \end{aligned}}\tag{1046}
$$
后一个 1 是以全部字数作归一化后的**精确门槛**。分子读取的只是其中起点代表不超过 $2^l$ 的部分。可由 $4^N\le4^l3^N<4^{N+1}/3$ 确定 $N$，不需浮点数。

## 1　主分量上的负尾，保留真实延迟

记 $h_b=H(b)$。对 $H(x)\le N$，由 $H(x)=\tau(x)+h_b$ 且 $1,2$ 完全交替，
$$
 -S_N(x)=\frac{J-h_b}{\kappa}
  +\frac{2}{\ln3}\big(\ln x-d_0N+\Delta_{H(x)}(x)\big)
                       -1_{\{N-H(x)\ {\rm 奇}\}}.
$$
这里的 $\Delta_{H(x)}$ 是**首次到 1 以前**的总修正。上界只需 $(1+\ln(N+1))/3$，不使用大规模低位计算。删 $x<YN^{-D}$ 的比例 $O(N^{-D})$ 后，余项一致为 $O_D(\ln N)$。若 $H(x)>N$ 且仍在主分量，则此前无重复，$-S_N=O(\ln N)$ 的上界由 (1044) 证明中的乘积式得到。

因此主分量通过测试的概率，被 $J\ge h_b+\kappa r_N\pm C_D\ln N$ 的两条半直线夹住，$h_b=\infty$ 时不取。对其中 $h_b\le C_1\sqrt{N\ln N}$ 的项，这样移动下端只引起正态尾 $O((\ln N)^{3/2}/\sqrt N)$ 的相对变化。用 $\varphi(s)/\Psi(s)\ll1+s$ 对数求导即可。其余项调用 (1040)，选 $C_1$ 充分大，合计小于任意预定负幂。

## 2　额外环不能和主环使用同一修正

对任何非主路径，$\tau\ge N$ 时不可能通过测试。$\tau<N$ 时按 (1044) 证明，入口以前修正至多 $C_\mu$，其后所有奇输入至少为 3。因此
$$
 -S_N\le C+\gamma_* J/\kappa,\qquad \gamma_*<3/4 .
$$
不要求该路径已经入环，甚至不要求它最终入环。由 (1040)，这部分的概率至多
$O(\Psi((u_N-O(1/\sqrt N))/\gamma_*))+O_D(N^{-D})$。相对 $\Psi(u_N)$ 来说，这一项是 $O(N^{-1/2})$。确实 $u_N^2=(\ln N)/\ln2+O(1)$，且
$(16/9-1)/(2\ln2)>1/2$。正态尾的上下界 $\Psi(s)\asymp\varphi(s)/(1+s)$ 可直接积分得到。

## 3　和完整字表作同一门槛的比较

对于 $b_N$，将 (1041) 后的相邻格计算用在正负两侧等权的二项核上，在 $|s|\le C_2\sqrt{N\ln N}$ 的合法格作相对替换，远端用二项指数尾。格点间距为 $2/\sqrt N$，按单调性比较积分有
$$
 b_N=\Psi(u_N)(1+O((\ln N)^2/\sqrt N)),\qquad
 b_N\asymp N^{-1/(2\ln2)}/\sqrt{\ln N}.
$$
固定门槛下的中心极限定理本身不足以作这个除法。由 (1040) 并取 $D$ 充分大，
$$
 \boxed{\displaystyle
 R_l=\frac1{d_0}\sum_{b:\,H(b)<\infty}\nu(b)
       \frac{\Psi(u_N+H(b)/(\kappa\sqrt N))}{\Psi(u_N)}
            +O(\epsilon_N),\qquad
 \epsilon_N=N^{-1/22}\sqrt{\ln(2+N)} .}\tag{1047}
$$
每个固定的有限 $H(b)$ 给出的比趋于 1，所有比都在 $[0,1]$ 内。由 $\nu(C_1)=d_0p$ 即有 (1046)。尤其 $R_l\le p+C\epsilon_N$，但未得对称速度，因为主分量中某些入口的剩余时钟可能很长。

设 $M=\lfloor\kappa\sqrt N/(1+u_N)\rfloor$，$U_M=\sum_{j=1}^M s_j$，其中 $s_j=\nu\{H>j+1\}$。
$$
 \boxed{\displaystyle
 c\,U_M/M-C\epsilon_N\le 1-R_l
                              \le C\,U_M/M+C\epsilon_N .}\tag{1048}
$$
因为 $1-\Psi(s+v)/\Psi(s)\asymp\min(1,(1+s)v)$ 对 $s,v\ge0$ 成立。上界按下降的密度积分，下界只积长 $\min(v,1/(1+s))$ 的一段。无穷延迟的比定义为零。按 $b$ 求和后，$\sum_b\nu(b)\min(M,H(b))$ 与 $U_M$ 相差至多 $2d_0$，$1/M\ll\epsilon_N$。这一步说明负尾缺额里具体还压着哪一段未达权重。
