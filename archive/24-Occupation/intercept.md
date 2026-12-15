# XXIV　T515　半截距检验，只用同一层低位字的正代表

[总览](README.md) · [整数代表](fibres.md) · [首次到达的间隙](sharper.md) · [不减的源](power-repeat.md) · [一层的上界](intercept-energy.md) · [延后层](intercept-delay.md)

只对正号。给定长度 $N$，枚举 $1\le c\le 2^N$ 的完整字，$a=a_N(c)$、$u=T^N c$，$C=2^Nu-3^a c$。本页 $C$ 是整数截距分子，$C/2^N$ 是实际截距。定义
$$
 \boxed{\begin{aligned}
 \mathcal A_N&=\{1\le c\le2^N:\ u\ge3,\quad 3^a c<C\},\\
 \mathcal A_N&=\{x\ge1:\ T^N x\ge3,\quad \Delta_N(x)>\ln2\},\\
 c\in\mathcal A_N&\ \Longrightarrow\
       0<c<2^{N-a},\qquad 3\le u<2(3/2)^a .
 \end{aligned}}\tag{1379}
$$
若奇输入的位置为 $0\le j_1<\cdots<j_a<N$，则
$C=\sum_i3^{a-i}2^{j_i}\le 2^{N-a}(3^a-2^a)$，用的是 $j_i\le N-a+i-1$。同字提升 $x=c+2^N s$ 的截距分子不变，修正超过 $\ln2$ 正是 $3^a x<C$。这立刻给出 $x<2^{N-a}$，故没有 $s\ge1$ 的提升满足。又 $2^N u=3^a c+C<2C$，得末点范围。换言之，截距超过末点的一半才计入。两边都严格，程序可直接比整数。

## 1　此时末点已经在环上

有
$$
 \boxed{\begin{gathered}
 \mathcal A_N\subseteq\mathcal A_{N+1},\qquad
 \bigcup_N\mathcal A_N=\{x:\ x\text{ 最终进入非主周期}\},\\
 c\in\mathcal A_N\quad\Longrightarrow\quad
 T^N c\text{ 已在非主环上}.
 \end{gathered}}\tag{1380}
$$
若末点尚未重复，整个路径是其首达段，与 (399) 矛盾。因此末点已在某一周期上。它不在 $\{1,2\}$，以后也不会进入这两点。$\Delta_N(c)$ 不减，故一经入表永不退出。另一方面，一圈至少有一次奇输入，其修正为严格正数，反复走圈的累计修正必越过 $\ln2$。没有用任何环长的有效界。

## 2　平方的分子也不减

令
$$
 \boxed{\begin{aligned}
 L_N^*(y)&=\sum_{\substack{c\in\mathcal A_N\\T^N c=y}}1/c,\qquad
 W_N^*=\sum_{y\ge3} L_N^*(y)^2,\qquad W_0^*=0,\\
 W_{N+1}^*&\ge W_N^*,\qquad W_N^*\le\mathcal E_N .
 \end{aligned}}\tag{1381}
$$
上一层已入表的全部权按周期置换，平方和不变。新来的权非负。若存在非主环 $O$，有 $W_N^*\gg_O N^2$。确实，沿所有 $0\le j\le N/2$ 首次到 $m_O$ 的源，在余下时间里都能走至少 $\lfloor N/(2\ell_O)\rfloor$ 圈。$N$ 充分大时它们全部入表。各个 $j$ 的倒数和至少为 $c_0/m_O$，用 (1365) 的单位入口自身。对环上 $\ell_O$ 个点用柯西即得。

特别要删去主环两点。若只检验 $3^a c<C$，取 $c=1$ 反复绕主环就会入表，任何层面上的消失判据都会被破坏。反之，若某层 $\mathcal A_N$ 为空，只排除了修正已累计到门槛以上的环路，不能据此排除更长或损失更小的周期。
