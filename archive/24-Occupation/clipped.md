# XXIV　T307　用一张等权访问表同时测量额外周期与逃逸

[总览](README.md) · [普通样本](sample-occupation.md) · [小门槛](excess-gap.md) · [环的下界](ring-floor.md) · [一次计数](clipped-sample.md)

只看 $y\ge3$。定义 $f(t)=\min(t^2,t)$ 对 $t\ge0$，取
$$
 Z_n=\frac1n\sum_{y\ge3} f(P_n(y)/d_0),\qquad
 B_{n,X}=\frac1{nX^2}\sum_{y\ge3}N_{n,X}(y)\min(N_{n,X}(y),X).
$$
$N_{n,X}$ 如 T302，全部重复到达都计。$0\le B_{n,X}\le1$。这两个量的单位是概率，定义 $P_n$ 时没有把 $d_0$ 除进去。

## 1　等权样本给出统一的加性误差

记 $\mathcal C,\mathcal X$ 为非主周期分量、逃逸分量，$q_C=d(C)$。则
$$
 \boxed{\begin{aligned}
 |B_{n,X}-Z_n|&\ll\epsilon_X+\ln(2X)/n,\qquad X\ge3,\\
 \lim_{n\to\infty} Z_n
   &=\sum_{C\in\mathcal C}q_C+\sum_{C\in\mathcal X}q_C^2 .
 \end{aligned}}\tag{793}
$$
$Z_n$ 改成只算到 $2^n$ 也成立，由 (273) 的外部平方和界。若 $X\to\infty,\ \ln X=o(n)$，$B_{n,X}$ 也收敛到同一值。对 $X=n$，只用 $n$ 个起点各 $n$ 步。这里的误差没有被 $n$ 次可能的回访放大。

**证明。** 记 $L_n=\sum_{j=1}^n U^j\nu$，$\nu=w_\mu$。在 (793) 中把 $P_n$ 换成 $L_n$，总代价 $O(1/n)$。在周期点上，用 $f$ 的 Lipschitz 常数 2 与 (681) 证明中的 $\sum_{\text{周期}}|P_n-L_n|\ll1$。在非周期点上 $L_n\le d_0$，且
$$
 |f(a)-f(b)|\le |a^2-b^2|\le 2b|a-b|+|a-b|^2.
$$
按 (629) 的证明，$\sum_{\mathcal N} L_n|P_n-L_n|\ll1$，平方误差用 (664)。要保留这里的交叉项绝对值，单凭两个平方和相差有界不够。再由 (771)、(662)，$\|W_{n,X}-L_n\|_1\ll n\epsilon_X+\ln(2X)$。先对有有限一次和的两张正向表用 Lipschitz 比较，得首行。

对有限个固定源，各自在主分量的访问贡献终会停止。每条逃逸路径都没有重复，同一分量中任意有限批路径在有限的各自初段后共享同一尾部。在共同尾上除去两端有限段，每点收到该分量全部给定源权，除以 $d_0$ 后不超过 1，故用平方。每个进入额外周期的源最终每点访问次数线性增长，整环在极限中给出该分量给定质量的一次方。最后用 $f$ 的 Lipschitz 界，删除总质量 $\delta$ 的其余源对归一量至多影响 $2\delta/d_0$。由 (664) 得第二行，不涉及对不同轨道时差的随机化。

## 2　从有界统计量回到原量

存在常数 $C$ 使
$$
 \boxed{\displaystyle
 Z_n\le\frac{\mathcal E_n}{nd_0^2}
 \le C/n+C Z_n+\min\{ C n Z_n^2/102225496,\ C n Z_n^{21/10}\}.}\tag{794}
$$
左端直接。非周期点上由 $L_n\le d_0$ 及上节的误差给 $\sum_{\mathcal N}(P_n/d_0)^2\le n Z_n+O(1)$。对额外周期 $O$ 置 $a_y=P_n(y)/d_0$，$a_O=\sum_{y\in O}a_y$。$L_n/d_0$ 的逐环离均值绝对值至多 1，$P_n-L_n$ 在全部周期上的一次范数一致有界。因此存在常数 $C_0$ 使 $a_y\le a_O/\ell+C_0$。若 $a_O\le2\ell$，直接有 $a_y^2\le(2+C_0) f(a_y)$。

对其余环，$\sum_{y\in O}f(a_y)\ge a_O-\ell\ge a_O/2$，故 $\sum_{O:\,a_O>2\ell}a_O\le 2n Z_n$。同时 (613) 的逐圈构造在**对整圈求和后**给 $a_O\gg n\Delta_O$ 对全部 $n\ge1$ 成立，因为每个入口、每个进入时刻只需命中环上某一点。不能把 (613) 中的下取整直接抹去。按 (527)，$\Delta_O\gg\ell^{-10}$，故
$$
 \sum_{y\in O}a_y^2\le C_0a_O+a_O^2/\ell,\qquad
 1/\ell\le\min\{1/102225496,\ C(a_O/n)^{1/10}\}.
$$
把这些环相加即得 (794)。

(793)–(794) 给出两条不同用法。直接代回去要把误差的回访放大计入。沿任一列先证明 $B_{n,X}\to0$，则由 (793) 及每个分量的正密度排除所有非主分量，再由 (794) 的证明删去整个环项。后一条用法无需给出下降速率。

[下一页](clipped-sample.md) 让有限正向表自己识别回访超过一定份额的目标，保留无条件的有限层比较。
