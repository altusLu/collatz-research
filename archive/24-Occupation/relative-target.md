# XXIV　T231　对首达集合、多个目标和有缺口的反向封闭集合保留相对误差

[总览](README.md) · [相对核](relative-kernel.md) · [落点](relative-descent.md) · [普通密度](relative-density.md)

设 $E$ 满足 $Tx\in E\Rightarrow x\in E$，且
$$
 \partial E=\{x\in E:Tx\notin E\},\qquad s=\#\partial E<\infty.
$$
不变集合取 $s=0$。每个首次到达集合 $B_y$ 都可取 $s\le1$，即使 $y$ 大于源区间。任意有限批目标的前驱集之并也满足条件，$s$ 至多为目标数。写 $q=d(E)$。此密度存在，因一步差只在 $s$ 个点非零，按 [式 (460)](domination.md) 的证明在缓冲段内至多漏 $s2^j$ 个源，对每个固定 $E$ 可先用 (170)–(172)。以下估计的常数不随 $E$ 变化。

## 1　有限区间的上侧计数

对 $X\ge2$ 有
$$
 \boxed{\displaystyle
 \#(E\cap[1,X])\ll q X+s\ln(2X).}\tag{594}
$$
考虑 $E$ 内不超过 $X$ 的奇数 $v$。若 $3\mid v$ 且 $v\notin\partial E$，将 $v$ 换成 $4v+1$。其后继为 $4Tv$，由反向封闭知 $4v+1\in E$。单位奇数不换，像的重数至多 2。对像中所有单位奇数，在门槛 $4X+1$ 用 [式 (203)](../22-Balance/kernel.md) 的首次落点下界。各自不同的首次落点事件不交，且都蕴含源在 $E$，所以原奇数个数 $\ll qX+s$。若 $x\in E$ 但除尽 2 后不在 $E$，途中必有缺口点，故 $x=2^i v$，$v\in\partial E$。这批至多 $O(s\ln(2X))$ 个，余者对奇数按 2 的幂求和，得 (594)。

## 2　先跨过缺口的路径

取 $m,X,b,Y,H,F_m,\eta_m$ 如 [T229](relative-kernel.md)，$I\subset(X,2X]$，$g_6=0.0571$。对任意 $|f|\le1$，一致有
$$
 \boxed{\displaystyle
 \frac1X\left|\sum_{x\in I\cap E}
        d(x) f(A_b(x),T^b x)\right|
 \ll q\eta_m+X^{-g_6}+sX^{-1+o(1)} .}\tag{595}
$$
这里 $X^{o(1)}$ 可取 $C\ln(2X)\,2^{2\sqrt m}$。条件检验读的是已经走完 $b$ 步的状态，可以再作任意确定性前移。

由 (590)，$F_m$ 的贡献至多 $O(X^{-g_6})$。余者首次到 $[1,Y]$ 的时刻 $n$ 满足 $b<n\le H$。将 $1_E(x)$ 换为 $1_E(T^b x)$，至多 $s2^b$ 个候选有误，因每一步最多两个原像。写 $z=T^b x$。若 $z\in E$，则 $y=T^n x$ 或者仍属 $E$，或者从某个缺口点 $v$ 下行到达 $[1,Y]$。后一情形 $v>Y$，而且 $y$ 必是**这一个** $v$ 的首次低落点。故可用的 $S$ 大小至多
$$
 \#(E\cap(Y/2,Y])+s\ll qY+s\ln(2Y).
$$
在 [式 (581)](relative-descent.md) 使用带 $1_E(z)$ 的检验。分母 $Y$ 抵消 $qY$，缺口项按 $Y=X2^{-2b}$ 估计，缓冲段的幂次损失由 $\eta_m$ 吸收，证得 (595)。这一步不要求指定 $y$ 的前驱总数有任何统一收敛率。

## 3　给每个首达权重一个相对精度

对任意 $Z\ge4$ 及上述 $E$，
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{x\le Z\\x\in E}}\kappa(x)
       +\sum_{v\in\partial E}\frac1v-d_0q\right|
 \ll q\,e^{-c\ln^2(2+\ln Z)}+Z^{-g_6}+s Z^{-1+o(1)}.}\tag{596}
$$
由 (595) 取 $f=1$、分部求和及分母修正在高区的总界 $O(1/Z)$，得到各尾段的和。用 (200) 计算自然顺序极限，其中 $V_R(1_E\circ T)-V_R(1_E)$ 的极限为 $-\sum_{\partial E}1/v$。这给出 (596)。

特别对非周期点 $y$，$\partial B_y=\{y\}$，故 (212) 的无限时版本可把绝对误差加强到
$O(m(y)\eta_{\lfloor\log_2 Z\rfloor}+Z^{-0.0571})$。对任意 $3\nmid y$，(460) 还给出 $m(y)\gg1/y$，所以取 $Z=y^{18}$ 就有一致的相对 $o(1)$。各源是否最终经过 $y$ 仍是无限轨道问题，不把这一截断称为可停机的数值算法。
