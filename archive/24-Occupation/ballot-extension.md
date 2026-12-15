# XXIV　T286　在筛后的真实整数上，后续一小段可以按整字计数

[总览](README.md) · [联合余数](ballot-residue.md) · [逆权及尾部](ballot-shell.md) · [原筛](tilted-bound.md)

取 $\rho=127/(128\lambda)$ 和 [T284](ballot-wall.md) 的 $N_n$，令 $\gamma=1-H_\rho>0$。用 $\mathbb P_n$ 表示在 $1\le b\le2^n,\ b\in J_n$ 的有限集合上等权。记 $P$ 为最初 $\lfloor n^{1/3}\rfloor$ 位正向字，$a$ 为前 $n$ 步的奇输入数，$V_t$ 为第 $n+1$ 至 $n+t$ 位的**实际**奇偶字。

## 1　对哪些信息可以暂时用整字替代

存在 $c_0,c_1>0$，在 $t+h\le c_0\ln^2(n+2)$ 时，对任意模长 $3^h$、任意区间 $I\subset[0,1]$ 和任意 $|f|\le1$ 有
$$
 \boxed{\begin{aligned}
 &\left|\mathbb E_n[1_{\{b/2^n\in I\}}f(P,a,b\bmod3^h,V_t)]\right.\\
 &\quad-\left.\frac{|I|}{3^h2^t}
        \sum_{u\bmod3^h,\ v\in\{0,1\}^t}
                        \mathbb E_n f(P,a,u,v)\right|
     \le C e^{-c_1\ln^2(n+2)} .
 \end{aligned}}\tag{737}
$$
对每一对 $(u,v)$ 应用 (735) 时，$v$ 由 $T^n b\bmod2^t$ 唯一给出，函数只余下 $P,a$ 两个变量。对 $3^h2^t$ 个误差相加，选充分小的 $c_0$ 即可。这个证明保留的是按所有前缀联合加权的误差。若只取某一条稀有前缀再除以它自己的概率，误差可能失效。也不能把 $P$ 换成整个 $n$ 位历史，因为全历史已唯一决定正代表和它的后续。

## 2　真实延长的条件比例

能否从 $J_n$ 延长到 $J_{n+t}$ 只依赖 $n,a,V_t$。故
$$
 \boxed{\begin{aligned}
 \mathbb P_n(J_{n+t})
  &=\frac{N_{n+t}}{2^tN_n}
       \big(1+O(e^{-c_2\ln^2(n+2)})\big),\\
 t=\lfloor c_0\ln^2(n+2)\rfloor\quad&\Longrightarrow\quad
    \mathbb P_n(J_{n+t})\ll e^{-c_3\ln^2(n+2)} .
 \end{aligned}}\tag{738}
$$
第一行右端未加误差的比值，恰是给每条已通过的字接上所有 $2^t$ 个尾字后继续通过者占比。由 (733)，这个比值介于 $c(n+t)^{-3/2}2^{-\gamma t}$ 和 $C n^{3/2}2^{-\gamma t}$ 之间。将 $c_0$ 再减小一次即可把 (737) 的绝对误差变成相对误差，并有第二行。第一行还可由 (735) 对长度 $n+t$ 用 $I=(0,2^{-t}]$ 直接推出。两种证明在计数上应给同一结果。

这允许估计真实的短后段，保持起点恰是 $[1,2^n]$ 内的最小正代表。**不能不断串接**第一行。到达 $n+t$ 时，先前选取的集合仍只有 $b\le2^n$，占下一次整层试验的空间比例已缩为 $2^{-t}$。反复缩短区间会把 (735) 的相对误差耗尽。

## 3　对大整数尾部的改进

$J$ 中每个 $b\le2^s$ 都通过 $s+t_s$，$t_s=\lfloor c_0\ln^2(s+2)\rfloor$。用 (738) 与 (733) 的上界，
$$
 \boxed{\displaystyle
 \#(J\cap[1,2^s])\ll 2^{H_\rho s}e^{-c\ln^2(s+2)},\qquad
 \sum_{b\in J,\ b>R}\frac1b
  \ll R^{-\gamma}e^{-c\ln^2(2+\ln R)}\quad(R\ge2).}\tag{739}
$$
把每个倍增档的计数除以其下端点再相加即可。对目标量 (711) 中的 $\Phi$ 有相同的尾估计。这里没有使用 (263) 的两素数间距结论。估计消去的是随高度上移的部分，固定正代表能否一直通过仍是另一问题。
