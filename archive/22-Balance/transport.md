# XXII　T90–T91　对变化目标一致的有符号和

[总览](README.md) · [正负配对](kernel.md) · [平方和](energy.md) · [稀疏集合](sparse.md)

本页只加 [Q](../13-Branching/transfer.md)。沿用 $T,\kappa,\epsilon_A,L_R$ 等[上一页](kernel.md)记号。关键是保留有符号和，直到对目标集合取得一致估计。后文选出的目标可以依赖整数计数结果。

## T90　时钟、首次到指定点和任意末点测试

取 $X\ge2$，$l=\lfloor\log_2(2X/3)/4\rfloor$（小 $X$ 直接调整常数）。下列每种 $f$ 均满足
$$
 \boxed{\displaystyle
 \left|\sum_{y\le X}(3\,1_{\{y\equiv2\bmod3\}}-1) f(y)\right|
 \ll_A X\epsilon_A(X).}\tag{206}
$$

1. 任意 $f(y)=g(T^j y)$，$j\ge l$ 且 $|g|\le1$。特别包括任意有界不变指标。
2. 任意正整数目标 $a$ 的首次到达指标 $1_{\{H_a(y)\le k\}}$，$H_a$ 从零步起算，允许取“最终到达”。有限时限和目标均可随 $X$ 改变。

**证明。** 对第一类，用 [T78 式 (167)](../21-Clock/renewal.md)，取 $u=\log_2(2X/3)$，在两边的末点上再走 $j-l$ 步后检验 $g$。左边得到 $f(Tx)$ 在 $x\le2X/3$ 的均值。先将 $X$ 取成整数，奇分支的像恰为 $[1,X]$ 中模 3 为 2 的点，偶分支的像为 $[1,\lfloor X/3\rfloor]$。右边是上述小区间与 $[1,X]$ 两个均值的半和。消去小区间，取整至多付 $O(1)$。实数 $X$ 用整数部分作相同计数，若 $l$ 取大了一步仍可用第一类。

第二类若 $k\ge l$，先走 $l$ 步再问剩余时钟，漏掉的只可能是前 $l$ 步已经经过 $a$ 的起点。每个点一步至多有两个原像，例外个数小于 $2^l$，对 $a$ 一致。若 $k<l$，整个指标的支集本就少于 $2^l$。由 $2^l\ll X^{1/4}$ 得 (206)。并未把“目标固定时的极限”直接用在移动目标上。

对 $R<Z$，按 [T87](../21-Clock/trace.md) 拆出 $O(y^{-2})$ 的分母修正并分部求和。只要 (206) 在 $R\le X\le Z$ 全程可用，就有
$$
 \left|\sum_{R<y\le Z}\kappa(y)f(y)\right|\ll_A\epsilon_A(R).
 \tag{207}
$$
用 (206) 时将幂次加大两阶。首次到达指标可一直取到 $Z=\infty$。一般末点测试必须另处理 $\ln X$ 太大的部分。

## T91　倒数权重从一层传到下一层

定义
$$
 P_n(y)=\sum_{T^n x=y}\frac1x,\qquad
 P_0(y)=\frac1y,\qquad
 P_{n+1}(y)=P_n(2y)+1_{\{y\equiv2\bmod3\}}P_n((2y-1)/3).
 \tag{208}
$$
无奇原像时第二项取零。这里 $P_n$ 不作概率归一化。每个逆像 $x$ 都满足 $y\le(3/2)^n(x+1)$，故 $P_n(y)\le2\cdot3^n/y$，所有固定 $n$ 的平方和有限。记 $P_n(f)=\sum_y P_n(y) f(y)$，只在绝对可和时如此使用。将同一逆像按第一步分组，精确得到
$$
 P_{j+1}(f)-P_j(f)=\sum_x\kappa(x) f(T^j x).
 \tag{209}
$$

### 有限目标的统一估计

若 $0\le f\le1$，支集大小至多 $D\ge1$，则对 $n\ge1,R\ge2$，
$$
 \boxed{\displaystyle
 \left|P_n(f)-\sum_{j=0}^{n-1}L_R(f\circ T^j)\right|
 \ll_A \ln(2D)+\ln R+n\epsilon_A(R).}\tag{210}
$$
不含支集最大整数。即使 $f$ 依赖 $n,R$ 和 $P_n$ 也适用。

**证明。** 先说明如何把 (209) 右边换成 $M_R(f\circ T^j)$。在 $X\le2^{3j}$ 的各段上可用 (206) 第一类及 (207)。因 $1-b_R(2x/3)$ 在 $3R/2$ 前为零且不降，分部求和后这部分损失至多 $O_A(\epsilon_A(R))$。在 $x>2^{3j}$ 上，$T^j x$ 能落入支集的源至多 $D2^j$ 个，$|\kappa(x)|\ll1/x$，损失至多 $O(D4^{-j})$。从
$j_0=\min(n,\lceil\log_2(2D)\rceil)$ 起求和，后者合计有界。此前直接以 $P_{j_0}(f)\le\sum_{x\le2^{j_0}D}1/x\ll\ln(2D)$ 处理，且各 $L_R$ 有界。

对 $j_0\le j<n$ 代入 [式 (200)](kernel.md)，$V_R$ 两端的差至多 $O(\ln R)$，修正合计 $O(n/R)$。得到 (210)。这里没有在一个无穷集合上直接相加逐个目标的误差。

### 稀疏支集的统一估计

若固定 $\eta>0$，$B\subset\mathbb N$ 满足 $\#(B\cap[1,Y])\le C Y^{1-\eta}$，且 $f$ 支持在 $B$、$|f(y)|\le C\ln(2y)$，则 $P_j(f)$ 绝对可和，且
$$
 \left|P_{j+1}(f)-P_j(f)-M_R(f\circ T^j)\right|
 \ll_{A,C,\eta}(1+j)\epsilon_A(R).\tag{211}
$$
若 $|f|\le1$，右端可去掉 $1+j$。

**证明。** 在 $X<x\le2X$ 上，落入 $B$ 的点数至多
$$
 C'2^j\{(3/2)^j X\}^{1-\eta}\le C''3^j X^{1-\eta}.
$$
因此 $X\ge2^{b j}$ 时，取固定充分大 $b=b(\eta)$，粗界给绝对和 $O(X^{-\eta/2})$，已计入 $\ln(2T^j x)\ll\ln(2X)+j$。在 $X<2^{b j}$ 时，(206) 的原证明需把缓冲步数改短。取 $l=\lfloor\log_2(2X/3)/(2b+4)\rfloor$。此时 $l\le j$，而 [式 (167) 的证明](../21-Clock/renewal.md) 对任意固定正比例的缓冲步数小于总位长且留有线性余量均成立。每段先将 $f$ 截在可能用到的 $y\le(3/2)^j(2X+1)$，再除以该段上界 $O(1+j)$。对段内任意子区间同样成立。按倍增段分部求和，可取更大幂次吸收段数，得 (211)。

### 一处有用的单点恒等式

若 $a$ 非周期，即 $T^k a\ne a$ 对一切 $k>0$，同一源至多命中 $a$ 一次。对 (209) 逐层相加得到
$$
 \boxed{\displaystyle
 P_n(a)=\frac1a+\sum_{H_a(x)<n}\kappa(x)
 =\frac1a+\sum_{\substack{x\le R\\ H_a(x)<n}}\kappa(x)+O_A(\epsilon_A(R)).}\tag{212}
$$
误差由 (207) 一次给出，完全不带 $n$ 或 $a$ 的因子。特别地，$P_n(a)$ 对全部非周期 $a,n$ 一致有界。如果 $a>R$ 且前 $n$ 层没有 $x\le R$ 经过 $a$，则 $P_n(a)\le1/R+O_A(\epsilon_A(R))$。在周期上重复访问会破坏第一等式，须改用[首次到达分解](limits.md)。
