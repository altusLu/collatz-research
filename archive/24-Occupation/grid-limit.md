# XXIV　T202　任意固定比例的三进制模数给出二次平均消失

[本轮总览](README.md) · [单段传递](grid-transfer.md) · [商的低位](mesh.md) · [还原原前缀](prefix-limit.md)

设 $J=2^M,\ P=3^s/2^d\ge1$，$0\le s,d\le CM$ 为整数，$C$ 固定，$n=\log_2 P$。沿用 [T201](grid-transfer.md) 的 $g(P,b,L;r)$。令 $x$ 在 $1\le x\le\lfloor PJ\rfloor$ 上均匀，记
$$
 \overline f(P,b,L)=\mathbb E f(b+A_L(x),T^L x),\qquad
 \alpha=1-\tfrac12\log_2 3,\quad \beta=1/\alpha .
$$
若 $L\ge\beta n+M^{2/3}$，则有 $c>0$，一致地
$$
 \boxed{\displaystyle
 \|g(P,b,L;\cdot)-\overline f(P,b,L)\|_{L^2[0,1]}
       \ll_C M^{-c}.}\tag{522}
$$
常数与 $0\le f\le1$、$b,L$ 无关。这是**先选一个检验再取二次平均**。不允许先对每一个平移分别取所有检验的上确界。若 $f(a,y)=F(y)$，$F(Tx)=F(x)$，则没有时限要求，可为证明任选足够长的 $L$。

## 1　终段只需平移合流

记 $\mathcal C h=h-\int_0^1 h(r)\,dr$，这是二次平均中的正交投影，范数不超过 1。当 $0\le n\le\sqrt M$，取 $v=\lfloor M^{3/5}\rfloor$，假定 $L\ge v$。对固定 $r,r'\in[0,1]$，对应的两个起点之差只能为 $\lfloor P(r'-r)\rfloor$ 或再加 1。每一候选的平衡合流取决于第一端的低 $v$ 位。对第一端用 [式 (515)](mesh.md)，再对两个候选各用 [式 (246)](../23-Internal/sync.md)，得
$$
 \sup_{r,r'}|g(P,b,L;r)-g(P,b,L;r')|
     \ll_C \sqrt{\frac{1+n}{v}}+2^{-M/64}\ll_C M^{-1/20}.
$$
这里没有给定实际差值后重新声称均匀。成功时计数和末点均相同，故不要求 $f$ 平滑或不变。这一段允许 $P$ 不是整数。

## 2　步长的对数按固定比例下降，商数不变

若 $n>\sqrt M$，用 (520)。对所有支集内的后继
$$
 n'=\log_2(P3^i2^{-l})
     =n-\alpha l+O(l^{0.6}),\qquad l=\lfloor n/8\rfloor .
$$
因此对充分大的 $M$，沿每一条选择路径都有
$$
 n/2\le n'\le(1-\alpha/20)n,\quad
 \sum l_j^{0.6}\ll_C M^{0.6},\qquad
 \sum l_j=\beta(n-n_{\rm end})+O_C(M^{0.6}).\tag{523}
$$
求和在 $n_{\rm end}\le\sqrt M$ 首次成立时停止，也适用于任何中间段。指数 $s,d$ 每次分别增加 $i,l$，沿途始终 $\le C'M$。故 (514)–(520) 中的常数可用固定 $C'$。不需要对无限制增长的指数比作一致断言。

按 $L$ 的假设，到任一中间节点的剩余时钟都至少为 $\beta n_{\rm 当前}+M^{2/3}/2$。因而能在该处用 $L_{\rm 当前}\ge3l$ 的 (520)，终段也保留了 $v$ 步。对 (520) 先作用 $\mathcal C$，再取三角不等式。每次的后继系数都是和为 1 的非负权，故迭代上界只需沿单一路径的最大误差和，**不乘候选总数**。至多 $O_C(\ln M)$ 次，每个 $l\gg\sqrt M$，得到 $\|\mathcal C g\|_2\ll_C M^{-c}$，可减小 $c$。

最后，若 $t$ 在 $1,\ldots,J$ 均匀，$r$ 在 $[0,1]$ 均匀，则 $P(t+r)$ 在 $[P,P(J+1)]$ 连续均匀。取整后与 $[1,\lfloor PJ\rfloor]$ 上整数均匀律的总变差为 $O(1/J)$，所以平均常数可换为 $\overline f$。证得 (522)。

## 3　原始三进制等差列

令 $P=3^s$，$0\le s\le CM$。令
$$
 G_s(u)=\frac1J\sum_{t=0}^{J-1}
  f\big(b+A_L(u+3^s t),T^L(u+3^s t)\big),
 \quad 1\le u\le 3^s.
$$
在每段 $r\in[j/P,(j+1)/P)$，(522) 的列从 $P+j$ 起，步长为 $P$。令 $u=j$（$j=0$ 时取 $u=P$），与上式至多首尾各差一项。于是
$$
 \boxed{\displaystyle
 3^{-s}\sum_{u=1}^{3^s}|G_s(u)-\overline f(3^s,b,L)|^2
     \ll_C M^{-c}.}\tag{524}
$$
可放宽到 $M$ 位商和任意固定倍数 $s/M$，代价是对余数取二次平均。[式 (390)](progressions.md) 在小固定比例处给每一个余数的联合总变差，那里比这里强。反过来，(524) 单独还不够返回真实前缀，因为各末点余数在真实前缀中的重数并不相等。
