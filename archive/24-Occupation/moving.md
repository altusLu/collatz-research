# XXIV　T169　移动截点留下的非负质量

[总览](README.md) · [原核](../22-Balance/kernel.md) · [稀疏支集估计](../22-Balance/transport.md) · [整批周期](budget.md) · [原量的次项](second.md)

本页要解决一个误差累积问题。对每条额外周期 $O$，写
$s_j(O)=\sum_{T^jx\in O}1/x$。从 $s_j(O)/j\to d_0 q_C$ 只得 $s_j(O)\le jd_0 q_C+o(j)$，不够控制平方后二次项以外的增长。下面证明每个正误差都被一个与 $j$ 无关的常数控制，且这些常数对全部周期可求和。

## 1　可同时检验的集合

取任意有限或可数族非空、两两不交且前向不变的 $A_i\subset\mathbb N$，即 $T A_i\subseteq A_i$。要求其并 $A$ 满足
$\#(A\cap[1,Y])\le K Y^{1-\sigma}$，$K<\infty,\sigma>0$。记
$$
 C_i=\bigcup_{j\ge0}T^{-j} A_i,\quad q_i=d(C_i),\quad
 F_{j,i}=1_{C_i}-1_{A_i}\circ T^j,\quad s_{j,i}=P_j(A_i).
$$
$C_i$ 不交，因为一旦进入某个 $A_i$ 就不能离开。$1_{C_i}\circ T=1_{C_i}$，由 [T79](../21-Clock/renewal.md) 有自然密度。$F_{j,i}$ 是最终会进入、但到时刻 $j$ 仍未进入者的指标，$F_{j+1,i}=F_{j,i}\circ T$ 且逐点降至零。固定 $j$ 时 $\sum_i s_{j,i}<\infty$，由 [式 (208)](../22-Balance/transport.md) 后的 $P_j(y)\le2\cdot3^j/y$。

可取全体正周期各为一个 $A_i$，见 [式 (432)](budget.md)。还可在每个逃逸分量中任取一条无限轨道作为 $A_i$。这批集合的并上 $T$ 仍为单射，且
$$
 \sum_{y\in A} y^{-(1-g)}\ll1
 \tag{444}
$$
常数不依赖所选轨道。确实在 (432) 证明中，只对 $y\in A\cap[1,W]$ 计费。每个下降成功的目标仍在这个有限集合内，因为它严格小于 $y$。所需的只是给定 $j$ 时的单射，未用到满射。失败点照旧计数，再让 $W\to\infty$。这也适用于任意前向不变且 $T$ 在其上单射的集。不能将整棵合并的前驱树作为该单射集。

## 2　让截点增长，同时保住正号

取 $0<p<1$，暂时以 $p$ 表截断幂次。定义
$$
 m_p=\tfrac12(2^{-p}+(3/2)^p),\quad
 1<r<m_p^{-1/p},\quad R_j=4r^{j+1}\quad(j\ge-1).
$$
严格凸性给 $m_p<1$，并且 $-\ln m_p/p\to d_0$ 当 $p\downarrow0$。所以任意 $0<\ln r<d_0$ 均可先固定，再选足够小的 $p$。以下用
$$
 b_R(x)=\min(1,(R/x)^p),\quad v_R(x)=b_R(x)/x,\qquad
 \lambda_R(x)=\frac{b_R(x)-b_R(2x)/2-b_R(2x/3)/2}{x}.
$$
与 T113 的幂次 1 不同。这些 $v_R,\lambda_R$ 都绝对可和。置
$$
 \begin{aligned}
 \zeta_j(x)&=\lambda_{R_j}(x)-v_{R_j}(x)+v_{R_{j-1}}(x)\\
 &=\frac{b_{R_j/r}(x)-b_{R_j}(2x)/2-b_{R_j}(2x/3)/2}{x}.
 \end{aligned}
 \qquad
 \boxed{\begin{aligned}
 0&\le\zeta_j(x)\le v_{R_{j-1}}(x),\\
 \zeta_j(x)&=0&& (x\le R_j/2),\\
 \zeta_j(x)&\ge(1-r^pm_p)v_{R_{j-1}}(x)&& (x\ge R_j/r).
 \end{aligned}}\tag{445}
$$
当 $x\le R_j/r$，第一项的分子为 1，另外两项的平均不超过 1。当 $x\ge R_j/r$，后两项的平均不超过 $m_p(R_j/x)^p$。又 $r<2$，例如由凸性 $\ln m_p\ge-pd_0$ 即知。故有 (445)。特别地，
$$
 0\le v_{R_j}-v_{R_{j-1}}\le
     \frac{r^p-1}{1-r^pm_p}\,\zeta_j .
 \tag{446}
$$
差只在 $x>R_j/r$ 时非零。若直接沿用幂次 1，则 $m_1=1$，再小的固定增长率也不能这样做。

## 3　对所有时间和所有集合一起控制误差

用 $\langle f,h\rangle=\sum_x f(x)h(x)$，有符号核一律按 $x$ 从小到大求和。对任意 $B>0$，有
$$
 \boxed{\begin{aligned}
 d_0q_i-(s_{j+1,i}-s_{j,i})
  &=\langle v_{R_j},F_{j+1,i}\rangle
   -\langle v_{R_{j-1}},F_{j,i}\rangle
   +\langle\zeta_j,F_{j,i}\rangle+e_{j,i},\\
 \sum_i |e_{j,i}|&\ll_{B,K,\sigma,r,p}(1+j)^{-B}.
 \end{aligned}}\tag{447}
$$
**证明。** 由 [式 (202)](../22-Balance/kernel.md) 的不变标签形式和 [式 (209)](../22-Balance/transport.md)，左边恰是 $\langle\kappa,F_{j,i}\rangle$。对任意有限批指标、任意 $|\epsilon_i|\le1$，将 $F_{j,i}$ 乘 $\epsilon_i$ 相加。结果是一个有界不变函数减去 $f\circ T^j$，其中 $|f|\le1$，支集在 $A$。对不变部分用 (206)–(207)，对第二部分用 (211) 证明中的分段估计。把 $\kappa(x)$ 改为 $\kappa(x)b_{R_j}(2x/3)$ 的总误差为 $O_B((1+\ln R_j)^{-B})$。因为被删的乘子仍为在 $3R_j/2$ 之前为零、单调、介于 0 和 1 的函数，原分部求和原样成立。**不能逐个目标将同一个误差常数相加。**

对这个截断核重做 [式 (200)](../22-Balance/kernel.md) 的精确换元，完全不依赖幂次 1。其在 $F_{j,i}$ 上的值为
$$
 \langle v_{R_j},F_{j+1,i}-F_{j,i}\rangle
   +\langle\lambda_{R_j},F_{j,i}\rangle
   -\sum_{x\ {\rm 奇}}\frac{b_{R_j}(x)-b_{R_j}(x+1/3)}x F_{j,i}(Tx).
$$
末项对同一批符号和绝对值至多 $C_p/R_j$，由 $x>R_j-1/3$ 及导数界直接求和。代入 (445)，得到 (447) 第一式。对任意有限批按误差符号选 $\epsilon_i$ 再取上确界，因 $\ln R_j\asymp1+j$，即得第二式。

## 4　从每步近似到所有层的加性上界

记
$$
 d_{n,i}=\sum_{j<n}\langle\zeta_j,F_{j,i}\rangle,\qquad
 b_{n,i}=\langle v_{R_{n-1}},F_{n,i}\rangle,\qquad
 a_i=s_{0,i}+b_{0,i}-\sum_{j\ge0}e_{j,i}.
$$
则 $d_{n,i}\ge0$ 随 $n$ 不减，$b_{n,i}\ge0$，$\sum_i|a_i|<\infty$。将 (447) 相加，得
$$
 \boxed{\begin{aligned}
 s_{n,i}-nd_0q_i&=a_i-d_{n,i}-b_{n,i}+\sum_{j\ge n}e_{j,i},\\
 s_{n,i}&\le nd_0q_i+K_i,\qquad
 K_i=s_{0,i}+b_{0,i}+\sum_{j\ge0}|e_{j,i}|,\qquad
 \sum_i K_i<\infty .
 \end{aligned}}\tag{448}
$$
最后一句用 $\sum_i s_{0,i}\le\sum_{y\in A}1/y$、$\sum_i b_{0,i}\le\|v_4\|_1$ 和 (447)。误差尾在整个指标集的绝对和为 $O_B((1+n)^{-B})$，任意固定 $B$ 均可。这给出统一常数，未对 $K_i$ 数值化。

对每个固定 $i$ 有 $s_{n,i}/n\to d_0q_i$。例如用 [式 (211)](../22-Balance/transport.md) 固定截点 $R$，再让 $n\to\infty$，已进入指标逐点趋于 $1_{C_i}$，截断核绝对可和，最后 $R\to\infty$。由 (448) 还可对整族按任意有界权重相加取极限。如何从 (448) 得到扣掉主项以后的极限见[下一页](second.md)。
