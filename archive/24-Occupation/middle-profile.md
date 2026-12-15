# XXIV　T523　固定奇步数的整张表按实际奇偶差作高斯加权

[总览](README.md) · [普通区间](shell-profile.md) · [单格上界](middle-column.md) · [峰值](middle-strip.md) · [精确系数](middle-limits.md)

取 $K_n$ 如 (1394)，$N=2n^2,\ y\ge3$，记 $s_j(b)=2a_j(b)-j$。定义
$$
 \boxed{\begin{aligned}
 g(u)&=\pi^{-1/2}e^{-u^2/4},\\
 Z_n(y)&=\sum_{b\in B'}\nu'(b)
           \sum_{j\ge1:\ T^j b=y} g\big(s_j(b)/n\big),\\
 |K_n(y)-Z_n(y)|&\le M_0(y)+E_n(y),\qquad
   M_0\in\ell^2,\quad E_n\ge0,\quad \|E_n\|_1\ll1 .
 \end{aligned}}\tag{1403}
$$
这里 $M_0$ 与 $n$ 无关。$E_n$ 只是本页的误差向量，与原平方和 $\mathcal E_n$ 区别。若 $\mathcal N$ 为非周期点集，还有
$$
 \boxed{\displaystyle
 \lim_{Y\to\infty}\limsup_n
 \sup_{\substack{y>Y\\ y\in\mathcal N}}
       |K_n(y)-Z_n(y)|=0 .}\tag{1404}
$$
$g$ 的自变量用真实的 $s_j$。把它一律换成仅由 $j$ 决定的函数，在反复绕圈的分量上会改变常数。

## 1　按首次入口拆开

对 $t=N-j$，末点为 $y$ 的贡献在入口以前必须恰好取到 $-s_j(b)$。因此 $K_n$ 等于 $nQ'_N(y,0)$ 加上
$\sum_{b\in B'}\sum_{1\le j\le N:\ T^j b=y} n h'_{t,b}(-s_j(b))$。
首项由 (922) 的 $B'$ 版本给出 $M_0$。沿用 (1397) 的
$$
 s_j(b)\ge c_1 j-c_2\ln(2b)\qquad(T^j b\ge3)
$$
其中 $c_1=(d_0-\ln(10/9))/a>0,\ c_2=1/a$，$a=(\ln3)/2$。这一步只用主环外逐步修正的粗界。

先取 $b\le e^n$。充分大时 $t<N/100$ 不可能满足 $|s_j(b)|\le t$，此时真实贡献为零。$j>99N/100$ 的全部高斯项按 $j$ 求和为 $O(e^{-c n^2}/b)$，包括 $j>N$。对 $t\ge N/100$，(929) 取 $k=0$，与 (1395) 相同地换成 $B'$。其带高斯因子的证明只是在 (899) 的双格差中对大位移保留二项尾，因而这个替换不改变倍数的一致性。合并 (901) 得
$$
 \boxed{\displaystyle
 \left|n h'_{N-j,b}(-s_j(b))-\nu'(b)g(s_j(b)/n)\right|
 \ll\frac1b\left(\frac{(1+(j/n)^3)e^{-c(j/n)^2}}{n}
                   +\frac1{n^2}\right).}\tag{1405}
$$
确实第一项中的 $e^{-cs_j^2/t}$ 可用 $O(e^{-c'(j/n)^2})$ 代替，因为 $\ln(2b)\le n+\ln2$。在高斯式中把 $t$ 换为 $2n^2$，用 $|s_j|\le j$，时间导数的损失至多 $C(j/n^2)(1+(j/n)^2)e^{-c'(j/n)^2}$。(901) 的绝对误差乘 $n$ 后至多 $C/n^2$，包括超出二项支撑的合法奇偶格。

## 2　一次误差只在重复时才需累加

对 $b\le e^n$，(1405) 按 $j\le N$ 加总为 $O(1/b)$。若仅看同一个非周期末点，每个 $b$ 至多用一次该式，为 $O(1/(nb))$。对 $b>e^n$，真实质量按 $j$ 至多 $O(nN/b)$，高斯行按 $j$ 至多 $O((n+\ln(2b))/b)$，用的是线性下界。由 (1355) 这部分对 $b$ 求和指数小。将误差的绝对值按末点放入 $E_n$ 即得 (1403)。因为 $M_0$ 在高处一致趋零，(1404) 随之成立。整个论证只用入口以前的带计数原像估计，末段每个 $b$ 的访问次序不变。
