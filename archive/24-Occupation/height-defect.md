# XXIV　T474　扣掉短路常数，剩下的极限精确数出全部真实分量

[总览](README.md) · [高度图](height-minima.md) · [短路极限](height-large.md) · [原平方和](height-energy.md) · [前缀计数](ballot-profile.md)

以 $\mathcal M_b(\infty)$ 记不设高度截断的单位图中所有分量的最小元，允许逃逸分量。在偏移 5 或 7237 下，最小元可能比本分量中环的最小元小得多。令 $f(X)=X^{-g_0}(1+\ln X)^{-3/2}$，$R(B)=B^{-g_0}\exp[-c(\ln B)^{1/3}]$，$c>0$ 取得足够小。则
$$
 \boxed{\begin{aligned}
 \Omega_b(B)-\kappa_b\mathscr C
 &=\sum_{\substack{m\in\mathcal M_b(B)\\m\le X}}\frac1m
       +O_b\big(f(X)+X/B\big) &&(1\le X\le B),\\
 \lim_{B\to\infty}\big(\Omega_b(B)-\kappa_b\mathscr C\big)
 &=\sum_{m\in\mathcal M_b(\infty)}1/m,\qquad
 \sum_{\substack{m\in\mathcal M_b(\infty)\\m>X}}1/m\ll_b f(X).
 \end{aligned}}\tag{1256}
$$
第一行使用的是在高度 $B$ 内已经连接起来的分量。因此这不是向第二行极限收敛的无条件速率。

## 1　经过整档位数仍留在图内的最小元

设 $m\in\mathcal M_b(B)$，$\ell=\lfloor\log_2 m\rfloor$。若前 $\ell$ 步都留在图内，则全程不低于 $m$。按 (1254) 以前的乘积论证，$S_i\ge-C_b$ 对 $0\le i\le\ell$ 成立，小 $m$ 单列。在该字前面补固定数目的奇位，使扩展字的非空前缀斜率都严格大于 1。这是单射。由 (743) 取 $\rho=\ln2/\ln3$，在本档内这样的 $m$ 至多 $O_b(2^\ell f(2^\ell))$ 个。相应地
$$
 \boxed{\begin{aligned}
 \#\{m\le X:\ m\text{ 符合上述条件}\}&\ll_b X f(X),\\
 \sum_{m>X,\ m\text{ 符合上述条件}}1/m&\ll_b f(X).
 \end{aligned}}\tag{1257}
$$
两行均限于图内最小元。对无穷图的最小元也可直接使用同样的整档计数。由 (1242)，若出口在 $\ell$ 步内到达，则分量扣完后为零，因为 $k\ge\ell$。所以大于 $X$ 的全部剩余项有第二行的上界。

## 2　小最小元被扣掉了多少

将 (1242) 中每笔 $1/m_k(y)$ 记在其分量最小元 $m$ 上。任给 $1\le Y\le B$，有
$$
 \boxed{\displaystyle
 \sum_{y:\ m_k(y)\le Y}1/m_k(y)
       \ll_b R(B)+Y/B .}\tag{1258}
$$
写 $x=m_k(y)$，若 $j>\lfloor\log_2 x\rfloor$ 直接用 (1253)。对 $2^\ell\le x<2^{\ell+1},\ j\le\ell$，由出口高度及 (1243) 以前的估计，必有 $\max_{0\le i\le\ell} A_i\ge B/2^{\ell+2}$。完整 $\ell$ 位表上，$A_i$ 的每对延长值的平均恰为自身，$A_0=1$。在首次过线前缀上停下，对余位求和，故过线比例至多 $2^{\ell+2}/B$。不同出口有不同的 $x$，乘 $1/x\le2^{-\ell}$ 后逐档加到 $Y$ 即得。

若 $m\le X$ 在整档步数以前已到出口，则 $m=m_k(y)$，用 (1258) 的 $Y=X$。其余 $m\le X$ 由 (1257) 第一行计数。对这些分量按 $m_k(y)\le Y$ 与否分开，所扣总和至多
$$
 O_b\big(R(B)+X/B+Y/B+Xf(X)/Y\big).
$$
取 $Y=\max(1,\sqrt{BXf(X)})$，以 $2\sqrt{(X/B)f(X)}\le X/B+f(X)$ 合并。由 $R(B)\ll f(B)\le f(X)$ 及 (1253) 即得 (1256) 第一行。

## 3　取极限，保留每个固定整数

对固定 $m$，一旦与更小顶点在某张图内相连，增大 $B$ 后再也不会成为最小元。反过来，无限图内的任何连接都有一条有限见证路。故固定 $X$ 后，第一行的有限和最终完全稳定。先令 $B$ 趋于无穷，再令 $X$ 趋于无穷，用第二个尾界即得极限。既没有要求每条路径最终入环，也没有为任何一个长寿小分量预设并入 1 的时刻。
