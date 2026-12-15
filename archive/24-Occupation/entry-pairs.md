# XXIV　T187–T188　沿另一条轨道追到首个低点

[本轮总览](README.md) · [一般稀疏测试](sparse-pairs.md) · [双重收敛](differences.md) · [原像计数](cutoff.md) · [原消失判据](../22-Balance/limits.md)

[T185](sparse-pairs.md) 对一般的稀疏测试要分开估计下降中的上冲。两支合并有一条一般测试不具备的性质。一旦从另一侧前驱进入给定轨道，**之后的每次下降都落在这条轨道上**。因此可以走完当前下降，把计数放到低处。

## T187　同时估计整条轨道未被访问的另一侧

沿用 $U_{R,n}$、$A_n$、$A=A_\infty$、$s$ 的定义，取 $1\le n\le\infty$。对任何正整数 $b$，记 $S_b=\{s(y):y\in\mathcal R(b),\ s(y)\text{ 有定义}\}$，$\Gamma$ 为环外直接入口。令
$$
 g=1-H_2(1/\log_2 3)+1/351,\qquad
 \rho=g+1/200000,\qquad \xi=g+1/400000 .
$$
则一致有
$$
 \boxed{\displaystyle
 \sum_{z\notin U_{R,n},\,z\in S_b\cup\Gamma}A_n(z)
      \ll e^{C\sqrt{\ln R}} R^{-\rho}
      \ll R^{-\xi}.}\tag{487}
$$
后一个不等式需要很大的绝对常数，并未给出实用数值门槛。用这种小的指数差只是为了在后面可以求临界幂次矩。

### 1　保留已有证明中的余量

在 [式 (412)](cutoff.md) 的证明中，$H_2(1/\log_2 3)<0.95$，而
$$
 0.04/14-1/351>1/200000 .
$$
故 $D'_m$ 的整档计数仍有 $\# D'_m\ll2^{(1-\rho)m}$，并有正的指数余量。以同样理由，[式 (432)](budget.md) 及 [T182 第 1 节](differences.md) 中改变阈值引入的多项式也可吸收，$4(1-\rho)>3$ 仍成立。于是 $\#((\mathcal R(b)\cup\mathcal P)\cap[1,Y])\ll Y^{1-\rho}$，对任意 $b$ 一致。这里 $\mathcal P$ 表示全部周期点。$S_b\cup\Gamma$ 也有同一计数上界，而且任一轨道至多访问其中四个不同点，见 T182。

### 2　成功的下降也只能落入少数几个低点

对 (487) 左边，取 [T185](sparse-pairs.md) 的 $J,Q,H$，同样先用 (476) 切去 $x>Q$，再付初值和回返修正 $O(R^{-\rho})$。剩下按 $1/x$ 计的源只需 $R<x\le Q$。若其中一个源 $x$ 在 $j<n$ 首达某个 $z\notin U_{R,n}$，则 $j<\tau_R(x)$。按 (284) 的前驱计数，把每档下降预算改成 $l_m=m+\lfloor m/14\rfloor$，故仍在 $H$ 内。第一处失败的全部源，计入此前、此后所有合格 $z$，至多花费
$$
 C(H+1)^3\sum_{2^m>R}2^{-\rho m}\ll (H+1)^3 R^{-\rho}.
$$
这一步用每源至多四个，**不能**改计整条路径的长度。

如果一直成功，则首次低点 $v=T^{\tau_R(x)}x$ 满足 $\tau_R(x)\le H$。对 $z\in S_b$ 有 $Tz\in\mathcal R(b)$，对 $z\in\Gamma$ 有 $Tz\in\mathcal P$。由于这两个集合均前向不变，且 $j<\tau_R(x)$，必有
$$
 v\in(\mathcal R(b)\cup\mathcal P)\cap[1,R].
$$
无须断言 $v$ 在原观察窗口内。对**固定的** $v$，在第一次到 $[1,R]$ 前所有输入均大于 $R$。如 (274)、(284)，固定时间 $1\le t\le H$ 和奇步数时，倒数和至多 $t/(3R)+1/R$。求和得每个 $v$ 至多 $C(H+1)^3/R$。乘以 $O(R^{1-\rho})$ 个候选和每源至多四个的重数，即证 (487)。这一做法与 [T108](../23-Internal/descent.md) 的逃逸侧支计数相关，此处同时处理任意起点、有限时限、所有周期和首达层的总变差。

## T188　把所有分叉的误差指数提高到 g 以上

取 $\xi$ 如上。则
$$
 \boxed{\begin{aligned}
 \sum_{k\notin\mathcal J_{R,n}} A_n(a_k)A_n(b_k)&\ll R^{-\xi},\\
 0\le W_n-\left(2\sum_{k\in\mathcal J_{R,n}}
     f_n(a_k)f_n(b_k)-f_n(4)^2\right)&\ll R^{-\xi}.
 \end{aligned}}\tag{488}
$$
允许 $n=\infty$，此时 $f_\infty=m,\ W_\infty=W$。在第二行右端也可将每个保留的 $f_n$ 改为任意**较早的同一层**，但此时左端也必须改成对应层的 $W$。第 $n$ 层的筛选已覆盖所有较早层的筛选。

**证明。** 只需对 $z\notin U_{R,n}$ 的侧支求和
$\sum_z A_n(z)A_n(s(z))$。另一侧由 (477) 及 (476) 有
$$
 A_n(y)\le 2/y+
   C\sum_{x\le Q}x^{-1}1_{\mathcal R(x)}(y)+F_Q(y),\qquad
 F_Q(y)=\sum_{j\ge0}\left|\sum_{\substack{x>Q\\ H_y(x)=j}}\kappa(x)\right|,
 \qquad\|F_Q\|_*\ll R^{-3}.
$$
用 (479) 将 $F_Q$ 和 $2\,1_{y>Q}/y$ 的贡献合计控制为 $O(R^{-3}+Q^{-g})$。低处的 $2/y$ 已能并入 $x=y$ 的轨道。余下每个 $x\le Q$，有 $s(z)\in\mathcal R(x)$ 当且仅当 $z\in S_x$。故 (487) 第一界给总量
$$
 \ll\left(\sum_{x\le Q}1/x\right)e^{C\sqrt{\ln R}}R^{-\rho}
     \ll e^{C'\sqrt{\ln R}}R^{-\rho}\ll R^{-\xi}.
$$
相加的是全部分叉的误差，未乘分叉数。第二行由 $f_n\le A_n$ 即得。

### 空间矩与时限

令 $b_n(y)=\min(\{y\}\cup\{x:H_y(x)<n\})$，$b_\infty(y)=\min B_y$。对 $n\ge1$，$y\in U_{R,n}$ 等价于 $b_n(y)\le R$。因此由 (487)–(488) 按倍增段求和有
$$
 \boxed{\displaystyle
 \sup_{1\le n\le\infty}
 \left(\sum_k \max\{b_n(a_k),b_n(b_k)\}^{g} A_n(a_k)A_n(b_k)
         +\sum_{z\in\Gamma} b_n(z)^g A_n(z)\right)<\infty .}\tag{489}
$$
$g<\xi$ 正是这里需要的余量。将 $n=\infty$ 的 $b_\infty(y)$ 换成 $y$ 会强得多，这里没有得到。特别是一个很高的末点仍可由很小的源抵达。

**直接用途。** 取任意 $R(n)\to\infty$，即使与 $n$ 没有给定比例，(488) 中有限计算的差也趋于 $W$。其相关分叉数至多 $\lfloor R(n)\rfloor$。要证 (221)，仍须证明所得差的下极限不正。若 $n$ 有限且所有低源最终去 1，测点必在主分量，但不能由此把这些测点在第 $n$ 层的实际权重直接换成极限。有关有限变号见 [T180](alignment.md)。

### 自检回代　两条臂都没见过时，误差可以再平方一次

令 $\alpha=0.066048$，$D_R=\exp(C\sqrt{\ln R})R^{-\alpha}$，$C$ 可以在有限次使用后放大。对 $R\ge3,\ 1\le n\le\infty$，以 [T506](primitive-test.md) 回代 (487)、(488)，并另分一次早到与晚到，得
$$
 \boxed{\begin{aligned}
 \sup_b\ \sum_{\substack{z\in S_b\cup\Gamma\\z\notin U_{R,n}}} A_n(z)
  +\sum_{k\notin\mathcal J_{R,n}} A_n(a_k)A_n(b_k)&\ll D_R,\\
 \sum_{\substack{k:\ a_k\notin U_{R,n}\\ b_k\notin U_{R,n}}} A_n(a_k)A_n(b_k)
   &\ll D_R^2 .
 \end{aligned}}
$$
特别地，可分别用 $R^{-0.06603}$ 和 $R^{-0.13206}$。第一行包括只漏一条臂。第二行的平方来自**两份源质量**的计数，不是两路后续奇偶位独立。它加强 [(485)](sparse-pairs.md) 的第三行，适用于所有首达层的总变差。下文没有把周期上 $P_n$ 的重复回访直接交给 $A_n$。

**替换 (487) 中的两个指数。** 在 $(2^{m-1},2^m]$ 定义失败点为 $m+\lfloor m/3\rfloor$ 步内未降到 $2^{m-1}$ 或更低的点。全程实修正为 $O(m2^{-m})$，所以 (1354) 第二行用固定 $D=2$，得到至多 $O(2^{(1-\alpha)m})$ 个失败点。小档调常数，1 另算失败。

任何一段互异路径和全体最小周期的高低计数也可换成 $O(Y^{1-\alpha}\ln(2Y))$。这里计的是落在 $[1,Y]$ 中的点。将 $Y$ 向上取为 $2^l$。在 [(1284)](all-paths.md) 的切段证明中改用
$\min(0,\lceil\log_2 x\rceil-l)$。高处走一步不增加，低处失败点走一步至多加 1，其余低处起点在 $O(l+1)$ 步内至少减 1。有限互异段端点损失至多 $l$ 次下降及一个未完成段。对周期先重复许多圈再平均，无端点损失，最后在不同周期上只付一份失败点计数。任一正向轨道拆成互异段和一个环即得同样结论。

令 $J,Q,H$ 如 (487) 的证明。低于 $Q=2^J$ 的源若在 $H=2(J+1)^2$ 步内未降到 $R$ 或更低，则按档下降时必先有一次失败。到第一个失败档的入点 $u\in(2^{m-1},2^m]$ 前，输入都高于 $2^m$，初始档允许零步。由 (274) 每个 $u$ 的源倒数和至多 $C(H+1)^3/2^m$。故
$$
 \sum_{\substack{x\le Q\\\tau_R(x)>H}}\frac1x\ll D_R .
$$
其余源如在 $j<n$ 到达 $S_b\cup\Gamma$ 内一个未被 $U_{R,n}$ 访问的点，必有 $j<\tau_R(x)$。首次低点在 $(\mathcal R(b)\cup\mathcal P)\cap[1,R]$，按刚证的空间计数及 $O((H+1)^3/R)$ 的逐落点界支付。结合 (487) 中每条路至多四个不同目标的重数、(476) 的源尾和上面的空间计数，得到第一行的第一项。不必改动 (475) 的测试范数。用 (488) 同样的换序，将 $\sum_{x\le Q}1/x\ll 1+J$ 并入指数常数，得到第一行的第二项。

**两臂都遗漏。** 在 $y\notin U_{R,n}$ 上，将 (477) 的上界分成三份。用 $H_y$ 表示首次到达时间。
$$
 \begin{aligned}
 A_n(y)&\le C\big(L(y)+B(y)\big)+E(y),\\
 L(y)&=\sum_{x\le Q,\ \tau_R(x)>H}x^{-1}1_{\{y\in\mathcal R(x)\}},\\
 B(y)&=1_{\{y\notin U_{R,n}\}}
       \sum_{\substack{x\le Q,\ \tau_R(x)\le H\\H_y(x)<n}}1/x,\qquad
 E(y)=F_Q(y)+2\,1_{\{y>Q\}}/y .
 \end{aligned}
$$
$2/y$ 在 $y\le Q$ 时并入 $x=y$，$\|E\|_*\ll R^{-3}$。有一侧用 $L$ 时，另一侧保持原来的 $A_n$。对每个 $x$，另一侧目标在 $S_x$，可用第一行付 $O(D_R)$。再乘所选 $x$ 的总权 $O(D_R)$。有一侧用 $E$ 时，另一侧也保持 $A_n$，用 (479)。形式上可先从每侧 $A_n$ 依次扣去不超过 $CL,E$ 的部分，余下只需估两侧的 $B$。

$B$ 中的命中时刻严格早于 $\tau_R(x)$，所以每源至多计 $H$ 次，$\sum_y B(y)\ll H(1+J)$。对固定 $y$，所有输入都高于 $R$，对 $0\le j\le H$ 用 (274) 得 $\sup_y B(y)\ll(H+1)^3/R$。其配对积总和至多为这两个界的乘积，$R^{-1}\exp(C\sqrt{\ln R})\ll D_R^2$。证毕。

当 $n=\infty$，合并点未被访问恰好等价于两条臂都没被访问。因为合并点若不超过 $R$，较小奇前驱必已被访问。这个等价不能直接移到有限 $n$ 的最后一步。见 [T563 末节](discount-pairs.md) 对极限有符号尾的下界和 [T308 的单层回代](clipped-sample.md)。
