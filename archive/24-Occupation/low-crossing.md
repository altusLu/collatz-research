# XXIV　T409　从每条入口轨道的第一次回低区切开，保留所有末点

[总览](README.md) · [旧的外部估计](descent.md) · [速率入口](rate-gate.md) · [低区接续](low-repeat.md)

目标仍为 $\mathcal E_n=\sum_{y\ge3}P_n(y)^2$。取 [式 (663)](rate-gate.md) 的任一组 $(\mu,g)=(1/128,0.046)$ 或 $(1/65536,0.0571)$。记 $B=B_\mu,\ \nu=w_\mu$。由 (664)–(665)，
$$
 \left\| P_n-\sum_{j=1}^n U^j\nu\right\|_2\le C,\qquad
 \nu(b)\le C\,1_B(b)/b,\qquad \sum_{b>R}\nu(b)\le C R^{-g}.
$$
$U$ 为沿 $T$ 前推，$\nu$ 是固定正权。取整数 $R\ge n,\ R\ge3$。对 $b>R$ 令
$\sigma_R(b)=\inf\{i\ge0:T^i b\le R\}$，可能为无穷。先记
$$
 \boxed{\begin{aligned}
 A(y)&=\sum_{b>R}\nu(b)\sum_{1\le j\le n,\ j<\sigma_R(b)}
                                  1_{\{T^j b=y\}},\\
 \|A\|_1&\ll n R^{-g},\qquad
 \|A\|_\infty\ll n^{2-g}/R,\qquad
 \frac{\|A\|_2^2}n\ll \frac{n^{2-g}}{R^{1+g}} .
 \end{aligned}}\tag{1073}
$$
这次没有把任何一批末点从表中剔除。尤其同一末点还可能收到已经到过低区的路径，后面另作向量相加。

## 1　一个时间、一个高度档的真实原像

固定 $j,y$，取 $X=2^k R,\ X<b\le2X$。如果此项参与，则所有输入和末点都大于 $R$。令 $a=A_j(b)$，$v_a=2^j y/3^a$，实际乘积式给
$$
 \boxed{\displaystyle
 v_a e^{-j/(3R)}\le b\le v_a,\qquad
 X<v_a\le 2X e^{1/3}.}\tag{1074}
$$
因为 $j\le n\le R$，相邻的 $v_a$ 相差三倍，故档内只需常数个 $a$。给定 $a$，可用整数都在长 $\ll Xj/R$ 的单个实区间。由 (663)，不论该区间端点怎样依赖 $a,y$，其中的入口点数至多 $C(Xj/R)^{1-g}$，已用 $Xj/R\ge1$。因此
$$
 \boxed{\displaystyle
 \sum_{\substack{b>R,\ j<\sigma_R(b)\\T^j b=y}}\nu(b)
  \ll\sum_{k\ge0}(2^kR)^{-g}(j/R)^{1-g}
  \ll j^{1-g}/R .}\tag{1075}
$$
按 $j$ 相加得最大值界。每个源最多付 $n$ 次，得一次和界。平方和用二者相乘。整个过程允许在高处重复，既不截断总奇步数，也不要求每个 $y$ 只有首次到达。

## 2　切点与参数

与 (285) 比，(1073) 从固定速率权出发，免去换入点的次幂损失。更重要的是把条件加在到达末点的这条路径上。能由小起点到达的 $y$ 仍然可能有很多从未过低区的高路径，它们已包含在 (1073)。恰在首次落到低区的时间 $j=\sigma_R$ 留给 [下一页](low-repeat.md)。

$g=0.046$ 只用 (663) 的初等完整字估计，$0.0571$ 需要 [六块计数](six-blocks.md) 以及库内双素数间距。前者取 $R=\lceil n^{1.87}\rceil$ 给 $O(n^{-0.00202})$，后者取 $\lceil n^{1.84}\rceil$ 给 $O(n^{-0.002164})$。两组都可取 $R=n^2$，对应项是 $O(n^{-3g})$。这是实际的高处路径平方项，低处接续及交叉项须合并后再读总量。
