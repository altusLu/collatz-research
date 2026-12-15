# XXIV　T273　系数永不停止的源恰好承载逃逸通量

[总览](README.md) · [系数停止时钟](ladder-integer.md) · [逃逸极限](peak-tail.md) · [损失质量](loss-limit.md) · [同时捕捉周期](tilted.md)

记 $\mathcal I=\{x:\sigma(x)=\infty\}$。本页说明零门槛能做什么，以及为何要把门槛倾斜。

## 1　每条逃逸轨道上都有无穷多个这样的点

若 $x\in\mathcal I$，则 $T^jx>x$ 对每个 $j>0$ 成立。轨道不能最终入环，因为任何正整数环的一圈乘子都小于 1，反复绕行将使 $L_j(x)$ 趋零。因此轨道逃逸。

反过来，逃逸时 $T^j x\to\infty$。由 [T127](cycles.md) 和 [式 (394)](grid.md)，$w_j(x)\ge e^{-0.147}$，故 $L_j(x)=w_j(x)T^j x/x\to\infty$。在 $j\ge0$ 上取 $L_j$ 的最小位置 $t$。不同位置乘子不等，故 $L_i(T^t x)>1$ 对一切 $i\ge1$ 成立。每条尾段都可同样处理，所得点最终均为三进制单位。因为一旦到达单位就始终是单位，从 3 的倍数出发也会在有限步内遇到奇输入而成为单位。

这还给出一个只用零门槛的可检验量。令 $D_m$ 为 $1\le x\le 2^m,\ 3\nmid x,\ \sigma(x)>m$ 的倒数和。则
$$
 \boxed{\displaystyle D_m\longrightarrow\sum_{x\in\mathcal I,\ 3\nmid x}\frac1x,
 \qquad \lim D_m=0\ \Longleftrightarrow\ \text{无逃逸分量}.}\tag{704}
$$
在 $2^{s-1}<x\le2^s,\ s\le m$，只读前 $s$ 位即可。由奇偶字双射及 [式 (589)](six-blocks.md) 的 $5/8$ 字权，个数至多 $2^{0.95007s}$。所以 $x>R$ 的尾一致为 $O(R^{-0.04993})$，固定有限个源再逐个取极限。首项 $x=1$ 需单列。这个尾界没有限制固定小源在第几步被筛去。

## 2　从记录时刻读取归一化质量

在逃逸分量 $C$ 上置 $w_\infty(x)=\lim_j w_j(x)$。沿其中一条轨道取无穷多个 $y_k\in\mathcal I$，按时刻递增。若 (702) 对 $y_k$ 的某个源 $x$ 有贡献，则 $x$ 也在 $\mathcal I$，因为两段正前缀可拼接。每个这样的源只到达同一 $y_k$ 一次。反过来每个 $x\in C\cap\mathcal I$ 最终到达所有足够晚的 $y_k$。由 (576)，对任意有限个这样的源先取极限，可得它们的 $f$ 之和至多 $e^{0.147}d_0m_{C,-}$。因此可以在全部源上以 $f$ 作可和控制，得到
$$
 \boxed{\displaystyle
 \sum_{x\in C\cap\mathcal I} f(x)w_\infty(x)=d_0m_{C,-},\qquad
 e^{-0.147}d_0q_C\le\sum_{x\in C\cap\mathcal I} f(x)
                        \le e^{0.147}d_0q_C .}\tag{705}
$$
这里 $q_C=d(C)$ 是自然密度，$m_{C,-}$ 是 (363) 中逃逸后保留下来的均值。

## 3　每个分量的精确正项公式

在任意分量 $C$ 上，有
$$
 \boxed{\displaystyle d_0 q_C=\sum_{x\in C} f(x)
       \big(1-1_{\{\sigma(x)<\infty\}} w_{\sigma(x)}(x)\big).}\tag{706}
$$
括号中若时钟无穷便取 1。确实，把 (702) 代入 $\mathcal L(C)=\sum_{y\in C}g(y)G(y)$，非负项换序。每个 $x$ 的内和为 $\sum_{j<\sigma(x)} w_j(x)g(T^j x)$，有限时等于 $1-w_{\sigma(x)}(x)$，无穷时等于 $1-w_\infty(x)$。由 (363) 和 (705) 得结论，周期分量没有第二种源。

因此只证 (704) 的极限为零会剩下整个额外周期项。下一页把前缀门槛由 1 降至 $2^{-j/128}$，使所有可能的额外周期也在同一长期筛内出现。
