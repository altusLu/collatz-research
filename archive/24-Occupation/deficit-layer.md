# XXIV　T263　每层主环缺额等于未达权加一个绝对可和误差

[总览](README.md) · [累计缺额](principal-gap.md) · [固定入口](entrance-law.md) · [原量新上界](deficit-square.md) · [平移差](deficit-shift.md)

取 $H(x)$ 为首次到 1 的时间，$h_k=\sum_{H(x)=k}1/x$，$d_0=\tfrac12\ln(4/3)$。本页 $h_k$ 是**到 1 的首达层总量**，不是 (625) 前的入口向量。用 [T243](entrance-law.md) 的 $B,w$。令
$$
 a_j=d_0-h_{j+1},\qquad
 s_j=\sum_{H(b)>j+1}w(b),\qquad j\ge1 .
$$
有
$$
 \boxed{\displaystyle
 \sum_{j\ge1}|a_j-s_j|<\infty,\qquad
 s_j\downarrow z=d_0(1-p),\qquad
 z=\lim_j a_j .}\tag{679}
$$
同样适用于 (664) 的 $w_\mu$。此处 $a_j$ 可以为负。不能直接声称 $h_{j+1}$ 全程不减，或者一个有限层就给出了密度下界。

## 1　从整条主环取差

写 $O_1=\{1,2\}$，记 $f(O)=\sum_{y\in O}f(y)$。由 (627)，
$$
 P_n(O_1)=\sum_{k=0}^{n+1}h_k
         =\sum_{j=1}^n(d_0-s_j)+Q_n(O_1)+J_n(O_1).
$$
$Q_n(O_1)$ 由 (623) 收敛且与其极限的差绝对可和，故有有限总变差。$J_n(O_1)=\sum_{i<n}\sum_b r_i(b)1_{\{T^{n-i}b\in O_1\}}$ 的总变差至多 $\sum_i\|r_i\|_1$，因为固定 $i,b$ 时从 $n>i$ 开始的指示量只会由 0 变 1 至多一次。取相邻项差得 (679)。若只取主环的一个点，入环后奇偶交替，最后这一步不能照用。

设 $L_n=\sum_{j=1}^n U^j w$。由同样的分解，
$$
 \boxed{\begin{aligned}
 \sum_{j=K+1}^{K+n}s_j
    &= n d_0-P_{K+n}(O_1)+P_K(O_1)+O(1),\\
 \sum_{j=K+1}^{K+n}s_j^2
    &=\sum_{k=K+2}^{K+n+1}(d_0-h_k)^2+O(1),\\
 \sum_{y\in O_C} L_n(y)&\le n\,w(C)\qquad(C\ne C_1\text{ 周期}).
 \end{aligned}}\tag{680}
$$
前两行的误差实际为 $o_{K\to\infty}(1)$，一致于 $n$。平方比较只需两列有界。特别地，原来的 $D_n=nd_0-P_n(O_1)$ 与 $\sum_{j=1}^n s_j$ 仅差有界量。$h_0+h_1=P_0(O_1)=3/2$ 不能丢掉再写精确等式。

## 2　有限正下界需要什么

若记 $\delta_K=\sum_{j>K}|a_j-s_j|$，则任意 $n\ge1$ 有
$$
 0\le z\le s_{K+n}
 \le d_0-\frac1n\sum_{k=K+2}^{K+n+1} h_k+\delta_K/n .
$$
这给出为什么**整段平均**比单独挑一个高层有优势。$\delta_K\to0$ 已证，尚未将它数值化。即使知道一段在机器精度范围内很接近 $d_0$，也没有给出无限多段的趋零估计。
