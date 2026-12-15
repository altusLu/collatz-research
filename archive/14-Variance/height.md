# XIV　T30　临界时刻的平均对数高度

[模 4 上界](mod4.md) · [本轮总览](README.md) · [XI 的耦合](../11-Foundations/conditional.md)

**结论。** 沿用 $\lambda=\log_2 3,\ \beta=2/(2-\lambda)$。采用 S，对符号 $\sigma=\pm1$ 和区间 $1\le x\le2^{i-1}$ 分别有
$$
 \mathbb E\log_2 T_\sigma^{\lfloor\beta i\rfloor}x=o(i).
$$
这里是**实际轨道**在固定时刻的高度。到 1 之后继续迭代。既没有在到 1 时停止，也没有假设所有轨道都到 1。正号的典型高度另可与 [Inselmann 定理 1.1](https://arxiv.org/abs/2402.03276) 比较。以下只从 S 和本库的选时构造推导，对两个符号使用同一组参数。

## 1　耦合后要比较状态

[第 XI 轮](../11-Foundations/conditional.md)记载了首次时钟的匹配。两条轨道的时钟相同，特别是同为无穷时，不能据此推出状态相同。本节重走合流那一步，专门保留**共同状态**。

设 $X$ 均匀于 $[1,2^n]$，$m=\lfloor0.89 n\rfloor,\ \Delta=n-m$，$p=\lfloor n/10\rfloor$。对每个固定 $\epsilon>0$，可以一起构造 $Y\in[1,2^m]$ 和整数 $j$，使

- 对任意集合 $E$，$\Pr(Y\in E)\le C_\epsilon |E|2^{-m}$。
- 除去概率 $\epsilon+o_\epsilon(1)$，$j=\beta\Delta+O_\epsilon(\sqrt n)$，且 $T_\sigma^{j+p}X=T_\sigma^pY$。

**选时。** 取常数 $H$ 大、$\eta>0$ 小，独立均匀抽 $r\in\{0,\ldots,\lceil\eta\sqrt n\rceil-1\}$。在整数窗 $|v-\Delta/(2-\lambda)|\le10H\sqrt n$ 内取首个满足
$$
 j=j(v)=\Delta+\lceil\lambda v\rceil,\qquad v-A_{j(v)}(X)=r
$$
的 $v$，$A_j$ 为前 $j$ 步的奇输入数。命中时取 $Y=\lceil3^v X/2^j\rceil$，未命中时另抽均匀 $Y$。因 $3^v2^{-j}\le2^{-\Delta}$，无须重抽越界点。相邻 $v$ 使 $j$ 增 1 或 2，左端每次变化绝对值至多 1。窗口两个端点的均值分别是 $\pm5(2-\lambda)H\sqrt n+O(1)$，方差为 $O(n)$。奇偶字双射和 Chebyshev 给漏选概率 $O(H^{-2})$。每个固定 $v,Y$ 有至多 $2^{\Delta+1}$ 个可能 $X$，每个只对应一个 $r$。求和再除以抽取 $r$ 的个数，得到所需的逐点支配，常数 $1+O(H/\eta)$。

**合流。** 首次选中只看前 $j$ 位。给定这些位和 $r$ 后，写 $X=2^j u+a,\ 1\le a\le2^j$，$u$ 在 $0,\ldots,2^{n-j}-1$ 仍均匀，$n-j\sim0.47 n$。设
$$
 Z=T_\sigma^j X=3^{v-r}X/2^j+\sigma C_j,\qquad C_j\ge0.
$$
$Z$ 是 $u$ 的正奇公差数列。$Y-3^rZ$ 是固定整数，绝对值至多 $1+3^r C_j$。

此处只需 [S 的平移上界，命题 12.13 与推论 12.15](https://arxiv.org/html/2611.39424v1)。在长度 $2^{n-j}$ 的奇公差数列上，前 $p$ 位等频，位移 $d$ 的两条轨道在第 $p$ 步状态不同的概率至多
$$
 C\min(1,(1+\log(2+|d|))/\sqrt p).
$$
原估计中的平方项在一次项小于 1 时可被一次项吸收，其余用平凡界。平衡合流在前 $p$ 位上的可判定性见 [VIII](../08-Coalescence/two-scales.md)。负号用相同的平衡事件反射。

比较 $W$ 和 $3W$ 时，奇 $W$ 有 $T_\sigma W=T_\sigma(3W+\sigma)$，偶 $W$ 则有 $T_\sigma(W+1)=T_\sigma(3W+3+\sigma)$。分别在完整奇公差数列上控制位移 $1,\sigma,3+\sigma$ 再取并集，得到第 $p$ 步状态失配概率 $O(1/\sqrt n)$。依次取 $W=Z,3Z,\ldots,3^{r-1}Z$，再作最后一次平移到 $Y$，条件失败率
$$
 \ll (1+r+\log(2+C_j))/\sqrt n .
$$
固定 $j$ 下 $C_j$ 服从 [C04](../11-Foundations/core.md) 的非负仿射递推，$\sup_j\mathbb E\sqrt{C_j}<\infty$。不能直接把这个均值当成选中后的均值。对给定 $X,v$ 至多一个 $r$ 命中，先除以 $r$ 的取值数，再放掉选中限制，对窗中 $O(H\sqrt n)$ 个 $v$ 求和。偏移项贡献 $O(H/(\eta\sqrt n))$，总误差 $O(H^{-2}+\eta)+o_{H,\eta}(1)$。先选大 $H$ 再选小 $\eta$ 即得上述耦合。

## 2　按尺度收缩高度

置 $d_n=\lfloor\beta n\rfloor,\ H_n(x)=\log_2 T_\sigma^{d_n}x$。成功事件上 $d_n-j=d_m+O_\epsilon(\sqrt n)$，且 $d_n-j,d_m\ge p$。从共同状态再走不同的步数，每步对数高度变化绝对值至多 1。因此
$$
 |H_n(X)-H_m(Y)|\le O_\epsilon(\sqrt n).
$$
若对某个固定 $c>0$，均匀起点下 $\Pr(H_n>cn)\to0$，则
$$
 \Pr(H_n>0.9cn)\le\epsilon+o_\epsilon(1)+C_\epsilon\Pr_{[1,2^m]}(H_m>cm).
$$
因为 $0.9n-m\ge0.01n$ 可吸收平方根误差。先固定 $\epsilon$ 取上极限再令其趋零。从平凡界 $0\le H_n\le n+d_n<6n$ 开始，针对任意给定精度只作有限次迭代，得 $H_n/n\to0$ 依概率成立。有界性给出均值也趋零。最后在 $n=i$ 时限制于下半区，非负均值至多放大两倍。

**不能外推的部分。** 结论容许临界时刻仍有 $2^{o(i)}$ 量级的整数。它不保证大多数轨道已到达固定有限区间，也没有给出高度误差的有效衰减常数。正因如此，[有限验证](checks/residues.csv)一直保留逐点的初始高度项。
