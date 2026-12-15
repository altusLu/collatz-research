# XXIV　T544　直接用一段起点中奇步恰占一半的比例上界式 (221)

[总览](README.md) · [移动区间](terminal-strip.md) · [去均值](deficit-square.md) · [尾平方和](center-energy.md) · [分开读环](middle-bound.md) · [原式](../22-Balance/limits.md)

仍取 $k\ge4,\ 1\le\theta\le4/3,\ I=I_{k,\theta}$。记
$$
 \boxed{\begin{aligned}
 \mathfrak P_k(\theta)
   &=\frac{\sum_{x\in I}1_{\{a_{4k}(x)=2k\}}/x}
                 {p_{2k}(0)\sum_{x\in I}1/x},\qquad
 D_k=d_0(1-\mathfrak P_k(\theta))_+,\\
 z+\tfrac12(F_k^*-z)&\le d_0(1-\mathfrak P_k(\theta))+C/k,\\
 F_k^*&\le D_k+C\big(k^{-1}+\sqrt{D_k/k}\big),
 \qquad z\le D_k+C/k .
 \end{aligned}}\tag{1466}
$$
为避免短区间为空，比例限于 $I$ 含正整数时，特别 $k\ge4$ 时恒可用。比例是有理数。由 $\sum_I 1/x=2d_0+O((3/4)^k)$ 及 (1463) 的一致有界性，$d_0\mathfrak P_k=Z_k+O((3/4)^k)$。将 $C\sqrt{(F_k^*-z)/k}$ 先吸收一半再回代便得。

## 1　只查一层

对任意 $n\ge4$，取 $k=n$。有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
 &\le\frac{\mathcal E_n}n
 \le D_n^2+C\left(\frac1n+\sqrt{\frac{D_n}{n}}\right)\\
 &\quad+\min\left\{\frac{(nD_n+C)^2}{n\ell_*},
                 C n D_n^{21/10}+C/n\right\}.
 \end{aligned}}\tag{1467}
$$
$\ell_*$ 是任何已证的非主环长度下界，可以只取 1。第一行中的 $D_n^2$ 系数为 1。第二行不能一律去掉。若只用初等入口估计，保留第一种环界即可。

确实，(681) 及 (682) 的逐对计数给去环均值部分至多 $C+\sum_{j\le n}s_j^2$，$s_j=\nu\{H>j+1\}$。这里恰用 (903) 的同一入口，故 (908) 的右侧为 $n(F_k^*)^2+C\sqrt{k(F_k^*-z)}$。除以 $n$ 后由 (1466) 得第一行，环上总量另用 $nz+O(1)$ 或 (683)。这个论证在暂态中保留了已经绕过整圈以后的余段。若要减少检查步数，可取 $k=\lfloor n/4\rfloor\ge4$，(1467) 中的 $D_n$ 全部改为 $D_k$，只改变绝对常数。

## 2　可任取移动区间，检验方向为下界

$$
 \boxed{\begin{aligned}
 \sup_{1\le\theta\le4/3}|\mathfrak P_k(\theta)-p|&\longrightarrow0,\\
 \liminf_n\mathcal E_n(2^n)/n=0
 &\quad\Longleftrightarrow\quad
 \limsup_{k\to\infty}\mathfrak P_k(\theta_k)\ge1 .
 \end{aligned}}\tag{1468}
$$
第二行对任意指定的 $\theta_k$ 都成立。若存在一条子列达到 1，第一行和 $z=d_0(1-p)$ 给 $z=0$。各额外环分量均有严格正权，所以可以在 (1467) 的证明中先去掉整个环均值项，再令 $n$ 趋于无穷。反向用 T110。$\theta_k$ 是否按样本最大化不影响这个等价。

完整二进制周期中等权的基准是 $p_{4k}(0)$，而 $p_{4k}(0)/p_{2k}(0)\to1/\sqrt2$。在这个远短于一周期的区间盲目套用完整周期比例，甚至不会得到所需常数。尚未证明 (1468) 的下界，也未把一次有限超标解释为消失。
