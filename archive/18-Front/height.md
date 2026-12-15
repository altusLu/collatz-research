# XVIII　回填 T30、T31、T37，缩短模 4 窗口

[总览](README.md) · [XVI 式 (58)](../16-Mixing/passage.md) · [T31、T33](../14-Variance/mod4.md) · [T37](../15-Tails/arithmetic.md)

取 $N=i-1,\ M=2^N$，$x$ 均匀于 $[1,M]$。$T_d$ 在偶数处折半，奇数处取 $(3x+d)/2$。写 $Y_j=T_d^j x,\ e(y)=y\bmod2,\ \lambda=\log_2 3,\ \beta=2/(2-\lambda),\ b=\lfloor\beta i\rfloor$。本页至第 3 节不需要 S、A 或其他外部命题。

## 1　区间、时钟及误差

对任意固定 $d=-1$ 或正奇数 $d$，令 $\tau_l=\min\{j:Y_j\le 2^l\}$，包括偶落点。对任意固定 $A>0$，同时对所有 $C_{A,d}\ln N\le l\le N$，
$$
 |\tau_l-\beta(N-l)|\le C'_{A,d}\sqrt{N\ln N},\qquad
 \log_2Y_b\le C''_{A,d}\sqrt{N\ln N}
 \tag{83}
$$
成立的概率至少为 $1-O_{A,d}(N^{-A})$，且 $\mathbb E\log_2Y_b=O_d(\sqrt{N\ln N})$。

三个原偏移直接见 (58)。这里说明推广至固定大偏移的依据。首次落到 $2^l$ 以下前，全部输入大于 $2^l$，积的对数修正绝对值至多 $C_d t2^{-l}$。对 $t\le10N,\ 2^l\ge C_d' N$，固定落点 $z$、时间 $t$、奇步数 $a$ 的源在以 $v=z2^t/3^a$ 为中心、长度 $O_d(tv2^{-l})$ 的区间，且可取 $v\le2M$。对 $a$ 求几何和，(53) 的每个原像上界只改常数。因此 (58) 的整区间坏字计数、逐层拉回和望远镜求和全部保留。最小目标取 $\lceil C_{A,d}\ln N\rceil$，每步对数变化有固定上界，$b-\beta N=O(1)$。这给出第二式，尾部用 $\log_2Y_b=O_d(N)$。限制在固定正比例的起点集，只改变例外常数。

## 2　跨过等频边界后的累计记分

记 $s_d(y)=1_{y\equiv-d\ (4)}-1_{y\equiv0\ (4)}=e(y)+e(T_d y)-1$，$\Delta_j^d/M=\mathbb E s_d(Y_j)$。对 $j<N-1$ 有精确等频。置 $a_N=\sqrt{N\ln N}$。有更强的同时控制
$$
 \mathbb E\max_{0\le u\le v\le b}
 \left|\sum_{j=u}^{v-1}s_d(Y_j)\right|=O_d(a_N).\tag{84}
$$
证明沿用 (58) 的好事件。依次从 $l=N$ 走到 $\max(\lceil C_{A,d}\ln N\rceil,\lfloor0.9l\rfloor)$，每段至多 $l$ 步，任意部分前缀的奇步数与一半步长之差至多 $B_A\sqrt{l\ln N}$。各段有界几何求和为 $O(a_N)$。最后至 $b$ 若有余段，长度由 (83) 控制。用 (24) 的端点项及两个部分和相减即得，例外上取 $A=3$。同一上界也适用于乘以任意固定的有界源权重，例如是否属于某个固定分量，或同前缀伴点通往 1 的概率。

因此一直到临界时刻，跨过 $N-1$ 后的整段误差在 $M a_N$ 量级以内。**单个时刻**的上界另见[式 (89)](boundary.md)。对 $t=b+h$ 写
$$
 D(b,h)=\frac1{Mh}\sum_{j=b}^{b+h-1}\Delta_j^+,\qquad
 \widetilde D(t)=\frac1{Mt}\sum_{j=0}^{t-1}\Delta_j^+ .
$$
则 $\widetilde D(b+h)=hD(b,h)/(b+h)+O(a_N/(b+h))$。正号在下降段“有大量负净贡献”的推断需要修正。该段可有正负摆动，总贡献已受 (84) 控制。

## 3　无外部输入的线性及更短窗口

正号 $K$ 为首次到 1。$p_c(t)$ 是模 $2^{k_i}$ 类 $c$ 内到 $t$ 仍未到 1 的比例，$I(t)=\langle p_c(t)(1-p_c(t))\rangle$。只要 $h\ge1$，由[式 (26)–(28)](../14-Variance/mod4.md)和 (83)，
$$
 I(b+h)\le\Pr(K>b+h)\le 4D(b,h)+O(a_N/h),\qquad
 D^-(b,h)\ge 2/\lambda-1-O(a_N/h).\tag{85}
$$
负号的正项为余数 1。正号若 $R_0$ 已核实到 1，可将系数 4 改为 $1/\gamma_{R_0}$，其中 $\gamma_{R_0}=2/\lambda-1-(2/\lambda)\log_2(1+1/(3R_0))>0$。常数可依赖固定 $R_0$。用 (26) 乘以主分量的同类权重 $\pi_c(C_1)$，每个非主分量 $D$ 都满足
$$
 \langle\pi_c(C_1)\pi_c(D)\rangle\le
 \frac4h\,\mathbb E\!\left[\pi_{[x]}(C_1)\sum_{j=b}^{b+h-1}s_+(Y_j)\right]+O(a_N/h).
$$
式 (84)–(85) 只对均匀边缘作平均。没有将超时和永久不达等同。

T37 的 $h=5i-b$，对任意固定 $\epsilon$ 及原式 (36) 的 $\delta>0$，$2\Pr(\log_2Y_b>\delta h)=O_{A,\epsilon}(i^{-A})$。甚至可在原必要条件中把窗口起点的对数高度直接上界为 $C_A a_N$，再保留原有的取整和对数项。它没有控制双超时的末点增长，也没有去掉有限迟到。

## 4　T51　只用 P 的推论

取任意 $h/a_N\to\infty$，允许 $h=o(N)$，例如 $h=\lceil\sqrt N\ln N\rceil$。若沿一列有 $D(b,h)\to0$，则由 (85) 整区间超时率趋零。若存在反例，取它的一个固定奇数且不被 3 整除的后继，由 [P 的前驱下界](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 其所有前驱在各充分大下半区有固定正比例，并且全部超时，矛盾。由 (84)，也可要求 $\sum_{j<N'}\Delta_j^+=o(Mh)$，其中 $N'=b+h$。当 $h=o(N)$ 时不能把右端放宽到 $o(MN')$，那会被稀释自动满足。$h=5i-b$ 就是去掉 S 的原 T31 充分方向。
