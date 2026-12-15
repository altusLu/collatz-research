# XXIV　T549　沿相邻奇输入作差，只付三进制逆路最大累计的末层增量

[总览](README.md) · [高处原估计](grid.md) · [移动分档](history-phase.md) · [整数表](checks/history.cpp) · [复算](checks/history.py)

取 $R=2^{53}$，也可以取更大的同一高度门槛。看正号的一段连续轨道 $x_i=T^i x$，$i\in I=[a,b]\cap\mathbb Z$，所有 $x_i>R$。记
$$
 Z=\sum_{i\in I,\ x_i\text{ 奇}}1/x_i,\qquad
 W=\sum_{i\in I}1/x_i .
$$
本页不要求互异，互异仅在下页计数时使用。相邻奇输入 $u,v$ 满足 $2^e v=3u+1$，$e\ge1$。除了首个奇输入，其余均为模 3 单位。

## 1　整数势的递推

取 $S=2^{30}$。在模 $3^{j+1}$ 的单位上构造整数 $P_j$，$P_0=S$，非单位全置零。对 $1\le j\le15$ 置
$$
 \boxed{\begin{aligned}
 P_j(z)&=S+
 \max_{\substack{1\le e\le16,\ 2^e z\equiv1\ (3)\\
                         u=(2^e z-1)/3,\ 3\nmid u}}
   \left\lfloor\frac{3P_{j-1}(u)}{2^e}\right\rfloor,\\
 M&=3^{d+1},\quad
 D(z)=\frac{P_d(z)-P_{d-1}(z)+2}{S},
                 \qquad 1\le d\le15,\quad 3\nmid z .
 \end{aligned}}\tag{1481}
$$
对非单位另置 $D(z)=0$。每层取自己的模数，故表达式的每个商都只用已知的低位。每个单位至少有一条 $e\le4$ 的合法选择。满足 $2^e z\equiv1\bmod3$ 的头两个指数相差 2，模 9 乘 4 使二者不可能同时给非单位的商。于是最大增量至少 $3S/16$。又
$$
 \boxed{\displaystyle
 S\le P_{j-1}(z)\le P_j(z)\le
        \big(2(3/2)^{j+1}-2\big)S,\qquad
 0<D(z)<2048\quad(3\nmid z).}\tag{1482}
$$
单调性由单位集合上的递推归纳，最后上界由乘 $3/2$ 再加 1 的几何和。$e\ge17$ 时 $3\cdot2048/2^e<3/16$，即使不取整也无法超过已有选择。这个截断不会漏掉很长的实际偶串。

## 2　为什么不能把所有前驱的倒数加起来

令 $P=P_{d-1}/S$。不论实际相邻单位奇输入之间隔了多少步，都有
$$
 \boxed{\begin{aligned}
 \frac1v+\frac{P(u)}u-\frac{P(v)}v&\le\frac{D(v)}v,\\
 Z&\le\sum_{i\in I,\ x_i\text{ 奇}}\frac{D(x_i)}{x_i}
                       +\frac{2048+2}{R}.
 \end{aligned}}\tag{1483}
$$
确实 $P(u)v/u=3P(u)2^{-e}(1+1/(3u))$。用 (1481) 控制第一个因子，向下取整至多损失 $1/S$，乘法修正另损失至多 $2048/(3R)<1/S$。这正是加 2 个刻度的原因。将第一行从第二个单位奇输入开始相加，首端剩余项非正，末端至多 $2048/R$，再加最初至多两个未计的奇输入，得第二行。整段没有足够多奇输入时也成立。

这里取的是同一后继所有合法前驱中最大的累计值。上一层已经给该后继预付了大部分费用，两层作差会消去这部分。若把每条相容历史都看成在实际轨道上发生一次，就不会有这道扣除。
