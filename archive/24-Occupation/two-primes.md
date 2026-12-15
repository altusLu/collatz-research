# XXIV　T155　从有理点指数引理直接推出原输入 X

[总览](README.md) · [有理点指数引理](index-lemma.md) · [原式 (263)–(270)](../23-Internal/separation.md) · [返回式 (221)](cutoff.md)

[上一轮的 X](../23-Internal/separation.md) 来自 [Evertse 讲义定理 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1) 的二维特例。本页只证本项目用到的形式。各处要逼近的方向都在有理数域，使用经典 Roth 辅助多项式方法，所需的指数引理见 [T154](index-lemma.md)。不调用一般子空间定理、外部的逼近定理或有效常数。

## 1　把三个位置都写成一个小线性型

对素数 $p$ 记 $|a|_p=p^{-v_p(a)}$，$|0|_p=0$。令 $H=\max(|x|,|y|)$。我们证明，对任意 $\epsilon>0$，满足
$$
 \boxed{\displaystyle |x|\,|x-y|\ |xy|_2 |xy|_3\le H^{-\epsilon}}\tag{409}
$$
的非零整数对只在有限多个有理方向上。可设 $0<\epsilon\le1/2$。设 $c=\gcd(x,y)>0$，约分后左边除以 $(c|c|_2|c|_3)^2\ge1$，右边只会增大。故只须对互素对证明，先去掉 $xy(x-y)=0$ 的有限方向。

假设有无穷多个方向。取高度趋于无穷的互素对。实处从 $X,X-Y$ 中选取在这个点上绝对值较小的 $L_\infty$，另一项至少为 $H/2$。在 $p=2,3$ 处从 $X,Y$ 选 $p$ 进绝对值较小的 $L_p$，另一项为单位。将这三项分别记为
$$
 \frac{|L_\infty(x,y)|}{H}=H^{-b_\infty},
 \qquad |L_p(x,y)|_p=H^{-b_p}.
$$
各 $b_v$ 在 $[0,1]$，由 (409) 有
$\sum_v b_v\ge2+\epsilon-(\ln2)/\ln H$。在有限种线性型中固定一种组合，再按小于 $\epsilon/12$ 的网格把各 $b_v$ 向下取整。可得一个无穷子集和三个固定下界
$$
 b_v\ge a_v\ge0,\qquad \sum_v a_v\ge2+\epsilon/2 .
 \tag{410}
$$
这一步允许实处较小者是 $X$。不要求两整数的符号相同。

## 2　同时对准三个有理方向

令 $\eta=\epsilon/100$，固定整数 $m>3/(2\eta^2)$。从上述子集取一列 $m$ 元组，使 $h_i=\ln H_i$ 满足 $h_1\to\infty$ 和 $h_{i+1}/h_i\to\infty$。例如序号为 $s$ 时依次要求 $h_1>s,\ h_{i+1}>s h_i$。置 $T=s h_m$、$d_i=\lfloor T/h_i\rfloor$，满足 [式 (406)](index-lemma.md)。下文 $D=\sum d_i=o(T)$。

考虑对每对 $(X_i,Y_i)$ 齐次次数分别为 $d_i$ 的整系数多项式 $P$，未知系数个数 $N=\prod_i(d_i+1)$。对每个位置 $v$，用坐标 $(L_v,M_v)$，其中 $L_v=Y$ 时 $M_v=X$，否则 $M_v=Y$。均是整数可逆替换。令
$$
 P=\sum_j c_{v,j}\prod_i L_v(X_i,Y_i)^{j_i}
                           M_v(X_i,Y_i)^{d_i-j_i}.
$$
在三处同时施加以下线性方程
$$
 c_{v,j}=0\qquad
 \text{当 }\sum_i j_i/d_i<(1/2-\eta)m .\tag{411}
$$
把 $0\le j_i\le d_i$ 独立均匀计数，每项 $j_i/d_i$ 均值 $1/2$、方差至多 $1/4$。由平方偏差求和，每处方程数至多 $N/(4\eta^2 m)$，三处合计少于 $N/2$。

每个方程的整数系数绝对值至多 $2^D$，因非置换的换元只需展开 $X=(X-Y)+Y$。令 $B=2^{4D+4}$。让 $N$ 个未知数独立取 $0,\ldots,B$，每个方程左端可能取值不超过 $2N2^D B+1<B^2$，这里 $N\le2^D$。像的总数小于 $B^N$，取两个相同像的差，得到非零 $P$，满足 (411)，且
$$
 \ln\|P\|\le\ln(NB)=O(D+1)=o(T).
$$
只用整数计数构造多项式。$m$ 虽大，却在 $s\to\infty$ 前已经固定。

## 3　取一个低阶非零值

对 $P(Z_1,1,\ldots,Z_m,1)$ 在 $z_i=x_i/y_i$ 应用 (407)。去齐次化不合并不同的单项式。因此充分大的 $s$ 时，存在 $j'$，$\sum_i j'_i/d_i\le\eta m$，使
$$
 Q=\left(\prod_i\partial_{X_i}^{[j'_i]}\right)P,\qquad
 N_*:=Q(x_1,y_1,\ldots,x_m,y_m)\in\mathbb Z\setminus\{0\}.
$$
每处用相应的 $(L_v,M_v)$ 重新表达 $Q$。对原展开作导数，每个 $X_i$ 导数至多降低 $L_v$ 指数一次，故剩余单项式的 $L_v$ 幂次 $b_i'$ 均满足
$$
 \sum_i b_i'/d_i\ge(1/2-2\eta)m,\qquad
 \sum_i b_i' h_i\ge (1-o(1))(1/2-2\eta)m T .
$$
第二式由所有 $d_i h_i/T\to1$，对剩余项一致。换元后的系数仍为整数，实处系数范数至多 $2^{2D}\|P\|$，一因子用于导数，一因子用于换元。实处 $|M_\infty(x_i,y_i)|\le H_i$，有限处均至多为 1。因此
$$
 \begin{aligned}
 \ln |N_*| &\le mT+o(T)-a_\infty(1-o(1))(1/2-2\eta)m T,\\
 \ln |N_*|_p &\le -a_p(1-o(1))(1/2-2\eta)m T\quad(p=2,3).
 \end{aligned}
$$
有限处只要知道若每一项都被同一个素数幂整除，和也被整除。三式相加，由 (410) 及
$(1/2-2\eta)(2+\epsilon/2)>1$，充分晚时得到
$$
 |N_*|\,|N_*|_2\,|N_*|_3<1 .
$$
但从非零整数中约去 2、3 的全部因子后，绝对值仍至少为 1。矛盾，故 (409) 只给出有限多个方向。

## 4　回接原间距

在 [式 (263)](../23-Internal/separation.md) 取 $x=2^M a,y=3^n b$，假设 $0<|x-y|<2^{(1-\delta)k}$，这里 $\delta=1/2000$。两者均非零，否则由两幂下界立得矛盾。由 $|b|\le24\cdot2^{M-k}$，有 $H\le25\cdot2^{M-k}3^n\le2^{61k}$（充分大 $k$）。且
$$
 |x|\,|x-y|\,|xy|_2|xy|_3\le25\cdot2^{-\delta k}
 \le H^{-\delta/122}
$$
对充分大 $k$ 成立。所以 (409) 把这批点限制在有限多个方向。每个非对角方向的 $|1-y/x|$ 是固定的正数，而此处由 $|x|\ge 2^k$ 它小于 $2^{-\delta k}$。这就得到所需的 (263)。

由此 [T109](../23-Internal/separation.md) 后续的十二块计数、[T107](../23-Internal/descent.md) 的首次落点估计、以及依赖其强指数的 T16、T24、T45 都不再需要把 X 当作库外前提。T18 仍为待证，改动仅涉及其中已经推得的比较部分。这个证明没有给出有效的充分大门槛，也不能用当前有限验证区间代替该门槛。
