# XXII　T98–T99　可以整批剔除哪些末点

[总览](README.md) · [平方和判据](energy.md) · [极限证明](limits.md) · [含无穷尾部的有限复算](checks/energy.csv)

## T98　小起点的轨道以外，平方和任意负幂小

取 $0<\alpha<1$ 固定，$X_n=\exp(n^\alpha)$。记
$$
 B_{n,X}=\{T^j x:1\le x\le X,\ 0\le j<n\}.
$$
在 Q 下对任意 $A>0$，
$$
 \boxed{\displaystyle
 \sum_{\substack{y\ge3\\ y\notin B_{n,X_n}}}P_n(y)^2
 \ll_{\alpha,A} n^{-A},\qquad
 \sum_{y>2^n}P_n(y)^2\ll_A n^{-A}.}\tag{231}
$$
这里允许环上点，也允许末点很大。第一式只留下至多 $n\exp(n^\alpha)$ 个实际整数。它们仍可能承载线性或二次增长。

**证明。** 对任何 $y$，首次命中倒数和 $h_k(y)$ 在 $k=0$ 等于 $1/y$。对 $k\ge1$，由首次命中集合换元，有
$$
 h_k(y)=\sum_{H_y(x)<k}\kappa(x)+\frac{1_{\{r_y>k\}}}{y},
 \qquad r_y=\inf\{j>0:T^j y=y\}.
$$
空集时 $r_y=\infty$。若 $y\notin B_{n,X}$，则 $y>X$ 且对所有 $k\le n$，上式和中没有 $x\le X$。用 [式 (207)](transport.md) 的一致界，$h_k(y)\le1/X+O_B(\epsilon_B(X))$。到达第 $n$ 步的所有源按首次命中分组，故
$$
 P_n(y)\le\sum_{k=0}^n h_k(y)
 \ll_B(n+1)(1+\ln X)^{-B}.
$$
在 $y\le16^n$ 内，用此最大值乘总一次和 $O(1+n)$，截断尾部另付 $O((9/16)^n)$，见 [T94](limits.md)。取 $X=X_n$，再取充分大的 $B$ 即得第一式。因 $(3/2)^n(X_n+1)<2^n$ 最终成立，第二式随之成立。

**更小的候选表。** 若只要证明消失，取任意 $D(n)\to\infty$，即使增长极慢，也有
$$
 \boxed{\displaystyle
 \limsup_{\min(t,Y)\to\infty}S_t(Y)\le0
 \quad\Longleftrightarrow\quad
 \liminf_{n\to\infty}
 \frac1n\sum_{\substack{y\in B_{n,D(n)}\\y\ge3}}P_n(y)^2=0.}\tag{232}
$$
必要性由 (221)。充分性在 (213) 的第一行仅对 $A_{n,R}$ 用 Cauchy–Schwarz。先固定 $R$，最终 $D(n)\ge3R/2$，所以该集合包含于候选表。然后沿同一列取下极限，最后再放大 $R$。这里因子仍是固定的 $R+1$。把它提前改为 $D(n)$ 就不能从所写条件推出消失。式 (232) 不声称慢增长时仍有 (231) 的速率。

### 已核实到 1 的末点

另有精确计数
$$
 \sum_{H(y)=k}P_n(y)=h_{n+k}\qquad(k\ge2).
 \tag{233}
$$
因为从环外再走恰好 $k$ 步首次到 1 的源此前不可能到 1。故按 Q 下 $h_j$ 一致有界，全部 $2\le H(y)\le o(n)$ 的末点平方和是 $o(n)$。更强地，**主分量中所有非环点的平方和是 $o(n)$**。对固定 $R$，$B_{n,R}$ 中的这些点只来自 $[1,R]$ 内最终到 1 的有限条轨道，故个数有仅依赖 $R$ 的上界。其余非周期点用 (212)，和 [T94](limits.md) 的非周期尾部证明相同。先令 $n\to\infty$ 再令 $R\to\infty$。不能用这个极限证明来给某个有限失效时钟强行分类。

## T99　无外部输入的无穷平方和包络

令 $s_0(y)=1$，并在正整数上递推
$$
 s_{n+1}(y)=\tfrac12 s_n(2y)+\tfrac32
     1_{\{y\equiv2\bmod3\}}s_n((2y-1)/3).
$$
无奇原像时省去第二项。由归纳，$s_n$ 以 $P=3^n$ 为周期，其周期均值为 1。它是到达 $y$ 的长度 $n$ 逆字的斜率 $3^a/2^n$ 之和。正号下每个通过整除的逆步给正整数，周期递推不会因低端负原像被破坏。对每个这样的字，$y=(3^a/2^n)x+c$，$0\le c\le c_n=(3/2)^n-1$。故
$$
 \frac{s_n(y)}y\le P_n(y)\le \frac{s_n(y)}{y-c_n}\qquad(y>c_n).
$$
令 $A_n=P^{-1}\sum_{y=1}^{P}s_n(y)^2$。对任一整数 $M\ge2,M>c_n$，
$$
 \boxed{\displaystyle
 \frac{A_n}{M+P}\le\mathcal E_n-\mathcal E_n(M)
 \le A_n\left(\frac1{M-c_n}+\frac{P}{(M-c_n)^2}\right).}\tag{234}
$$
从 $M+1$ 开始按完整周期分块。下界用每块最右端的分母，再以积分下界级数。上界用每块左端之前的分母，首项单列，其余用积分。公式对 $M$ 不是整周期倍数时也成立。

[复算](checks/energy.py) 对 $M=\max(59049,3^n)$、$0\le n\le12$ 求完整逆像。每个 $1/x$ 向下取整到 $2^{-96}$，各末点上界加回原像个数乘 $2^{-96}$，平方仍保序。最后与 (234) 合并，十位小数向外舍入。这里 $A_n$ 是整段快捷步的周期平均。它和 [第 146 稿](https://rstation.ai/problems/collatz/papers/146) 的固定奇步随机偏移能量有不同的时钟和归一化。不能把后一种均方结论用作前者的小整数相对界。
