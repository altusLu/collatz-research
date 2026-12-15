# XXIV　T390　普通整数的全部前缀，在临界时间以前有指数浓缩

[总览](README.md) · [入口前分段](speed-segments.md) · [临界末位](phase-odd.md) · [高起点与低起点](speed-energy.md)

令 $A_i=A_{[0,i)}$，$T^0x=x$。对 $X\ge1,\ n\ge1$ 记
$$
 k_X=\min(n,\lfloor\ln X/d_0\rfloor),\qquad
 \mathbb P_X(F)=X^{-1}\#\{1\le x\le X:F(x)\}.
$$
若 $X$ 不是整数，右边是次概率。对每个固定 $0<\delta<1/2$，存在 $c_\delta>0$，使
$$
 \boxed{\displaystyle
 \sup_{X\ge1}\mathbb P_X\left\{
    \max_{0\le i\le k_X}|A_i-i/2|\ge\delta n\right\}
        \ll_\delta e^{-c_\delta n}.}\tag{1016}
$$
可同时在所有 $[i,j)\subset[0,k_X)$ 检查，阈值仍为 $\delta n$，只需先将 $\delta$ 换成一半。特别在 (954) 中取 $X=2^l$，$n=\lfloor\beta l\rfloor$，$\beta=\ln2/d_0$，有 $k_X=n$。这已远过长度 $l$ 的完整奇偶字范围。

## 1　首次入口的时间夹逼

$X\ge2^n$ 时，按完整周期补全，逐个前缀用二项尾即可。设 $1\le X\le2^n$。沿用 (1013) 的速率入口，$t=\tau(x)\le128 n,\ b=\psi(x)$。对每个充分小的固定 $\epsilon>0$，除掉 $\mathbb P_X$ 质量 $O_\epsilon(e^{-c_\epsilon n})$，有
$$
 \boxed{\begin{gathered}
  X e^{-\epsilon n}\le x\le X,\qquad b\le e^{\epsilon n},\\
  \max_{0\le i\le t}|A_i-i/2|\le\epsilon n,\qquad
  |d_0t-\ln X|\le (2+\ln3)\epsilon n+C_\mu .
 \end{gathered}}\tag{1017}
$$
第一项直接计数。第二项用 $1/X\le1/x$、(1013) 全取 $1/2$，以及 (663) 给出的 $\sum_{b>Y,\ b\in B_\mu}1/b\ll Y^{-0.046}$，按 $t\le128n$ 求和。对第三项，若 $i<2\epsilon n$ 不必计入。其余 $i$ 有 $\epsilon n\ge(\epsilon/128)i$，用 (1014) 及 $\sum 1/b<\infty$，再对 $i,t$ 求和。此处 (1013)–(1014) 的次指数误差在 $t\le128n$ 上可一致写成 $e^{o(n)}$，对固定 $\epsilon$ 可吸收。第四项由 (1015) 证明中的对数恒等式。

在 $i\le t$ 已有结论。对 $t<i\le k_X$，每一步的中心化增量绝对值为 $1/2$，至多再花
$((2+\ln3)\epsilon n+C_\mu)/(2d_0)$。先取 $\epsilon$ 足够小，再取 $n$ 充分大，即得 (1016)。这个估计没有给入口后续位任何概率律。

## 2　可把未知后段缩到什么程度

取 $X=e^{un},\ 0<u<d_0$ 固定，$r=\lfloor un/d_0\rfloor$。对任意固定 $\delta>0$，除掉指数小的 $\mathbb P_X$ 质量，有
$$
 \boxed{\displaystyle
 \left| A_n(x)-n/2-
      \left(A_{n-r}(\psi(x))-(n-r)/2\right)\right|<\delta n.}\tag{1018}
$$
因为 (1017) 保证 $t\le n$ 且 $|t-r|\le C\epsilon n+O(1)$，在**同一个**入口的真实后段上改变长度只花 $|t-r|/2$。由此也有 $A_n/n\le 1/2+(1-u/d_0)/2+\delta$，但此界允许入口后奇步显著偏多。

**不能由 (1016) 相减推出 (954)。** 在 $n=\lfloor\beta l\rfloor$，累计量即使仅有平方根量级的系统偏移，也可在临界窗的最后一位留下常数偏差。这里两端相差一步时的误差远大于 1。低于临界高度时 (1018) 的第二项更可能是线性量级，不能把它并入误差。下页直接为式 (221) 的平方和保留这段真实推送。
