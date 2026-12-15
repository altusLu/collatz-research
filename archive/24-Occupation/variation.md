# XXIV　T181　对所有首次到达层同时求总变差

[本轮总览](README.md) · [向量尾界](vector.md) · [整批周期](budget.md) · [首次到达](domination.md) · [两支应用](differences.md)

每条正向轨道从 $x$ 出发，令 $\mathcal R(x)=\{T^j x:j\ge0\}$，同一点只列一次。记 $f_n(y)=\sum_{H_y(x)=n}1/x$，$\nabla f_n=f_{n+1}-f_n$。下面要对时间、末点两重取绝对值，仍保留同一源区间输送到同一首达层同一末点的抵消。

## 1　允许的权重

令 $\gamma=1-g$，$g$ 取自 [T156](cutoff.md)。若 $w\ge0$ 满足对一切 $x,Y\ge1$
$$
 \boxed{\displaystyle
 \sum_{y\in\mathcal R(x)}w(y)\le D,\qquad
 \sum_{y\le Y}w(y)\le D Y^\gamma ,}\tag{475}
$$
则
$$
 \boxed{\begin{aligned}
 \sum_{n\ge0}\sum_y w(y)|\nabla f_n(y)|&\ll D,\\
 \sum_{n\ge0}\sum_y w(y)
  \left|\sum_{\substack{x>R\\H_y(x)=n}}\kappa(x)\right|
   &\ll D\eta(R) \qquad(R\ge3).
 \end{aligned}}\tag{476}
$$
$\eta(R)=\exp[-c\ln^2(2+\ln R)]$，$c>0$ 为绝对常数。可以对 $x>R$ 的任意一个区间使用第二式。尤其可取任一点的指标，得到对 $y$ 一致的总变差界。**这里按源值截断，未得到按时刻 $n$ 截断的同一速率。**

## 2　短时间先计数，长时间再移交

对固定 $n,y$ 有精确换元
$$
 \boxed{\displaystyle
 \nabla f_n(y)=\sum_{H_y(x)=n}\kappa(x)
                  -\frac{1_{\{\ell_y=n+1\}}}{y} .}\tag{477}
$$
$\ell_y$ 为最小正回返时间，不回返时为无穷。因为 $\kappa=Uv-v$，$v(x)=1/x$，第一项中由 $Uv$ 来的量计数 $H_y(Tx)=n$。若 $x\ne y$，这等价于 $H_y(x)=n+1$。若 $x=y$，恰需扣去式中的一次回返。由 [式 (432)](budget.md) 及 $w(y)\le D$，修正项按 $n,y$ 的绝对总量为 $O(D)$。

设 $a$ 为 $\kappa$ 在 $(X,2X]$ 的任意子区间的限制，$X\ge2$。取 $l=\lceil(\log_2(2X))/100\rceil+1$。依 [T112 式 (277) 的分段证明](vector.md)，
$$
 \|U^l a\|_1\ll\eta(X).
$$
这里要将缓冲比例 $1/4$ 改为 $1/100$。依 [式 (211) 的证明](../22-Balance/transport.md)，在 (167) 中用更短的固定正比例，保留位数仍为 $\asymp\ln X$，故 (241) 的速率只须减小 $c$。对子区间两端分别分部求和，再按末点选符号，给出上式。

对 $0\le n<l$，目标 $y$ 最多有 $2^n$ 个原像，且 $y\le(3/2)^n(2X+1)$。由 $|a(x)|\ll X^{-1}$ 和 (475) 第二式，
$$
 \sum_{n<l}\sum_y w(y)
    \left|\sum_{H_y(x)=n} a(x)\right|
     \ll D X^{-g}3^l\ll D X^{-0.03}.
$$
最后一步用 $g>0.052$，$\log_2(3)/100<0.016$。初始小 $X$ 并入常数。

对 $n\ge l$，暂时以 $H_y(T^l x)=n-l$ 代替 $H_y(x)=n$。先按 $T^l x$ 合并源，之后同一末点只计首次到达。取绝对值并对所有 $n\ge l,y$ 求和，上界为
$$
 \sum_u |(U^l a)(u)|\sum_{y\in\mathcal R(u)}w(y)\ll D\eta(X).
$$
若替换导致多算，必有 $y$ 在 $l$ 步前和从 $l$ 步起各出现过，故 $y$ 是周期点。这样的 $x$ 在前 $l$ 个时刻必到达某个周期点，由 (432) 它们不超过
$$
 \sum_{j<l}2^j\#\{y\in\mathcal P:y\le(3/2)^j(2X+1)\}
    \ll X^\gamma 3^l .
$$
对每个这样的源，所多计各点的总权重仍至多 $D$，因为重启后每个点也只计一次。因此损失仍为 $O(D X^{-0.03})$。从原轨道首次在 $n\ge l$ 到达者一定也被重启后的首次到达计数，不会漏算。

按倍增段相加，用 [T112](vector.md) 的 $\eta$ 求和法，得到 (476) 第二行。补回有界小源，每个小源可按 (475) 第一式计费，再用 (477) 得第一行。这里无须知道哪些无穷轨道逃逸。若换用 [T114](descent.md) 的初等计数，将 $g$ 换成 $0.049<g_0$，用同一初等计数重做 (432) 时有指数余量吸收多项式损失，亦有 $0.049-\log_2(3)/100>0.03$。所以不要求额外的指数改进。
