# XXIV　T203　原始完整前缀的联合检验只需保留奇步数

[本轮总览](README.md) · [二次平均](grid-limit.md) · [原始余数与重数](fibres.md) · [联合混合](../23-Internal/mixing.md) · [分量化](prefix-labels.md)

取原始样本 $x$ 在 $[1,2^N]$ 均匀，$0\le k\le (1-\epsilon)N$，$\epsilon>0$ 固定，$M=N-k$。用 $c=1,\ldots,2^k$ 表示同一完整奇偶前缀的最小正代表。记
$$
 a=A_k(c),\quad u=T^k c,\quad
 x=c+2^k t,\quad 0\le t<2^M,\quad
 T^k x=u+3^a t,\qquad 1\le u\le3^a .
$$
令 $Z_a$ 在 $[1,2^M3^a]$ 的正整数上均匀。取 $0\le f\le1$，定义
$$
 \begin{aligned}
 H_c&=\mathbb E[f(A_{k+L}(x),T^{k+L}x)\mid c],\\
 H_a^*&=\mathbb E f(a+A_L(Z_a),T^L Z_a).
 \end{aligned}
$$
记 $\lambda=\log_2 3,\ \beta=(1-\lambda/2)^{-1}$。存在 $\gamma>0$，当
$L\ge(\beta-1)k+2N^{2/3}$ 时有
$$
 \boxed{\displaystyle
 2^{-k}\sum_{c=1}^{2^k}|H_c-H_{A_k(c)}^*|^2
          \ll_\epsilon N^{-\gamma}.}\tag{525}
$$
$L$ 只指前缀结束后再走的步数。$f$ 允许依赖 $N,k,L$，甚至可以为每个 $a$ 分别预先给出一个 $f_a$。这不是对每个 $c$ 的总变差估计。若只问不变标签，任选足够大的 $L$ 都给同一个类均值。

## 1　小范围平移可直接吸收

沿用 [式 (524)](grid-limit.md) 的 $G_a$，令其中 $b=a,\ s=a$，则 $H_c=G_a(u)$，$H_a^*$ 为全部余数 $G_a$ 的均值。对 $v=\lfloor M^{3/5}\rfloor$，因步长 $3^a$ 为奇数，$t$ 的完整 $M$ 位保证第一端模 $2^v$ 精确均匀。于是 [式 (246)](../23-Internal/sync.md) 给
$$
 |G_a(u)-G_a(u')|
 \le C_1\sqrt{(1+\ln(2+|u-u'|))/v}.\tag{526}
$$
合流的两坐标都相同，$v\le L$ 足够。若 $k\le\sqrt N$，直接取 $|u-u'|\le 3^k$，右端为 $O_\epsilon(N^{-1/20})$，得 (525)。

## 2　在真实前缀重数下平均

以下 $k>\sqrt N$。由完整字的二项计数，除 $O(\exp(-c_0 N^{1/10}))$ 的概率外，
$$
 a\ge k/4,\qquad |a-k/2|\le N^{3/5}.
$$
对这些 $a$ 有 $a\ll_\epsilon M$ 且
$$
 \beta\lambda a+M^{2/3}
 \le (\beta-1)k+\beta\lambda N^{3/5}+N^{2/3}
 \le L
$$
对充分大的 $N$ 成立。于是 (524) 可对每个这样的 $a$ 使用，得到的是 $u=1,\ldots,3^a$ **等权**的平方平均。实际前缀的重数 $m_{k,a}(u)$ 不等，不能直接代入。

令 $h=\lfloor k^{1/3}\rfloor$。由 [式 (168)](../21-Clock/renewal.md) 对长度 $k$ 的完整字，$(a,u\bmod3^a)$ 在每个 $a\ge1$ 的**联合质量**是几何字 $(D_a,B_a\bmod3^a)$ 乘 $2^{D_a-k}1_{\{D_a\le k\}}$ 后投影。由 [式 (241)](../23-Internal/mixing.md) 可以保留 $a$ 和 $u\bmod3^h$，再把其余高位均匀补齐。对上述 $a$，这一步的总误差至多
$$
 C_2 k\exp[-c_1\ln^2(h+1)] .
$$
量词是对全部 $a$ 求和，不除以某个给定 $a$ 或余数的概率。

在每一段长 $3^h$ 的正整数中，指定低 $h$ 位恰好选出一点。将选中点与同一段中均匀的点比较，平移至多 $3^h$。由 (526) 两个 $G_a$ 的差为 $O_\epsilon(N^{-2/15})$，故与 $H_a^*$ 之差的平方最多改变该界的两倍。于是均匀补齐的分布可以换成所有 $u$ 等权，再用 (524)。例外、混合及平移代价均为负幂量级，证得 (525)。

## 3　与原来短前缀结论的区别

[式 (392)](progressions.md) 对很短的前缀给每一类的总变差上界。(525) 允许任意 $k/N$ 一致远离 1，特别包括
$$
 N=i-1,\qquad k=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor.
$$
在这个精确抽样下，原总时钟 $5i$、中心时钟 $\lfloor\beta i\rfloor$ 都满足要求。两式在长前缀上不可互换。若 $f$ 测的是时钟事件，$a$ 带来的尺度偏移一般仍有影响。下一页只在分量标签上去掉该偏移。
