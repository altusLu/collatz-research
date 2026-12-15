# XXIV　T170–T171　扣除周期二次项以后的极限

[总览](README.md) · [移动截点](moving.md) · [整圈投影](projection.md) · [原系数 (220)](../22-Balance/limits.md)

记 $d_0=\ln2-\ln3/2$。本页给出更强的上侧余项。若 $\mathcal C$ 为非主周期分量的族，$\mathcal X$ 为逃逸分量的族，则
$$
 A=d_0^2\sum_{C\in\mathcal C} q_C^2/\ell_C
 \qquad\Longrightarrow\qquad
 \mathcal E_n\le A n^2+O(n) .
$$
这里 $A$ 可以为正。更精确地，下面直接给出 $(\mathcal E_n-An^2)/n$ 的极限，允许为负无穷。证明没有从一个 $o(n^2)$ 估计中提取线性项。

## T170　已进入一个稀疏不变集合的倒数和

取 [T169](moving.md) 的集合族和记号。令 $H_i(x)$ 为首次进入 $A_i$ 的时间，$x\in C_i$ 时有限。定义
$$
 d_{\infty,i}=\sum_{j\ge0}\langle\zeta_j,F_{j,i}\rangle\in[0,\infty].
$$
则
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}(s_{n,i}-nd_0q_i)=b_i=a_i-d_{\infty,i}
      \ \in[-\infty,\infty),\qquad \sum_i(b_i)_+<\infty .}\tag{449}
$$
这里 $b_i$ 与 (448) 的边界项 $b_{n,i}$ 是两种量。

**证明。** 若 $d_{\infty,i}=\infty$，由 (448) 及 $b_{n,i}\ge0$ 已足够。否则用 [式 (446)](moving.md) 展开
$$
 b_{n,i}=\langle v_4,F_{n,i}\rangle+
  \sum_{j<n}\langle v_{R_j}-v_{R_{j-1}},F_{n,i}\rangle .
$$
首项趋零。每个固定 $j$ 的被加项也趋零，因为 $F_{n,i}\downarrow0$ 且相应权重可和。对 $j<n$ 又有 $F_{n,i}\le F_{j,i}$，故这些项受 $C\langle\zeta_j,F_{j,i}\rangle$ 支配，后者之和有限。从而 $b_{n,i}\to0$，用 (448) 得第一式。正部至多 $K_i$。

### 有限次项与迟到者的等价

对任意固定 $\tau>1/d_0$，有
$$
 \boxed{\displaystyle
 b_i>-\infty
 \quad\Longleftrightarrow\quad
 \sum_{\substack{x\in C_i\\ H_i(x)>\tau\ln x}}\frac1x<\infty .}\tag{450}
$$
这里是**最终会到达**的整数，永久不达者没有计入。对一个 $\tau>1/d_0$ 成立就对每个这样的 $\tau$ 成立。这个等价没有证明两边成立。

**证明。** 可在 (445) 任取 $\rho=\ln r\in(0,d_0)$，因为 (449) 左端不含截点参数。由非负性，
$$
 d_{\infty,i}=\sum_{x\in C_i}\sum_{0\le j<H_i(x)}\zeta_j(x).
$$
对固定 $x$，$R_j<2x$ 时 $\zeta_j\le (R_j/x)^p/x$，$R_j\ge2x$ 时为零。几何求和得 $\sum_j\zeta_j(x)\ll1/x$。反向取 $j=\lfloor\ln(x/4)/\rho\rfloor$，充分大 $x$ 有 $R_{j-1}\le x<r R_{j-1}$，由 (445) 知 $\zeta_j(x)\gg1/x$。

若 $b_i$ 有限，选 $1/\tau<\rho<d_0$。对充分大的迟到者，上面所选的 $j$ 必小于 $H_i(x)$，故由 $d_{\infty,i}<\infty$ 得右侧有限。反过来，若右侧有限，选 $0<\rho<1/\tau$。迟到者用 $O(1/x)$ 的总界。其余者 $H_i(x)\le\tau\ln x$，几何求和给
$$
 \sum_{j<H_i(x)}\zeta_j(x)\ll x^{-1-p(1-\rho\tau)}.
$$
所有正整数上可和，所以此时的 $d_{\infty,i}<\infty$，由 (449) 得结论。

## T171　原平方和的直接上界及次项

在 (449) 取 $A_i=O_C$ 是各个非主周期分量的环，$s_{n,C}=\sum_{y\in O_C}P_n(y)$，令对应的 $b_i=b_C$。本页的 $b_C$ 为实数或负无穷，区别于 [T110](../23-Internal/bridge.md) 记的分量最小元。则
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}\left(\frac{\mathcal E_n}{n}-n A\right)
   =d_0^2\sum_{C\in\mathcal X} q_C^2+
       2d_0\sum_{C\in\mathcal C}\frac{q_C}{\ell_C}\,b_C
   <+\infty .}\tag{451}
$$
后一和的正部绝对可和，负部允许发散。若存在非主周期分量，则每个这样的 $q_C>0$，见 [T110](../23-Internal/bridge.md)。空和为零。对 $\mathcal E_n(2^n)$ 同式，由 [T111](interval.md)。

**第一步，整圈均值可包含所有周期。** 由 (448)，$s_{n,C}\le nd_0q_C+K_C$ 且 $\sum_C K_C<\infty$。所以
$$
 0\le\frac1n\sum_{\ell_C\ge n}s_{n,C}^2/\ell_C
 \le 2d_0^2\sum_{\ell_C\ge n}q_C^2
       +\frac2{n^2}\sum_C K_C^2\longrightarrow0 .
$$
在 (439)–(440) 加上这些整圈均值只改变一个 $o(1)$。故
$$
 \frac{\mathcal E_n}{n}-nA
   =d_0^2\sum_{C\in\mathcal X}q_C^2+o(1)
   +\sum_{C\in\mathcal C}
      \frac{(s_{n,C}-nd_0q_C)(s_{n,C}/n+d_0q_C)}{\ell_C}.
 \tag{452}
$$
特别由 $s_{n,C}-nd_0q_C\le K_C$，最后一和的正部有可和的统一上界 $\sum K_C(2d_0q_C+K_C)/\ell_C$，已经得到 $\mathcal E_n\le An^2+O(n)$。

**第二步，负部不能直接作有界收敛。** 每个固定 $C$ 的被加项由 (448)–(449) 趋于 $2d_0 q_C b_C/\ell_C$。若其负部之和无穷，对任意有限批取极限，用前述可和正部控制余下部分，可得上极限为 $-\infty$。

若极限负部可和，则每个 $b_C$ 有限，且 $\sum q_C d_{\infty,C}/\ell_C<\infty$，因 $b_C=a_C-d_{\infty,C}$、$\sum |a_C|<\infty$。由 (446)，
$$
 0\le b_{n,C}\le b_{0,C}+C_0 d_{\infty,C}.
$$
当 $s_{n,C}-nd_0q_C<0$ 时，另一因子 $s_{n,C}/n+d_0q_C\le2d_0q_C$。因此 (448) 给最后一和负部的可和支配
$$
 \frac{2d_0q_C}{\ell_C}
       \big(K_C+b_{0,C}+(1+C_0)d_{\infty,C}\big).
$$
这才可交换极限与求和，得到 (451)。

**和原缺口的关系。** 若 $A>0$，式 (221) 仍不成立，(451) 只限制正向次项。若 $A=0$，由分量下界排除所有额外周期，(451) 只剩逃逸分量的密度平方和。尚未证明 $A=0$ 或这个平方和为零。迟到者倒数和有限即使成立，也只控制已经知道会进入的那部分。
