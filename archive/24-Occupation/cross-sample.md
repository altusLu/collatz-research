# XXIV　T239　两张访问表的交叉积只需少于平方根条轨道

[本轮总览](README.md) · [正向和](forward-only.md) · [短圈下界](ring-floor.md) · [整数核验](checks/cross.py)

本页的随机性只来自两批**源整数**。所有轨道都由 $T$ 唯一决定。结果给有限样本的二阶矩公式和归一化误差的渐近上界。对所有可能抽样取中位数，还可得到确定性的有限判据，但逐份计算这个中位数并不便宜。

## 1　无偏的交叉计数

取 [式 (615)](ring-floor.md) 中 $n,R$ 的任一组，$A$ 为 $\mathcal E_n/n$ 或 $\mathcal E_n(2^n)/n$。令 $I_R=(R/2,3R/2]\cap\mathbb N$，$R$ 整时 $\#I_R=R$。每次均匀抽一个 $x\in I_R$，写
$$
 b(x)=R\lambda_R(x),\qquad
 h_x(y)=\frac{b(x)}{\sqrt n}\,1_{\{y\ge3\}}
             \sum_{j=0}^{n-1}1_{\{T^j x=y\}}.
$$
由 (199)，$0\le b(x)\le1$。两批各 $m$ 个有放回的独立样本，分别为 $x_i,z_j$。算
$$
 H(x,z)=\langle h_x,h_z\rangle,\qquad
 \widehat Z=\frac1{m^2}\sum_{i,j\le m}H(x_i,z_j),\qquad
 Z=Z_{n,R}=\|\mathbb E h_x\|_2^2=\mathbb E\widehat Z.
$$
可先各做一张总访问表，再逐目标相乘。不必真的枚举 $m^2$ 对。两个独立抽样恰好抽中同一个值时仍要计数。若把一张样本表直接自乘，均值会多出 $(\mathbb E\|h_x\|^2-Z)/m$。

设 $D(x)=\mathbb E_z H(x,z)$。精确有
$$
 \boxed{\displaystyle
 \mathbb E(\widehat Z-Z)^2=
 \frac{\mathbb E H^2-Z^2+2(m-1)(\mathbb E D^2-Z^2)}{m^2}.}\tag{616}
$$
展开平方，四指标中若两端均不共用样本则协方差为零，若只共用一端则为 $\mathbb E D^2-Z^2$，两端都共用时为 $\mathbb E H^2-Z^2$。这也说明把 $m^2$ 对都按独立试验计会低估误差。

## 2　短圈自己支付大单项

令
$$
 K=\begin{cases}
 n^{10/21},&\text{所有层，取 }R=\lceil n^{8.34}\rceil,\\
 v,& n=v^3,\quad R=\lceil n^{5.84}\rceil \text{，取 (615) 的分母}.
 \end{cases}
$$
则
$$
 \boxed{\begin{aligned}
 \max_x\|h_x\|^2&\ll K^2(1+A),\\
 \frac{\mathbb E|\widehat Z-A|^2}{(1+A)^2}
 &\ll e^{-c\ln^2(2+\ln n)}+\frac K m+\frac{K^2}{m^2}.
 \end{aligned}}\tag{617}
$$
**证明。** 这里的分割长度与 (615) 用来选 $R$ 的 $L$ 不同。全层取 $L'=n^{1/21}$，子列取 $L'=v/2$。在前 $n$ 个时刻不重复主环外点，或只遇到 $\ell>L'$ 的主环外周期时，用最大访问次数乘总访问次数，$\|h_x\|^2\le1+n/L'\ll K^2$。若遇到 $\ell\le L'$ 的主环外周期，$1+n/\ell$ 可能大得多。但 [式 (613)](ring-floor.md) 在该环每点给一致下界，因而
$$
 \frac{\mathcal E_n}n\gg \frac n\ell\Delta_O^2,\qquad
 \Delta_O\gg 1/K .
$$
后一步分别用 (434) 的十次幂下界及 (615) 的整数间距。由 [T111](interval.md)，$1+\mathcal E_n/n\ll1+A$，故 $\|h_x\|^2\le1+n/\ell\ll K^2(1+A)$。若入主环，所有主环外点只访问一次。第一式证毕。

现在 $0\le H\ll K^2(1+A)$，而 $\mathbb E H=Z\ll1+A$ 由 (615)。所以 $\mathbb E H^2\ll K^2(1+A)^2$。同样 $0\le D(x)\le\|h_x\|\sqrt Z\ll K(1+A)$，$\mathbb E D^2\ll K(1+A)^2$。代入 (616)，再加 $(Z-A)^2$ 即得。

## 3　可复核的含义和限制

取 $m=\lceil K\ln^2(2+n)\rceil$。全层只取 $O(n^{10/21}\ln^2 n)$ 条轨道，子列只取 $O(n^{1/3}\ln^2 n)$ 条轨道。每条仍须走至多 $n$ 步，整数位长、表大小及精确权重的成本另计。对每个 $\epsilon>0$，$\Pr(|\widehat Z-A|>\epsilon(1+A))\to0$。

令 $M_n$ 是全部 $R^{2m}$ 个等可能的样本表对所得 $\widehat Z$ 的任一中位数。均方界两侧各用一次切比雪夫不等式即得
$$
 \boxed{\displaystyle
 \frac{|M_n-A|}{1+A}\ll 1/\ln(2+n),\qquad
 [\text{式 (221) 消失}]\ \Longleftrightarrow\
 \liminf_{v\to\infty} M_{v^3}=0.}\tag{618}
$$
反向用式 (221) 的下极限判据。正向用同式的全序列结论。这里以 $v$ 表示合格的约分分母。单次实验不等于中位数，更不能从某个输入规模抽样未见异常推出渐近消失。常数并未数值化。
