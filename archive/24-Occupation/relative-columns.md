# XXIV　T233–T234　带上稀有目标权重的指定列和完整前缀

[本轮总览](README.md) · [相对密度](relative-density.md) · [逐落点消项](relative-descent.md) · [早期指定列](progressions.md) · [原长前缀](prefix-labels.md)

设 $E$ 反向封闭，$s=\#\partial E<\infty$，$q=d(E)$ 如 T231。不变集合可取 $s=0$，首次经过某个整数可取 $s\le1$。以下结果不对给定长达 $0.52N$ 的单条前缀作断言。

## T233　每一个足够短的指定三进制列

任给 $A>0$ 和 $0<\epsilon<g_6$，存在 $\delta>0$，对所有 $Q=3^h\le X^\delta$、每个余数 $u$，
$$
 \boxed{\displaystyle
 \left|\frac QX\#\{x\in E:x\le X,\ x\equiv u\bmod Q\}
          -\frac1X\#(E\cap[1,X])\right|
 \ll_{A,\epsilon} q(\ln X)^{-A}+X^{-g_6+\epsilon}+sX^{-1+\epsilon}.}\tag{600}
$$
与 (390) 不同，右边的首项与 $q$ 成比例，末两项允许吸收极少而密度很小的集合。没有把普通样本上的绝对误差直接除以 $q$。

### 前 $b$ 步改用一个指定余数的有符号列

先在 $I\subset(U,2U]$，$U=2^m$ 工作。取 $b=\lfloor\omega m\rfloor$，其中 $\omega>0$ 为充分小的固定常数，$Y=U2^{-2b}$，$H=m+\lfloor m/5\rfloor$。要求 $Q\le2^{b/2}$，以后还会进一步限制。用 $d_{Q,u}(x)=Q1_{\{x\equiv u\ (Q)\}}-1$ 代替 (582) 的 $d(x)$。完整试验改为 $1\le x\le2^b Q$，$A_b(x)=a$ 时列的模数改为 $3^aQ$。令 $D^{Q,u}_{b,a}(z)$ 为对应有符号和。对任意 $B>0$，只要 $\log_2 Q\le c_B b$，有
$$
 \sum_{a=0}^b\sum_{z\bmod 3^aQ}|D^{Q,u}_{b,a}(z)|
           \ll_B 2^b Q\, b^{-B}.\tag{601}
$$
这是 [式 (390)](progressions.md) 对长 $2^bQ$ 的完整试验，读到 $b$ 步后保留 $(a,T^b x)$ 再投影到所需余数。每个指定类恰好 $2^b$ 项。$c_B$ 足够小使 $Q$ 在允许范围，$b$ 超过所需时钟。

如 (583)，每个 $z\bmod 3^aQ$ 的重数至多 $C(H+1)U/(Y2^b Q)$，因为 $U/(Y2^bQ)=2^b/Q\ge1$。因此 (601) 中的 $Q$ 被抵消。用 T231 第 2 节的低目标数界，得到按时下降者的总误差除以 $U$ 至多
$$
 C_B(H+1)^3 b^{-B}\left(q+s\frac{\ln(2Y)}Y\right)
       +O((1+s)Q2^b/U).
$$
最后一项包含真实区间的两端，以及前 $b$ 步提前越过缺口的点。取 $B>A+6$。

### 下降失败和所有之前的倍增区间

只需对某个足够小的固定 $\omega>0$ 保留 (590) 的整档指数。说明其可行性。现在 (587) 中 $D_m=2b+2$。在 (588) 之后使用 $k'=k-\lceil2b+2\rceil$，因此 $D'$ 的候选数至多 $2^{2b+o(m)}$，这里 $k'\asymp m$，两幂依然满足 (263) 所需的固定比例。最后将字权换回源数多付
$2^{(2b+2)\alpha\log_2(p/(1-p))}$，其中 $p=5/8$、$\alpha=1/\log_2 3$。两项合计至多 $2^{4\omega m+o(m)}$，可选 $4\omega$ 严格小于 (589) 的指数余量。故未下降者的绝对误差除以 $U$ 至多 $O(Q U^{-g_6})$。

取 $\omega<\epsilon/10$。在 $U\ge X^{1/2}/2$ 的各档取 $\delta$ 足够小，保证 $\log_2 Q\le\min(c_B b,b/2)$ 且 $\delta<\epsilon/10$。对这些档乘 $U/X$ 再求和，得 (600) 的右边。更小的源只用 (594)，总计
$O(Q(q X^{1/2}+s\ln(2X))/X)$，也可吸收。证毕。$Q=1$ 为恒等式。

## T234　在每个指定前缀内的相对误差

令 $X=2^N$。对任意 $0<\epsilon<g_6$，有 $\zeta_\epsilon>0$，对 $k\le\zeta_\epsilon N$ 及所有 $1\le c\le2^k$，
$$
 \boxed{\displaystyle
 \left|\Pr(x\in E\mid c)-q\right|
 \ll_\epsilon q N^{-1/22}+X^{-g_6+\epsilon}+sX^{-1+\epsilon}.}\tag{602}
$$
确实，沿前缀 $x=c+2^k t$ 走到第 $k$ 步，得到长度 $Z=2^{N-k}3^a$ 内步长 $Q=3^a$ 的指定列。每一个较早时刻，状态在 $t$ 上单射，故从原指标换为第 $k$ 步指标至多漏掉 $ks$ 个商。用 (600) 取 $A=1$，再用 (597)，把两处的 $\epsilon$ 都先取为 $\epsilon/3$。由 $a\le k$、$Z\ge X2^{-k}$，可固定足够小的 $\zeta_\epsilon$ 使 $Q\le Z^\delta$，并将全部损失收进所列幂次。

由 (460)，在 $3\nmid y,\ y\le X^{1/18}$ 范围内，(598) 的相对误差仍对上述**每一条**前缀成立。对任一分量 $D$，若 $\min D\le X^{1/18}$，则 $d(D)\gg X^{-1/18}$。故对任意两个不同的这类分量，在每一个允许的类内独立重抽两端，都有
$$
 \boxed{\displaystyle
 \Pr(C(x)=D_1,\ C(x')=D_2\mid c)
    =q_{D_1}q_{D_2}\big(1+O(N^{-1/22})\big).}\tag{603}
$$
可特别取 $c=1$ 的完全交替类。乘积来自选定类之后两个商的抽样，未把某条整数轨道的后续奇偶位设为独立变量。这一结论对随样本改变的小分量也有效，凸显了只靠开头完全交替排除其余分量的困难。
