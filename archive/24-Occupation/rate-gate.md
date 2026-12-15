# XXIV　T257　改按下降速率截停，控制到达前的每一个位置

[本轮总览](README.md) · [按档截停](stopped.md) · [旧权重的放大](entrance-spikes.md) · [新权重的一致界](rate-weight.md) · [倒数上界](rate-sum.md)

[式 (659)](entrance-spikes.md) 排除了旧入口权的统一倒数上界。长逆链虽停留在几乎相同的高度，却可以换档。本页改动入口集合，要求每个未截停点必须按一个固定的最小速率完成一段下降。旧的 $B,w$ 及其结论保留。

取 $m(x)=\lceil\log_2 x\rceil$，$l_m=m+\lfloor m/5\rfloor$，固定
$$
 \mu=1/65536\quad\text{或}\quad 1/128,\qquad
 g(\mu)=\begin{cases}0.0571&(\mu=1/65536),\\0.046&(\mu=1/128).\end{cases}
$$
令
$$
 B_\mu=\{x\ge1:T^j x>2^{-\mu j}x\quad(1\le j\le l_{m(x)})\},
 \qquad B_\mu^\times=B_\mu\cap\{3\nmid x\}.
$$
包括 1，偶数全部不在内。整数检验可用 $(T^j x)^{1/\mu}2^j>x^{1/\mu}$。记 $\tau_\mu$ 为首次到 $B_\mu$ 的时间，$\psi_\mu$ 为落点。以下估计对这两种参数都成立。

## 1　完成一段以前不能先截停

有
$$
 \boxed{\begin{gathered}
 \tau_\mu(x)\le\mu^{-1}\log_2 x,\qquad
 b=\psi_\mu(x)\ \Longrightarrow\
 T^{\tau_\mu(x)-j}x\ge 2^{\mu j}b\quad(0\le j\le\tau_\mu(x)).
 \end{gathered}}\tag{662}
$$

若 $x\notin B_\mu$，取首个 $t\le l_{m(x)}$ 使 $T^t x\le 2^{-\mu t}x$。对 $0<i<t$，令 $u=T^i x$，则
$T^{t-i}u<2^{-\mu(t-i)}u$。还须验证 $l_{m(u)}\ge t-i$。当 $i=1$ 时，首步必为奇步，$u>x$。当 $i\ge2$ 时，$m(u)\ge m(x)-\lceil\mu i\rceil$，$l_m$ 每档至多增 2，且 $2\lceil\mu i\rceil\le i$。所以 $u$ 也不在 $B_\mu$。由此可把各段接起来直到首次截停，段末正整数严格下降，故必停。相乘得 $b\le 2^{-\mu\tau_\mu(x)}x$，在每个中间点重新用此式得 (662)。仅有从最初点到末点的净下降不足以推出第二项。

## 2　与区间位置无关的稀疏计数

存在 $\epsilon_\mu>0$，对任一实区间 $I$ 有
$$
 \boxed{\displaystyle
 \#(B_\mu\cap I)\ll_\mu (1+|I|)^{1-g(\mu)-\epsilon_\mu}.}\tag{663}
$$
证明可先取 $I$ 长度至多 $2^s$ 且只数 $x>2^{s-1}$。此时可读前 $l_s$ 步，且 $T^j x>2^{s-1-\mu l_s}$。真实乘积的对数修正至多 $O(l_s 2^{-s+\mu l_s})$，故 $\lambda A_j(x)-j\ge-\mu l_s-1$，$\lambda=\log_2 3$。若只读前 $s$ 步，右边可改为 $-\mu s-1$。

取 $p=5/8,\ \alpha=1/\lambda$，$h$ 如 [式 (589)](six-blocks.md)。对 $\mu=1/128$，只读前 $s$ 步，完整奇偶字在该区间至多各出现一次。用字权 $p^{A_s}(1-p)^{s-A_s}$，得到数量至多 $O(2^{(h+c_1\mu)s})$，其中
$c_1=\log_3(5/3)<1/2$。因 $h<0.95007$，$h+(1/2)/128<0.954$，得所需严格余量。这个版本的计数不需要 [X](two-primes.md)。

对 $\mu=1/65536$ 取 $k=\lfloor s/5\rfloor$，读满 $l_s$ 步。不可在 (587) 里直接把固定比例的损失写成 $o(s)$。按 [T233 第 2 节](relative-columns.md) 的方法，在 (588) 之后取 $k'=k-\lceil\mu l_s+1\rceil$。两个幂均在 $[2^{k'},2^{30k'}]$ 内，(263) 对每个固定的间距节省参数仍可用。每个记录的 $D'$ 候选数至多 $2^{\mu l_s+o(s)}$，六次方再取六次根的总损失不超过该因子。最后转换字权再付 $2^{c_1\mu l_s+O(1)}$。故可用的节省严格超过
$$
 1-0.95007+\frac{0.9861-0.95007}{5}
       -\frac{9}{5\cdot65536}>0.0571 .
$$
两种版本都允许固定较小的正余量。先按各档求和控制 $[1,2^{s-1}]$，再取 $s=\lceil\log_2(1+|I|)\rceil$ 处理剩余部分，即得 (663)。单点直接处理。小参数版本的门槛沿用 X 的非有效性。

## 3　直接继承的结论

以 $B_\mu$ 代替 $B$，令
$$
 V_\mu f=U(1_{B_\mu^c} f),\quad
 Q_{\mu,n}=V_\mu^n v,\quad h_{\mu,n}=1_{B_\mu}Q_{\mu,n},
 \qquad w_\mu=\lim_n h_{\mu,n},\qquad v(x)=1/x .
$$
由 (662)、(663)，[T242](stopped.md) 的 (622)–(624) 和 [T243](entrance-law.md) 的换序、分解逐项成立。具体地，档号 $m$ 的源只存在 $O_\mu(m+1)$ 个截停前时刻，提前经过 $B_\mu$ 的误差由 (663) 得 $2^{-g(\mu)m+O(\sqrt m)}$，截停点 $b$ 前移到 $Tb$ 时只用一步增长界。故对一切不变集 $G$，
$$
 \boxed{\begin{aligned}
 w_\mu(G)&=d_0 d(G),\qquad d_0=\tfrac12\ln(4/3),\\
 P_n &=Q_{\mu,n}+\sum_{i=0}^{n-1}U^{n-i}h_{\mu,i},\\
 \sup_n\left\|P_n-\sum_{j=1}^nU^j w_\mu\right\|_2&<\infty .
 \end{aligned}}\tag{664}
$$
沿用 (623) 的一次和估计需指定稀疏目标，不能推广到全部正整数。

下一页证明比逐点存在更强的事实。新权重可在所有入口上**同时按相对误差**由有限层逼近。
