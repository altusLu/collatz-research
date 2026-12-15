# XXIV　T513　高处的首访列最大值可以一次幂进入原上界

[总览](README.md) · [双侧界](ring-column.md) · [所有互异段](all-paths.md) · [入口权](four-gate.md) · [窄区间](column-strip.md) · [未扣回返的极限](peak-tail.md)

仍取 $g=0.066,\ \sigma=1-0.06603$。

## 1　下一次入口的前驱总权

对 $x\in B'$，令 $p(x)=\psi'(Tx)$。若 $x$ 为奇数，$Tx\equiv2\bmod 3$，再往前始终为单位。因 $B'$ 除了奇数没有其他点，故 $p(x)$ 一定为单位。对 $u\in B'$ 有
$$
 \boxed{\begin{aligned}
 \sum_{x\in B':\,p(x)=u}1/x&\ll1/u,\\
 D_n(y)&\asymp S_n(y)\qquad(y\in B',\ y\ge3,\ 3\nmid y),\\
 C_n&\ll\mathcal C_n .
 \end{aligned}}\tag{1373}
$$
证明第一行。按 $i=\tau'(Tx)$ 及这 $i$ 步的奇输入数 $a$ 分组，$A=3^a2^{-i}$。由 (667) 的证明，
$A\le2^{-\mu i},\ Tx\in[(u-C_\mu)/A,u/A],\ 1/x\ll_\mu A/u$。因 $x$ 奇，$x$ 落在一个长 $O_\mu(1/A)$ 的区间内。(1355) 限制个数为 $O_\mu(A^{-\sigma})$。按 $a,i$ 相加只付 $\sum_{i\ge0}(i+1)2^{-\mu(1-\sigma)i}<\infty$。

对第二行，(1365) 的非单位 $x$ 不等于目标 $y$，到 $y$ 的路必经过下一次入口 $u=p(x)$，且 $\sigma_y(u)\le n$。丢掉几何衰减，由第一行把全部这些 $x$ 转给单位 $u$，再用 (1109) 得上界。下界用 (1369)。这说明在这些目标上 $D_k(y)\ll D_n(y)$ 对 $0\le k\le n$ 一致成立。代入 (1370)，第三行成立。这里没有声称每个相邻层都不减。

## 2　高处上界

对 $2\le Y\le2^n$，定义
$$
 M_n(Y)=\max_{Y<y\le2^n}D_n(y)
$$
空最大值作零。有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
       \ll \frac{Y^\sigma}{n}+M_n(Y)+C_n .}\tag{1374}
$$
低处用 $\sum_{3\le y\le Y} S_n(y)\ll Y^\sigma$，因为每个入口 $x$ 的互异访问段只在这些整数上贡献 $O(Y^\sigma)$ 个点，见 (1283)、(1355)。又 $S_n\le d_0$，用 (1369) 得低处 $D_n$ 的平方和 $\ll 1+Y^\sigma$。高处只需一次和 $\sum_{3\le y\le2^n} D_n(y)\le\sum_{z\le 4^n}1/z\ll n$，因为 $T^nz\ge z/2^n$。用 (1371) 即可。这里最大值只乘一次，既不取平方根，也不按端点个数乘 $2^n$。

## 3　不预筛未来，且不预设环总数

有
$$
 \boxed{\begin{aligned}
 \lim_{Y\to\infty}\sup_{\substack{n\ge0\\y>Y}}D_n(y)=0
 &\quad\Longleftrightarrow\quad \liminf_{n\to\infty} M_n(n)=0\\
 &\quad\Longleftrightarrow\quad \text{没有逃逸轨道}.
 \end{aligned}}\tag{1375}
$$
若无逃逸，每个固定 $x$ 的正向点集有限。(1368) 及 $h'_i(x)\ll1_{B'}(x)/x$ 给
$D_n(y)\ll Q^*(y)+\sum_{x\in B',\ \sigma_y(x)<\infty}1/x$。右侧趋零，因 $Q^*\in\ell^2$ 且 $\sum_{B'}1/x<\infty$。这包括允许有无穷多个有限环的情形。

若有逃逸，沿它选一个固定的单位入口 $x$，从任一入口再走到下一入口即可。由 (1283)，对充分大的 $n$，首次越过 $n$ 至多用 $O(n^\sigma)<n$ 步。落点 $y\le(3n+1)/2\le 2^n$ 非周期，(1369) 给 $D_n(y)\gg S_n(y)\ge\nu'(x)>0$。这证明反向。与 (577) 的不扣回返情形相比，(1375) 只检测逃逸。要推出 (221) 仍须处理 $C_n$，任一非主环都会让它至少线性增长。
