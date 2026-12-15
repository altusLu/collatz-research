# XXIV　T498　用一个递减的单源幂和控制式 (221)，对重复项另查一次时钟

[总览](README.md) · [原式](../22-Balance/limits.md) · [入口](adjusted-bound.md) · [两条路径](cost-energy.md) · [首访扣权](power-survival.md) · [两项分离](power-repeat.md) · [整数间距](logarithms.md)

取 $g=0.0626$，固定 $1<s\le1+g$。令 $K_n=4n^{11}$，$\alpha_s=1+1/(11s)$。对所有正整数 $n,k$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\ll_s\frac{1+\sum_{j=1}^n V_s(j)}n+n\,C_s(K_n)^{\alpha_s},\\
 \frac{\mathcal E_n}n
 &\ll_s\frac{1+\sum_{j=1}^n V_s(j)}n+n\,V_s(k)^{\alpha_s}.
 \end{aligned}}\tag{1328}
$$
第一行的最后一项只看足够早开始绕圈的源。它使用增量非负的 (1325)，并非要求 $V_s$ 在指定子列上满足某个多项式衰减率。第二行允许选取完全独立的 $k$，只用 (1323) 的递减表。下面给出两者的推导。

## 1　把平方移出单源求和的条件

使用 (1124) 的固定入口权 $\nu$。它在 $B''$ 以外为零，$\nu(x)\ll 1/x$，且 $\#(B''\cap[1,Y])\ll Y^{1-0.062605}$。因此
$$
 \boxed{\begin{aligned}
 \sum_x\nu(x)^2 x^s&<\infty,\qquad
 \nu(A)^2\ll_s\sum_{x\in A}x^{-s},\\
 \frac{\mathcal E_n}{n}
 &\ll_s\frac{1+\sum_{j=1}^n V_s(j)}n+
       \sum_{O:\,\ell_O<n}\frac n{\ell_O}
                   \sum_{x\in F_O(n)}x^{-s}.
 \end{aligned}}\tag{1329}
$$
这里 $O$ 只指非主环，$F_O(n)=\{x:\exists\,0\le i\le n,\ T^ix\in O\}$。首行把正整数按二进制档求和，指数 $s-1-0.062605$ 严格为负，再用柯西。不能直接对全部整数把 $\nu$ 换成 $1/x$ 来证明可和性。

按 (1159) 的证明展开两条路径在 $1,\ldots,n$ 各次访问 $y\ge3$ 的内积。去掉完整重复的乘积费用后，其余由较短一条在主环外的步数上界。逐时刻得 $\sum_{j=1}^n\nu\{H>j+1\}^2$，用首行及 (1324)。若两条路径在同一非主环分别访问了 $b,d$ 步，则环内内积至多 $\min(b,d)+bd/\ell_O$。进入环以前的公共非环部分加上 $\min(b,d)$ 仍计入较短时长。只有 $\ell_O<n$ 且两源均在 $F_O(n)$ 时需要另计至多 $n^2/\ell_O$。在每个这样的集合上分别用首行，除以 $n$，得到 (1329)。

## 2　让短周期的损失在第二个时钟内显现

记一圈修正 $\Delta_O=-\ln a(y)=\ell_O\ln2-r_O\ln3>0$，$r_O$ 是奇输入数。由库内整数间距 (434)，$\Delta_O\gg\ell_O^{-10}$。每个 $x\in F_O(n)$ 且 $\ell_O<n$ 的源，在 $n$ 步以内入环，到 $2n$ 时已走完一整圈。以后到 $K_n$ 为止，至少再走 $\lfloor(K_n-2n)/\ell_O\rfloor$ 整圈。故
$\Delta_{K_n}(x)-\delta_{K_n}(x)\gg1$，常数对 $n,x,O$ 一致。这个源给 $V_s(K_n)-U_s(K_n)$ 的贡献至少为 $c_s x^{-s}$，因为保留一圈的 $\delta_{K_n}(x)\le0.147$。同一个源对任意 $V_s(k)$ 也有这样的下界。

因这些集合互不相交，(1329) 末项涉及的全部源权 $\sum_O\sum_{x\in F_O(n)}x^{-s}$ 由 $C_s(K_n)$ 或 $V_s(k)$ 中任一个的常数倍控制。记所选上界量为 $v$。若末项非空，则每个所用环的最小点 $m$ 也在相应集合中，故 $m\gg_s v^{-1/s}$。另一方面 $\Delta_O\le\ell_O/(3m)$，所以 $\ell_O\gg m^{1/11}\gg_s v^{-1/(11s)}$。代回即证 (1328)。没有需要保留的环时该项直接为零。

## 3　一个只含非负数的单侧目标

对上述任一固定的 $s$，
$$
 \boxed{\displaystyle
 \liminf_n\frac{\mathcal E_n(2^n)}n=0
 \quad\Longleftrightarrow\quad
 \sum_{j\ge0} L_{s,j}\ \ge\ \sum_{x\ge3}x^{-s}
 \quad\Longleftrightarrow\quad V_s(n)\longrightarrow0 .}\tag{1330}
$$
按 (1323)，与待证方向相反的不等号无条件成立。若 $V_s(n)\to0$，在 (1328) 第二行取 $k$ 使 $V_s(k)^{\alpha_s}\le n^{-2}$，首项用算术平均。这给出完整的 $\mathcal E_n=o(n)$。也可由 $C_s$ 递增及 $C_s\le V_s$ 知此时 $C_s$ 恒为零。反向由 [T110](../23-Internal/bridge.md) 和 (1324)。实际上，单看 (1330) 的等价，对每个固定 $s>1$ 都成立，因为零残量与全部到 1 等价。把右端线性代入 (1328) 的入口论证则有幂次范围限制。

目前仍缺 (1330) 的正项下界。即使已经证明每个 $L_{s,j}\ge0$、它们可求和且高目标的总尾很小，仍不能由此断定总和达到右端。
