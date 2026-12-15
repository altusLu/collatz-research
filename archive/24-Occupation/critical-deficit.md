# XXIV　T334　只读首次到 1 的临界逆字层，直接控制式 (221)

[总览](README.md) · [每代正项](critical-level.md) · [入口响应](critical-source.md) · [原平方和](deficit-square.md) · [单个窗口](critical-window.md)

令 $\kappa=\ln3/\ln(4/3)$。对 $h\ge1$ 只取一层 $n=4h$，记 $Y_h=Z_{4h,h}$ 为 (851) 的正有理数，$Y_0=1$。令
$$
 h_j=\lfloor (j+1)/\kappa\rfloor,\qquad
 d_j^+=(d_0-Y_{h_j})_+,\quad d_0=\ln(4/3)/2 .
$$
本页 $h_j$ 是代数，不是此前的首次到达质量。则
$$
 \boxed{\begin{aligned}
 \sum_{j\ge1}\left|d_0-Y_{h_j}-s_j\right|&<\infty,\qquad
          s_j=\nu\{H>j+1\},\\
 \lim_{h\to\infty} Y_h&=d_0 p,\qquad
 \sum_{h\ge0}|Y_{h+1}-Y_h|<\infty .
 \end{aligned}}\tag{857}
$$
由 (851)、(856) 先得 $\sum_h |Y_h-\nu\{V\le h\}|<\infty$，这给出极限与总变差。每个 $h_j$ 重复至多 4 次，再用 (758) 得第一行。此处的 $p$ 是正整数主分量的自然密度。

## 1　不去掉额外周期均值

由 (681)–(683) 和 (857)，存在绝对常数使
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+\sum_{j=1}^n (d_j^+)^2\\
 &\quad +\min\left\{\frac{(\sum_{j=1}^n d_j^++C)^2}{102225496},
            C n^{-1/10}\left(1+\sum_{j=1}^n d_j^+\right)^{21/10}\right\}.
 \end{aligned}}\tag{858}
$$
确实 $s_j\ge0$，取正部后差仍绝对可和，二者一致有界，故平方误差也是常数级。环上的总量至多 $nz+O(1)\le\sum_{j=1}^n d_j^++O(1)$，其中 $z=d_0(1-p)$。若不调用 (527) 可只取最小值第一项，若不调用 T127 的环长界可把分母换成 1。已知无额外环时可删掉整个最小值。

特别地
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \ \Longleftrightarrow\
 \limsup_{h\to\infty}Y_h\ge d_0
 \ \Longleftrightarrow\
 \limsup_{h\to\infty}\sum_{y\in\mathcal G_h}W(y)\ge d_0 .}\tag{859}
$$
由 (852)、(857) 两个上极限实际上都是同一个极限 $d_0p$。达到 $d_0$ 时 $z=0$，任何其他周期都会由 (460) 贡献严格正的分量质量，故环项为空。再用 (858) 得消失。反向用 T110。

## 2　正项组织解决了哪一步

(859) 的最后一个量只求和于已能证明首次到达 1 的整数，每个 $y$ 的 $W(y)$ 由有限逆字可逼近，且 (849) 给出统一上下界。但 $\mathcal G_h$ 中通过同一 $R$ 步的不同前驱分布依赖实际三进制余数。把 $k$ 按 $C_k/2^{2k+1}$ 独立分配会丢掉这个依赖。仍未证明这些正项代际总质量达到 $d_0$。

若只想使用远小于 $n$ 的一个代数，(857) 中绝对可和但未知速率的误差会被环项放大。下一页将改用一段带显式权重的相邻层，先取**有方向的上界**再放大。
