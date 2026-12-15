# XXII　T92　完整有符号和的平方和上界

[摘要](README.md) · [核的消项](kernel.md) · [对移动目标的一致界](transport.md) · [平方和极限](limits.md) · [整数复算](checks/energy.py)

令 $S_t(Y)=\sum_{y\le Y,H(y)>t}\kappa(y)$，$P_n(y)=\sum_{T^n x=y}1/x$。定义
$$
 \mathcal E_n=\sum_{y\ge3}P_n(y)^2,\qquad
 \mathcal E_n(M)=\sum_{3\le y\le M}P_n(y)^2.
$$
即把两个起点在同一时刻到达同一末点且末点在主环以外的倒数权重相乘，再求总和，包含自配对。这里用全体正整数，区别于 T77 的原类配对。由 [式 (208)](transport.md)，$\mathcal E_n-\mathcal E_n(M)\le4\cdot9^n/\lfloor M\rfloor$。

## 1　所需上界只测一个有限集

取 $R\ge2$，$1\le n\le t$，令
$$
 I_R=(R/2,3R/2]\cap\mathbb N,\qquad
 A_{n,R}=\{T^j x:x\in I_R,\ 0\le j<n\}\setminus\{1,2\},
 \quad M_{n,R}=(3/2)^n(3R/2+1).
$$
这是从短区间的实际整数生成的有限集合，不指定任何终局。$|A_{n,R}|\le n(R+1)$，所有点不超过 $M_{n,R}$。只用 Q，对任意 $B>0$ 有
$$
 \boxed{\begin{aligned}
 S_t(Y)&\le\frac1n\sum_{y\in A_{n,R}}P_n(y)+\mathcal R\\
 &\le\sqrt{\frac{(R+1)\mathcal E_n(M_{n,R})}{n}}+\mathcal R,\\
 \mathcal R&\ll_B (1+\ln Y)^{-B}+(1+\ln R)^{-B}
                   +\frac{\ln(2nR)}n .
 \end{aligned}}\tag{213}
$$

**证明。** 由 [式 (201)–(202)](kernel.md) 只需控制 $L_R(u_t)$。对每个 $x\in I_R$，若 $H(x)>t$，前 $n$ 个状态全在 $A_{n,R}$，因为第 $j<n$ 步遇 2 会在 $j+1\le n$ 步到 1。故
$$
 u_t(x)\le\frac1n\sum_{j=0}^{n-1}1_{A_{n,R}}(T^j x).
$$
乘非负的 $w_R(x)/x$ 并相加。用 [式 (210)](transport.md) 取 $D=\lceil n(R+1)\rceil$，得第一界。第二界是有限 Cauchy–Schwarz。没有将原来的正负项先逐个取绝对值，也没有把不同轨道的后续位当成独立随机变量。

**取极限的次序。** 若 $\liminf_n\mathcal E_n/n=0$，先选固定大 $R$，再选该列中充分大的一个 $n$，这个 $n$ 对所有 $t\ge n$ 都可用。最后令 $Y$ 充分大。这就会证明所求的完整上极限不超过零。也只需 $\liminf_n\mathcal E_n(2^n)/n=0$，因为固定 $R$ 时最终 $M_{n,R}\le2^n$。不能从 $P_n(y)=O(1)$ 对每个非周期点成立直接得到这个次线性界。

## 2　有限集合上界的首项是精确的

若 $R=R(n)\to\infty$ 且 $\ln R=o(n)$，则
$$
 \boxed{\displaystyle
 \frac1n\sum_{y\in A_{n,R}}P_n(y)\longrightarrow d_0 q .}\tag{214}
$$
对 $x\in I_R$，上述 $n$ 步的占用次数恰为 $\sum_{j=1}^n u_j(x)$，包括起点在环上的情形。由 (210) 只需对 $L_R(u_j)$ 取平均。下界用 $u_\infty$ 和 (202)。对任意固定 $\delta>0$，前 $\delta n$ 项至多贡献 $O(\delta)$。在余段，$u_j-u_\infty$ 的加权均值至多为 $[1,3R/2]$ 内时钟超过 $\delta n$ 且有限的比例乘常数。由 [T80 式 (174)](../21-Clock/renewal.md)，在 $u=\log_2(3R/2)$ 取 $D=w=u,a=1$，有 $\beta u+u<\delta n$，该比例为 $o(1)$。最后令 $\delta\downarrow0$。

更强地，若 $D_n/n\to\infty$ 且 $\ln D_n=o(n)$，则
$$
 \lim_n\frac1n\sup_{\substack{A\subseteq[3,\infty)\cap\mathbb N\\ |A|\le D_n}}
             \sum_{y\in A}P_n(y)=d_0 q .\tag{215}
$$
取 $R=D_n/(2n)$，(214) 给下界。上界用 (210)，任一此类 $A$ 的占用次数都至多为 $\sum_{j=1}^n u_j(x)$，余项一致。故连最重的略多于线性个末点也只有这个首项。还不能令 $q$ 自动为零。

## 3　平方和每一步在哪里增长

以下恒等式无外部输入。展开 (208)，两个不同原像必须为 $2y$ 和 $(2y-1)/3$。在 $y\ge3$ 时写作 $6k+4,2k+1$，$k\ge1$。对角部分刚好漏掉 4，因为主环外一步进入主环的唯一源为 4。因此
$$
 \boxed{\displaystyle
 \mathcal E_{n+1}-\mathcal E_n
 =2\sum_{k\ge1}P_n(2k+1)P_n(6k+4)-P_n(4)^2 .}\tag{216}
$$
这里 $P_n(4)=h_{n+2}$，因首次到 1 恰用两步的点只有 4。第一项的两支都由实际整数原像给出。由 [式 (197)](../21-Clock/trace.md)，在 Q 下所需上界等价于以下不等式。
$$
 \liminf_{N\to\infty}\frac2N\sum_{n<N}\sum_{k\ge1}
 P_n(2k+1)P_n(6k+4)\le (d_0p)^2
 \tag{217}
$$
充分性见 (213)，反向见 [T94–T95](limits.md)。若希望避免未知的 $p$，可把右边换为同一段 $P_n(4)^2$ 的平均并移进下极限。

**新缺口。** 等待证明的是两支相乘后的平均不能超过入口 4 的实际平方流量。仅比较未加权的分支条数、逐点取极限或分别估计奇偶两支的均值，都不能补齐这个不等式。下一页说明其超额如何对应额外周期和逃逸分量。
