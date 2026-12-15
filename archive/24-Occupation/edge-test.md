# XXIV　T196　用线性步数内的两次前移给式 (221) 上界

[本轮总览](README.md) · [永久分歧](edge-bound.md) · [有限迟到](../21-Clock/renewal.md) · [两种分量的代价](first-pairs.md) · [对照与复算](edge-control.md)

取 $X=2^N$。均匀取整数 $t\in[1,X]$，考虑下列任意一种起点对
$$
 (u,z)=(t,t+1)\quad\text{或}\quad(t,9t+2).
$$
置 $\lambda=\log_2 3,\ \beta=1/(1-\lambda/2)$，选 $L_N=\lceil\beta N\rceil+\lceil w_N\rceil$，$w_N/\sqrt N\to\infty$。例如 $w_N=N^{2/3}$。以下只看真实整数末点 $U=T^{L_N}u,\ Z=T^{L_N}z$，$O=\{1,2\}$。定义
$$
 \begin{aligned}
 A_N&=\sqrt N\Pr(\text{$U,Z$ 恰一个在 }O),\\
 R_N&=\sqrt N\Pr(U\ne Z,\ \{U,Z\}\not\subseteq O).
 \end{aligned}
$$
这两个量都可以用每对起点各做 $L_N$ 步算出。$R_N$ 还计入两个不同的主环外末点。在线性时限示例中不用读取 $\mathcal E_n$ 的完整逆像。

## 1　直接上界

令 $p=d(C_1),\ q=1-p$，$W$ 为 (466)，$\ell_*=102225496$。对任意上面给出的时限和任意一对起点，都有绝对常数 $0<c<C<\infty$ 满足
$$
 \boxed{\displaystyle
 c p q\le\liminf_N A_N
     \le\liminf_N R_N\le\limsup_N R_N\le C q .}\tag{507}
$$
特别是每一列都有上界 $O(1)$，并且 $p$ 有绝对正下界。取 $B=\liminf_N A_N$ 或 $\liminf_N R_N$，有
$$
 \boxed{\begin{aligned}
 0\le W&\le 3d_0^2 q^2\le C_* B^2,\\
 \lim_n\mathcal E_n^{\rm off}/n&\le C_* B^2,\qquad
 \lim_n\mathcal E_n^{\rm cyc}/n^2\le C_* B^2/(2\ell_*),\\
 [\text{式 (221) 消失}]&\Longleftrightarrow B=0 .
 \end{aligned}}\tag{508}
$$
这里的 $C_*$ 未作数值估计。第一行用 (466) 和 [T104](../23-Internal/blocks.md)，第二行用 (468)。若 $B=0$，每个非主周期和逃逸分量的正代价都消失，由 T110 即得全部收敛。也可直接用 (287)、(468)。只看二次项系数为零不能代替最后一步。

## 2　未合流的稀有前缀内，不能直接套普通迟到率

取 $\delta>0$ 为绝对小数，$l=\lfloor\delta N\rfloor$。令 $E_j$ 表示到第 $j$ 步仍未平衡合流。斜率要求见 [式 (505)](edge-bound.md)，$E_j$ 只由 $t\bmod 2^j$ 决定，随 $j$ 递减，$\Pr(E_j)\le C/\sqrt{1+j}$。在 $E_l$ 外，$U=Z$，永久标签也相同。为在 $E_l$ 内取得正确的尺度，对任一端 $x=u,z$ 有
$$
 \boxed{\displaystyle
 \Pr(E_l,\ |A_l(x)-l/2|>a\sqrt l)
       \le C e^{-c_2a^2}/\sqrt l\qquad(a\ge1).}\tag{509}
$$
在整个均匀 $N$ 位抽样上，两端各自下一位在已读前缀下公平，因为起点是 $t$ 的奇斜率仿射函数。将头 $l$ 步按端点 $t_i=\lfloor l/2^i\rfloor$ 从后往前分块，最后至零。若总偏差大，则某块 $(t_{i+1},t_i]$ 的中心化计数绝对值超过 $c_3a\sqrt l\,2^{-i/4}$，取 $c_3$ 使这些比例和为 1。只要求先前 $E_{t_{i+1}}$ 成立，再用该单端在剩余位上的二项尾，概率至多
$$
 C\frac{2^{i/2}}{\sqrt l}\exp(-c_4a^2 2^{i/2}).
$$
对 $i$ 相加即得。没有对给定 $E_l$ 后的完整字声称公平。若只用一次全空间尾界，在 $w_N/\sqrt N$ 极慢增长时可能损失所需的 $1/\sqrt N$。

## 3　条件于一条低位字后的剩余时钟

先固定 $a$。在两端都满足 (509) 的典型计数条件时，固定 $t\bmod2^l$。每一端第 $l$ 步的状态是某一模 $3^{A_l(x)+h}$ 类的完整等差列，长度 $2^{N-l}$，其中 $h=0$ 或 $2$ 为初始 3 指数。其上端 $Y$ 满足
$$
 \log_2 Y=N-l+\lambda A_l(x)+O(1),
 \qquad \beta\log_2 Y+l=\beta N+O_a(\sqrt N).
$$
这里起点的第二条臂至多乘 9 再加有界数，真实偏移至多 $C(3/2)^l$，选择 $\delta$ 充分小后一致成立。可从 $[1,Y]$ 中的该余数类取样，例外只来自下端少数点，比例指数小。具体地，最小代表在第 $l$ 步的状态至多 $C3^l$，公差至少 1，而列长 $2^{N-l}$。

用 [式 (390)](progressions.md) 走 $\lfloor(\log_2Y)/4\rfloor$ 步，保留真实末点。余下时钟的事件“在 $L_N$ 时尚未入主环但最终会入”完全由该末点决定，已经入环者不会离开。转为普通均匀整数后，(174) 对这个事件给 $o(1)$，因为剩余预算超过 $\beta\log_2Y$ 的量除以 $\sqrt N$ 趋于无穷。用 (174) 时可将额外裕度截到 $N/4$，先固定低区再增大。于是条件于任意这样的前缀，每端永久不入的概率为 $q+o(1)$，有限迟到的概率为 $o(1)$。这里两个余量在固定 $a$ 后一致。

因此，写 $F=1_{C_1}$，有
$$
 \boxed{\begin{aligned}
 A_N&=\sqrt N\,\Pr(F(u)\ne F(z))+o(1),\\
 0\le R_N-A_N
     &=\sqrt N\,\Pr(U\ne Z,\ U,Z\notin O),\qquad
 \limsup_N R_N\le Cq .
 \end{aligned}}\tag{510}
$$
第一行的错误只可能来自 $E_l$ 内一个最终入环者迟到。第二行的整个 $R_N$ 在 $E_l$ 内至多按两端之一未入的概率收费。乘 $\sqrt N$ 后，两行例外都至多 $C e^{-c_2a^2}+o_a(1)$，最后令 $a\to\infty$。与 (504) 合用得 (507)。

**中间的判据也有效。** 若改计“两个起点从 0 到 $L_N+1$ 的路径没有任何公共点”，所得概率乘 $\sqrt N$ 也夹在永久分歧量和 $R_N$ 之间。不同日期相交也算。永久标签不同必无交。若在 $L_N$ 时两端相同，则已经相交。若两端都已入主环，再走一步就都看到了两个环点，所以也已相交。若要检验窗口 $[0,L_N]$，用 $L_N-1$ 的 $R$ 作上界即可。

**剩余量。** 现在需要把某一种 $A_N$ 或 $R_N$ 在无界多个 $N$ 上压至零。$O(1)$ 的上界已由平衡合流给出。任何进一步的成功都必须在这批概率仅 $O(1/\sqrt N)$ 的未合流前缀内解释终局，不能直接将两端在该事件内的命中概率相乘。
