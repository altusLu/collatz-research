# XXIV　T302　把式 (221) 换成普通整数区间的逐点访问次数

[总览](README.md) · [普通样本](target-tail.md) · [环外入口](ring-floor.md) · [有限有符号和](critical-finite.md) · [逐环投影](deficit-square.md)

本页正向只统计整数次数。记 $U$ 为 $T$ 的推送，$L_n m=\sum_{j=1}^n U^j m$，$m_X=d_0 1_{[1,X]}/X$，$X$ 是整数。取
$$
 N_{n,X}(y)=\#\{(x,j):1\le x\le X,\ 1\le j\le n,\ T^j x=y\},
 \quad W_{n,X}=L_n m_X=(d_0/X)N_{n,X}.
$$
所有重复都计入，计数从第 1 步起，和 (610) 相差一个时间平移。对目标集 $F$ 定义 $A_F=\|1_F P_n\|_2/\sqrt n,\ B_F=\|1_F W_{n,X}\|_2/\sqrt n$。用 (663) 两组参数中的任一组，$\nu=w_\mu$，$g=g(\mu)$，$\epsilon_X=(1+\ln X)^{-1/22}$。

## 1　把相对误差留在原向量上

令 $\zeta=(\psi_\mu)_*m_X$。由 (773)，
$$
 \zeta-\nu=e+f,\qquad |e|\le C\epsilon_X\nu,\qquad
 \|f\|_1\le C X^{-g}.
$$
逐点把差截在 $[-C\epsilon_X\nu,C\epsilon_X\nu]$ 内，正超出集与负超出集分别使用 (773) 即可。$\zeta$ 与 $m_X$ 的轨道窗相差至多 $O(\ln(2X))$ 步，故 $\|L_n(\zeta-m_X)\|_1\ll\ln(2X)$。另有 $|L_n e|\le C\epsilon_X L_n\nu$ 及 (664)。由此对任意 $F$ 和 $1\le L\le n$ 有
$$
 \boxed{\begin{aligned}
 |A_F-B_F| &\ll\epsilon_X A_F+\ln(2X)/\sqrt n+\sqrt n X^{-g},\\
 |A_F-B_F| &\ll(\epsilon_X+X^{-g}/\delta) A_F+
      \ln(2X)/\sqrt n+X^{-g}\sqrt{1+n/L}.
 \end{aligned}}\tag{781}
$$
第二行 $\delta$ 为长不超过 $L$ 的周期的 $\ell\ln2-a\ln3$ 共同正下界。理由同 (614)，对短环用 $L_n|f|(y)\le \lceil n/\ell\rceil\|f\|_1$ 和 (613)，对其他点每源在每点至多访问 $1+n/L$ 次，总访问至多 $n$。这只改进了 $f$ 的代价，$e$ 部分仍用相对界。

## 2　主环外的整张访问表

取 $g=0.0571$，定义
$$
 Z_{n,X}^0=\frac{d_0^2}{nX^2}\sum_{y\ge3}N_{n,X}(y)^2,\qquad
 A=\mathcal E_n(2^n)/n\quad\text{或}\quad\mathcal E_n/n .
$$
有
$$
 \boxed{\displaystyle |A-Z_{n,X}^0|\ll\epsilon_X(1+Z_{n,X}^0)
 \quad\begin{cases}
 X=\lceil n^{8.34}\rceil&\text{所有充分大 }n,\\
 X=\lceil n^{5.84}\rceil&n=v^3\text{，其中 }v\text{ 如 (615)}.
 \end{cases}}\tag{782}
$$
直接用 (615) 的 $L,\delta$，新增加的 $X^{-g}/\delta$ 及最后一项仍是负幂。先移项得 $A_F\ll1+B_F$，再平方。所有样本像不超过 $(3/2)^n(X+1)\le2^n$，故不必筛除高处。若取 $g=0.046$，首行用 $X=(n+2)^{11}$ 和 (781) 第一行也成立。与 (615) 相比，每个源权相同，误差由普通样本的平移估计决定。只在 $Z_{n,X}^0$ 有界时说绝对误差趋零。

## 3　逐环减去均值后的样本可以小很多

以 (681) 的 $\Pi$ 在 $y\ge3$ 上投影。任一连续 $m$ 步单轨道的投影范数至多 $\sqrt m$。非周期点只出现一次，进环以后去掉整圈只剩长度小于一圈的片段，再减均值只会减小范数。故
$$
 \|\Pi L_n(\zeta-m_X)\|_2\ll\sqrt{\ln(2X)},\quad
 \|\Pi L_n(e+f)\|_2\ll\sqrt n(\epsilon_X+X^{-g}).
$$
对第一项要把两端各自的一小段先投影再求和。用 (664) 和 $\|\Pi W_{n,X}\|_2,\|\Pi L_n\nu\|_2\le d_0\sqrt n$，得到
$$
 \boxed{\displaystyle
 \frac1n\left|\|\Pi P_n\|_2^2-\|\Pi W_{n,X}\|_2^2\right|
 \ll\epsilon_X+\sqrt{\ln(2X)/n}.}\tag{783}
$$
所以此处任意 $X\to\infty,\ \ln X=o(n)$ 都足够。一般情况下要实施 $\Pi$ 还需知道周期归属，(783) 本身没有把 (782) 的普通样本规模降到这一范围。
