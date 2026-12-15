# XXIV　T453　按距 1 的剩余时间分层，用相邻层的总权控制尖峰

[总览](README.md) · [三进制平均](harmonic-mean.md) · [最大到达时限](clock48.md) · [有效的起点区间](height-calendar.md) · [合并各段](span-bound.md)

$H(x)$ 是首次到 1 的快捷步数，允许无穷。记 $h_s=\sum_{H(x)=s}1/x$。对 $s\ge2$，
$$
 \boxed{\begin{aligned}
 \sum_{H(y)=s}P_i(y)&=h_{s+i},\\
 \sum_{2\le H(y)\le h}P_n(y)^2
     &\le D_n(h)^2,\qquad
 D_n(h)=\left(\sum_{j=2}^h h_{n+j}^2\right)^{1/2}.
 \end{aligned}}\tag{1193}
$$
因为左边各层中的 $y$ 不属于 $\{1,2\}$，到达前不可能先走过主环。余时不同的两层完全不交。这里只处理有限余时的首段，余时更大或无穷的末点在 (1203) 中一起计入。

## 1　在单层上用柯西不等式

取 $K>d\ge1$，$R$ 满足 $3^d\le R$ 且 $H(x)\le H_*$ 对 $x\le R$ 成立。设 $s>H_*$，故该层所有 $y>R$。置
$$
 c_d=(1-(3/2)^d/R)^{-1},\qquad
 b_s=\sum_{H(y)=s}\frac{\mathscr H_d(y)^2}{yW_K(y)} .
$$
则
$$
 \boxed{\displaystyle
 h_{s+d}^2\le c_d^2\, b_s\sum_{i=0}^{K-1}h_{s+i}.}\tag{1194}
$$
给定 $i$ 步逆字，写 $y=Ax+B$，$A=3^a/2^i$。在正整数上，$\mathscr H_i(y)$ 是该末点所有合法字的 $A$ 之和。因 $B\ge0$，$1/x\ge A/y$。当 $i=d$ 时有 $B\le(3/2)^d-1$，从而 $1/x\le c_d A/y$。使用 (1193) 可得
$$
 h_{s+d}\le c_d\sum_{H(y)=s}\mathscr H_d(y)/y,\qquad
 \sum_{H(y)=s}W_K(y)/y\le\sum_{i<K}h_{s+i}.
$$
将第一式平方并在两个因子之间分配 $W_K(y)$，即得 (1194)。分母取完整窗口是为了容纳真实的尖峰，不需要每层 $h_s$ 接近均值。

## 2　两次换序都只计窗口长度

取整数 $N\ge A_0\ge H_*+d+1$，$2\le h\le H_*$。置 $T_*=N+H_*+K+d+2$。若
$\sum_{s\le T_*}h_s\le S$，$\sum_{H_*<s\le T_*}b_s\le B$，则
$$
 \boxed{\displaystyle
 \sum_{n=A_0}^N D_n(h)\le c_d
        \sqrt{(h+K-2)(h-1)\,S B}.}\tag{1195}
$$
对 $s=n+j-d,\ 2\le j\le h$ 用 (1194)，每个 $s$ 中的 $K$ 层总权由从 $n+2-d$ 至 $n+h-d+K-1$ 的同一段总权支配。取平方根后对 $n$ 用柯西。每个 $h_s$ 至多用 $h+K-2$ 次，每个 $b_s$ 至多用 $h-1$ 次。这是对**范数之和**的上界，不能读成对每个 $n$ 的上界。

## 3　把完整周期转回正整数的代价

假设 $Z=2^M>3^K$，且 $H(y)\le T_*,\ y\ge Z$ 的倒数和不超过 $\delta\le2^{-d}$。则可取
$$
 S=2+M\ln2,\qquad B=3+K\ln3+U_{d,K}M\ln2.
$$
第一项只用调和级数。对第二项，若非负周期函数 $f$ 周期为 $p$、均值 $\bar f$，则
$\sum_{a<y\le b} f(y)/y\le\bar f(\ln(b/a)+p/a)$。因为任一初段的部分和至多为长度加 $p$ 再乘均值，分部求和即可。$R<y\le3^K$ 用 $\mathscr H_d^2/W_K\le\mathscr H_d$，周期 $3^d\le R$、均值 1。$3^K<y<Z$ 用 (1190)，周期整除 $3^K$，均值不超过 1。$y\ge Z$ 只用 $\mathscr H_d\le2^d$ 与 $\delta$。若 $R\ge3^K$ 则第一段为空，第二段仍可从 $3^K$ 起算。

这一过渡先把所有可能的 $y$ 一起上界，才使用正整数中的完整周期。没有对给定 $H(y)=s$ 的稀疏集合套用余数均值。
