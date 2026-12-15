# XXI　T78–T80　把联合混合用于整数时钟

[本轮摘要](README.md) · [XIII 的 Q 和反读式 (3)](../13-Branching/transfer.md) · [算术和](constant.md) · [同类差](third.md)

本页只在 [Q 第 5 稿 v3 式 (1)](https://rstation.ai/problems/collatz/papers/5) 下推导。Q 控制独立几何字的总除法次数和三进制偏移的联合分布。这里只把它用在可以穷举的完整二进制字上。有关自然密度的既有工作还可参阅 [Petojević、Tamura 对 Leen 结果的说明](https://arxiv.org/html/2611.39424v1)。下文给出本库所需的推导，包括带奇步计数的版本及对上下限一致的积分余项。

取正号快捷映射 $T$，偶数折半，奇数取 $(3x+1)/2$。记 $A_t(x)$ 为前 $t$ 个输入中的奇数个数，$H(x)$ 为首次到 1 的快捷步数，允许无穷。置
$$
 \lambda=\log_2 3,\quad g=2-\lambda,\quad \alpha=g/2,\quad
 \beta=1/\alpha,\quad d_0=\alpha\ln 2,\qquad
 X_u\sim {\rm Unif}\{1,\ldots,\lfloor2^u\rfloor\},\quad u\ge0 .
$$
不同尺度的随机变量只规定边缘。总变差用半个 $\ell^1$ 距离。$O_A$ 对每个固定 $A>0$ 成立，常数允许依赖于 Q。

## T78　先走一段，再替换第一步

令 $t=\lfloor u/4\rfloor$，在右边先抽独立公平位 $e$，再按相应尺度抽整数。则
$$
 \boxed{\displaystyle
 d_{\rm TV}\left(
 \mathcal L(A_{t+1}(X_u),T^{t+1}X_u),
 \mathcal L(e+A_t(X_{u-1+\lambda e}),T^t X_{u-1+\lambda e})
 \right)\ll_A u^{-A}.}\tag{167}
$$
左边不额外标出第一位。直接替换第一步的整数末点分布会因奇分支只占一个模 3 类而失败。

### 带奇数步数的末点分布

一般取 $\delta u\le l\le(1-\delta)u$，$\delta>0$ 固定。先选均匀的 $l$ 位奇偶字，令 $c\in[1,2^l]$ 为对应代表元，$a=A_l(c)$，$R=T^l c$。给定字，实际输入写成 $2^l q+c$，末点为 $3^a q+R$。舍去不完整二进制块的总变差为 $O(2^{l-u})$。有 $1\le R\le2\cdot 3^a$，因为仿射常数除以 $3^a$ 后至多为 $\sum_{b=1}^a3^{-b}$。因此可以用区间
$$
 [1,\,2^{u-l}3^a]\cap(R+3^a\mathbb Z)
$$
上的均匀点替代末点，误差仍是 $O(2^{l-u})$。这里实数上限取整只改变常数个点。

取 $u^\xi\ll m\le l/4$，$\xi>0$ 固定。以下简化的误差为 $O_{\delta,\xi,A}(u^{-A})$。保留 $a$，把上式的公差与余数模数都换成 $3^m$。若 $a<m$，可任意处理这个指数小的例外。

**理由。** 沿用 [Q 的定义](../13-Branching/transfer.md)，$D_h$ 为前 $h$ 个独立几何数之和，每个数取 $j\ge1$ 的概率为 $2^{-j}$，$B_a=\sum_{h=1}^a3^{h-1}2^{-D_h}\bmod3^a$。反读给每个 $a\ge1$ 的**联合质量**
$$
 \Pr(A_l=a,\ R\bmod3^a\in F)
 =\mathbb E\!\left[2^{D_a-l}1_{\{D_a\le l\}}1_{\{B_a\in F\}}\right].\tag{168}
$$
右端乘子至多 1，包含 $D_a<l$。Q 保留 $D_a$，故把 $B_a$ 换成固定其低 $m$ 位后的均匀提升，各 $a\ge m$ 累计 $\ell^1$ 损失至多 $C_B l m^{-B}$，可任取大 $B$。小 $a$ 直接用完整字的二项尾。每个提升类在实区间内有 $2^{u-l}+O(1)$ 个点，将等权提升改成按点数混合的损失为 $O(2^{l-u})$。得到所述简化。没有对单个极小概率的余数除以其质量。

对 (167) 两端分别取 $l=t+1,t$，同用 $m=\lfloor t/8\rfloor$。将右边的 $e$ 与 $t$ 位字拼接成左边的字。总奇数步数相同，实上界也相同。只要后 $t$ 位含至少 $m$ 个 1，模 $3^m$ 的末点只由这段后缀决定。简化后的两个数列此时完全相同。漏掉的二项尾指数小，得 (167)。

### 可以检验哪些函数

除概率 $O(2^{-u/4})$ 外，输入大于 $2^{3u/4}$，在这段内各状态至少为 $2^{u/2-O(1)}$，右端同理。故首次命中之前的时钟可以接回。对无穷规定 $1+\infty=\infty$，得到
$$
 d_{\rm TV}\left(\mathcal L(H(X_u)),
     \mathcal L(1+H(X_{u-1+\lambda e}))\right)\ll_A u^{-A} .\tag{169}
$$
式 (167) 还可用来接回尚需经过的奇步数，见[式 (175)](constant.md)。前缀之外的真实时钟在两边都是各自整数末点的确定函数。

## T79　不变标签的密度和有界的积分误差

任取 $0\le F\le1$ 满足 $F(Tx)=F(x)$，写 $\phi(u)=\mathbb EF(X_u)$。由 (167) 有
$$
 r(u)=\phi(u)-\tfrac12\{\phi(u-1)+\phi(u+\lambda-1)\}=O_A(u^{-A}) .
$$
定义两个方向的带符号积分
$$
 L(u)=\tfrac12\left\{\int_{u-1}^{u}\phi(v)\,dv-
                 \int_u^{u+\lambda-1}\phi(v)\,dv\right\}.
 \tag{170}
$$
它局部绝对连续，几乎处处 $L'=r$。故存在常数 $p_F$ 使 $L(u)=\alpha p_F+O_A(u^{-A})$。从 1 积分到 $D$，交换积分后仅有两个定长端区，得到
$$
 \boxed{\displaystyle
 \int_0^D\phi(v)\,dv=p_F D+O(1),\qquad
 \sum_{\substack{v\le2^D\\v\ {\rm 奇}}}\frac{F(v)}v
       =\frac{\ln2}{2}p_F D+O(1).}\tag{171}
$$
因此 $0\le p_F\le1$。第一式的余项对 $D\ge0$ 及 $F$ 一致，任意两个端点相减仍只有 $O(1)$。

第二式用到一个通用换算。对 $|b|\le1$，将平均的分母 $\lfloor2^u\rfloor$ 换成 $2^u$ 的积分误差为 $O(1)$，再对各个整数先积分可得
$$
 \int_0^D\mathbb E b(X_u)\,du
 =\frac1{\ln 2}\sum_{x\le2^D}\frac{b(x)}x+O(1).
$$
若 $b(2x)=b(x)$，再按奇部分组，和为奇数倒数加权和的两倍加 $O(1)$。每个奇部缺失的几何尾贡献 $O(2^{-D})$。这一步也适用于随预算改变的 $b$。

**点态密度。** 在 $u$ 与 $u+\lambda$ 处各迭代更新式 $j=\lfloor u/2\rfloor$ 次。所有中间高度至少 $u/2$，可取更大次幂吸收累计误差。得到
$$
 \phi(u)=\mathbb E\phi(u-j+\lambda B)+O_A(u^{-A}),
 \qquad B\sim{\rm Bin}(j,1/2).
$$
二项分布与平移一格的总变差等于最大点质量 $O(u^{-1/2})$，故 $\lambda$ 平移的差为 $O(u^{-1/2})$。代回更新式，1 平移也有同阶界。

给定整数 $h\ge2$，抽屉原理给 $1\le q\le h$，$0<\|q\lambda\|\le1/h$。由 $3^q$ 与最近指数的 2 幂相差至少 1，$\|q\lambda\|\gg3^{-h}$。所以 $[-1,1]$ 中任一位移可由 $a+b\lambda$ 逼近至 $1/h$，$a,b$ 为整数且 $|a|+|b|\ll h3^h$。均匀区间变长给 $|\phi(v+\epsilon)-\phi(v)|\ll|\epsilon|+2^{-v}$（$|\epsilon|\le1$）。取 $h=\lfloor(\ln u)/(4\ln 3)\rfloor$，所有移位仍在 $u+O(h3^h)$ 内。由 (170) 得
$$
 \phi(u)=p_F+O(1/\ln u).\tag{172}
$$
下文以 $C=\{x:H(x)<\infty\}$，$F=1_C$，$p=p_F$。$p$ 是主分量自然密度。式 (171) 对积分的控制比直接积分 (172) 强。

## T80　有限迟到的双截断

让 $U_j=u-j+\lambda B_j$，其中 $B_j$ 为辅助独立公平位至第 $j$ 步的和。它只用来迭代 (169) 的平均算子。取 $u\ge L\ge L_0$，$\tau=\inf\{j:U_j\le L\}$，则 $L-1\le U_\tau\le L$。每步平均下降 $\alpha>0$，$\tau$ 几乎处处有限。
$$
 d_{\rm TV}\left(\mathcal L(H(X_u)),
     \mathcal L(\tau+H(X_{U_\tau}))\right)\ll_A L^{-A} .\tag{173}
$$
右边到达后按该高度重新抽整数。对任一时钟事件含无穷点，逐步套用 (169) 到 $\tau\wedge n$，误差由 $\mathbb E\sum_{j<\tau}C_B U_j^{-B}$ 控制。任一单位高度带在首次访问之后再过 $l$ 步仍落在其中的概率至多 $\Pr(-l+\lambda B_l\ge-1)$，随 $l$ 指数衰减。各带期望访问数一致有界，求和取 $B>A+1$ 即可。再令 $n\to\infty$。

若 $L\le u\le D$，$1\ll w\le D$，$a>0$ 固定，写 $\rho_L(t)=\Pr(t<H(X_L)<\infty)$。则
$$
 \boxed{\displaystyle
 \Pr(\beta u+aw<H(X_u)<\infty)
 \ll_{A,a} L^{-A}+\rho_L(aw/2)+\exp(-c_a w^2/D).}\tag{174}
$$
事实上 $\tau>\lfloor\beta u+aw/2\rfloor$ 要求该时刻 $U_j>L$，对二项和用 Hoeffding 界即得指数项。其余路径只需支配终端区间 $[1,\lfloor2^{U_\tau}\rfloor]$ 上的有限迟到者，该均匀律至多是 $X_L$ 律的三倍。取固定 $L$ 先令 $w/\sqrt D\to\infty$，有限集合中的有限时钟终会全部被覆盖。再令 $L\to\infty$ 得消失。此结论未给 $\rho_L$ 随 $L$ 的有效一致速率，亦未把未到达者归入有限迟到。
