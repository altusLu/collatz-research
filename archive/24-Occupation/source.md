# XXIV　T119　原逆像权重在临界起点高度以外的消失上界

[本轮总览](README.md) · [时间权重](window.md) · [末点上的截断](descent.md) · [完整式 (221)](../22-Balance/limits.md)

[式 (282)](descent.md) 按末点是否被小起点轨道访问截断。这里直接截断原像 $x$。定义
$$
 P_{n,>X}(y)=\sum_{\substack{x>X\\T^n x=y}}\frac1x,\qquad
 \Psi(t)=\int_t^\infty\phi_\sigma(z)\,dz,\qquad
 h=\ln3,\quad \sigma=h/2,\quad d_0=\ln2-h/2.
$$

## 1　完整平方和的高起点部分

若 $X=\exp(d_0 n+w)$，$\sqrt n\le w$，则有绝对 $c,C>0$ 使
$$
 \boxed{\displaystyle
 \frac1n\sum_{y\ge3}P_{n,>X}(y)^2
       \le C e^{-cw^2/n}+C e^{-c\ln^2 n}.}\tag{298}
$$
这里允许 $w$ 任意大，甚至可把左边目标扩展到全体正整数。特别当 $w/\sqrt n\to+\infty$ 时，所漏向量的普通范数为 $o(\sqrt n)$。由三角不等式，在 (221) 的消失判据中可把所有源限制为 $x\le X$。没有声称在存在额外周期的情况下，两种平方和的**差**一定为 $o(n)$，因为还存在交叉项。

**证明。** 取 [式 (292)](window.md) 中 $m=n,\ L=n^{1/10},\ I=[\ln X,\infty)$。该积分的源在 $x\le X$ 上还多出 $1/X$，逐项非负，故可以直接给原尾部上界。越界时间 $k=n-j$ 对应的事件必有
$$
 S_k-d_0k\ge w-L+s+d_0j\ge w/2+d_0j
$$
对大 $n$ 成立。其概率至多 $C\exp[-c(w+j)^2/n]$，由 (292) 前的指数矩估计。乘长度 $\ln2$ 后在所有 $j\ge0$ 求和至多 $C\sqrt n e^{-c' w^2/n}$。这是越界部分的 $\ell^1$ 界，未越界和比较误差的 $\ell^2$ 范数至多 $\varepsilon_n\ll e^{-c''\ln^2 n}$。平方即得。小 $n$ 时用固定层全平方和有限，增大常数。

## 2　若只多走常数个标准差

取 $X=e^{d_0n+a\sqrt n+O(1)}$，$a$ 固定实数。由 [T118](critical.md) 同样的分量记号，有
$$
 \boxed{\begin{aligned}
 \lim_n\frac1n\sum_{y\in\mathcal P}P_{n,>X}(y)^2
 &=\left(\int_a^\infty\Psi(t)\,dt\right)^2
     \sum_{\substack{C\ne C_1\\ C\ {\rm 周期}}}\frac{q_C^2}{l_C},\\
 \lim_n\frac1{\sqrt n}\sum_{y\in\mathcal N}P_{n,>X}(y)^2
 &=d_0\int_a^\infty\Psi(t)^2dt\sum_{C\ {\rm 逃逸}}q_C^2.
 \end{aligned}}\tag{299}
$$
这表明 (298) 的 $\sqrt n$ 尺度在允许额外周期的推导中有意义。

**推导。** 仍用 $I=[\ln X,\infty)$。现在要取两端等式，先扣除 $x\le X$ 多出的 $1/X$，其推送后普通 $\ell^2$ 范数至多 1。对 $j>\sqrt n\ln n$ 仍有指数尾界。对 $j\le\sqrt n\ln n$，如 [T117 第 3 节](window.md) 先保留 $\lceil\ln^2 n\rceil$ 个最小值条件。余下 $r$ 步的单格点近似在 $r+1$ 个实际格点上误差累计 $O(r^{-1/2})$，外部高斯尾指数小。用密度导数绝对可积把格点和换成高斯尾积分，另付 $O(r^{-1/2})$。所以每个 $s$ 上的概率为
$$
 b(s)\Psi(a+d_0j/\sqrt n)+O_a((L+\ln^2 n)/\sqrt n).
$$
对全部时刻相加，总误差的普通范数 $\ll_a 1+(L+\ln^2 n)\ln n=o(n^{1/4})$。对 (293) 分部求和，系数 $\Psi(a+d_0j/\sqrt n)$ 单调且至多 1，故把 $\rho_L$ 换成 $\kappa$ 只加 $O(1+L)$。所得 $P_{n,>X}/\sqrt n$ 正是 (290) 中把 $\phi_\sigma$ 换成 $\Psi$ 的形式，误差 $o(n^{-1/4})$。在 $[a,\infty)$ 上，$\Psi$ 及其导数都有高斯型尾部，[T118 第 3 节](critical.md) 的两种分量核算逐项适用。

**方向核对。** 高起点部分需要在第 $n$ 步前完成较大的净下降，故 (299) 出现上尾 $\Psi$。它的非周期部分即使有逃逸也只是 $\sqrt n$ 量级，不能用此处的 $o(n)$ 推出完整非周期平方和消失。
