# XXIV　T249　用可连续合并的时限筛掉更小起点的公共尾

[本轮总览](README.md) · [固定正源](entrance-law.md) · [截停点](stopped.md) · [保留的算术形状](root-gap.md)

这里的思路与[公开第 178 稿](https://rstation.ai/problems/collatz/papers/178)研究较小起点的公共轨道有关。该稿考察较小源的完整未来。本页对两个时钟都加限制，专门控制替换起点对原二范数的误差。不引用该稿的渐近计数。

## 1　只比较一张有限端点表

取 $g_6=571/10000$，$\alpha=g_6$ 或 $2g_6$。对正整数设
$$
 k(x)=\lceil\log_2 x\rceil,\qquad
 D(x)=k(x)^2+\lfloor256(x^\alpha-1)\rfloor,\qquad z_x=T^{D(x)}x .
$$
$D(1)=0$，$D$ 不减，整数赋值可用幂比较实现。只在 $3\nmid x$ 上比较。若 $y\le x,\ 3\nmid y$，定义 $y\preceq x$ 为
$$
 \boxed{\begin{aligned}
 z_x=T^j z_y\quad&\text{对某 }0\le j\le2(D(x)-D(y))\\
 \Longleftrightarrow\quad
 T^i x=T^t y\quad&\text{对某 }0\le i\le D(x),\quad
             t\ge0,\quad |i-t|\le D(x)-D(y).
 \end{aligned}}\tag{645}
$$
将下行相等的两点一起前移 $D(x)-i$ 步即得上行，反向直接取 $i=D(x)$。定义
$$
 r(x)=\min\{y:y\preceq x\},\qquad \mathcal M_\alpha=\{x:r(x)=x\}.
$$
上行给传递性，两次额外时间相加仍不超过最外两端的预算之差的两倍。因此 $r(r(x))=r(x)$。还有 $z_x$ 在 $\mathcal M_\alpha$ 上单射。若先前某个较小点能删除 $x$，则它自己对应的保留点也能删除 $x$，可按数值从小到大只保留未删点。这一步不能在每次合并后无条件把两只时钟清零。

若 $x\in I_k\setminus B$ 为单位，则在 $i\le l_k$ 步内到达更低档的单位 $y$，有 $D(x)-D(y)\ge2k-1\ge l_k$。取 $t=0$，即 $y\preceq x$。故 $\mathcal M_\alpha\subset B^\times$。求 $r(x)$ 时虽定义上允许全部较小单位，实际只需要比较较小的保留点。1 必保留。

## 2　换源后的平方根误差

设 $\nu_\alpha=r_*w$。对 $D_n(a)=\sum_{i=1}^n U^i a$，有
$$
 \boxed{\begin{aligned}
 {\rm supp}\,\nu_\alpha&=\mathcal M_\alpha,\qquad
 \nu_\alpha(x)\ge c/x\quad(x\in\mathcal M_\alpha),\\
 \nu_\alpha(G)&=d_0 d(G)\quad(G\text{ 不变}),\qquad
 \nu_\alpha((R,\infty))\ll R^{-g_6-\eta},\\
 \|P_n-D_n(\nu_\alpha)\|_2&\ll
 \begin{cases}
 1,&\alpha=g_6,\\
 n^{1/2-\delta},&\alpha=2g_6
 \end{cases}
 \end{aligned}}\tag{646}
$$
其中 $\eta,\delta>0$ 为绝对常数。前两行用 (625)、(635)、(637)、$r(x)\le x$ 和 (621) 的严格余量，取 $0<\eta<\min(\epsilon_0,g_6)/2$。$r(x)$ 与 $x$ 共享实际尾轨道。

**误差证明。** 对每个 $b\in B^\times$，在 (645) 用 $x=b,\ y=r(b)$，可取 $i=D(b),\ t\le2D(b)$。故
$$
 \|D_n(\delta_b)-D_n(\delta_{r(b)})\|_1
 \le C\min(n,D(b)).
$$
若 $n$ 大于两个时刻，去掉两条初段后剩余轨道一致，长度差至多 $D(b)$。若有一个时刻超过 $n$，直接用 $2n$。这对任意短周期有效，不需要说明两条路径最终同步。按 $w$ 求和，因 $D(b)\ll b^\alpha$，代价至多
$$
 C\sum_{k\ge0}2^{-(g_6+\eta)k}\min(n,2^{\alpha k}) .
$$
$\alpha=g_6$ 时有界。$\alpha=2g_6$ 时至多 $C n^{1/2-\eta/(2g_6)}$。一次范数控制二范数，再用 (627) 即得。

## 3　原平方和只沿余下的轨道计算

无须删去任何额外周期，有
$$
 \boxed{\displaystyle
 \left|\sqrt{\mathcal E_n(2^n)/n}
    -\frac{\|1_{\{y\ge3\}}D_n(\nu_{2g_6})\|_2}{\sqrt n}\right|
       \ll n^{-\delta}.}\tag{647}
$$
用 (646) 及 (273) 的指数尾。要使右边的正权也可有限计算，可只对 $b\in B^\times,\ b\le n^{8.8}$，把 $h_{\lceil n^{1/10}\rceil}(b)$ 加到 $r(b)$。由 (623)、(625) 及 $8.8g_6>1/2$，(647) 仍成立，必要时减小 $\delta$。筛选点数不等于计算每个分量权的成本。

这一步使用的实际时间尺度可以高于对数。下页给出每个保留点必须同时满足的模条件和相遇限制。
