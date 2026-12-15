# XI　同一长奇偶前缀，只看上半区先到的方向

[双轨清单](../TRACKS.md) · [核心 C08](core.md) · [第 VIII 轮耦合](../08-Coalescence/two-scales.md) · [第 X 轮配对](../10-Prefix/theory.md) · [有限实验](experiment.md)

**结论的性质。** 本文给出两个条件性的充分判据，共用一个耦合。第一个只用有限时钟，第二个直接检查两条轨道的交点。它们各自只需要看一个方向。仍须独立证明其中至少一个概率和的下极限为零。目前没有这一步，也没有证明考拉兹猜想。

## 1　配对、事件和两个目标

快捷映射 $T(x)$ 在偶数时取 $x/2$，在奇数时取 $(3x+1)/2$。$K$ 是首次到 1 的快捷步数，允许无穷。尺度 $i$ 的上、下半区分别为 $I_i^+=(2^{i-1},2^i]$、$I_i^-=[1,2^{i-1}]$ 的整数。取
$$
k_i=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor,\quad R_i(x)=(x-1)\bmod 2^{k_i},\quad m=\lfloor89L/100\rfloor.
$$
只考虑 $k_i<i$。先均匀取余数，再在上、下半区该类中分别独立均匀取 $U,V$。每类两边的点数相同。这就是第 X 轮 TOP 以第一点在上半区为条件的配对。两点至少前 $k_i$ 个输入的奇偶相同，允许更长。两侧边缘各自在其半区均匀。

记 $\tau_{k_i}$ 为各自从第 $k_i$ 步起首次能相遇的共同窗口上限，允许不同时刻到达同一值。定义
$$
\begin{aligned}
W_i(c)&=\Pr(K(U)\le\lfloor ci\rfloor,\ K(V)>8i),\\
H_i(c,d)&=\Pr(K(U)\le\lfloor ci\rfloor,\ \tau_{k_i}>\lfloor di\rfloor),\\
f_i&=\Pr_{I_i^+}(K\le5i),\qquad
\delta_i^-(b)=\Pr_{I_i^-}(K>bi).
\end{aligned}
$$
这里的 $H_i(c,d)$ 是有方向的未遇概率，与高度 $H_k(n,d;A)$ 无关。两个目标分别是
$$
\begin{aligned}
\mathcal W_L&=W_L(7.7)+W_m(5),\\
\mathcal H_L&=H_L(12,12)+H_m(5,8).
\end{aligned}
$$
$\mathcal W_L$ 允许一条轨道迟到却已与另一条轨道相遇。$\mathcal H_L$ 的小尺度项只计上半区起点在 $5m$ 步内到 1 且两者到 $8m$ 仍未相交的情形。两边按时必在窗口内经过 1，故 $H_m(5,8)\le W_m(5)$。大尺度两项采用不同的时钟，不能据此比较两个总和。

## 2　精确的条件结论

采用[第 VIII 轮的 S](https://arxiv.org/html/2611.39424v1) 作为假设。对每个固定 $\varepsilon>0$，有有限常数 $D_\varepsilon$，当 $L\to\infty$ 时
$$
\boxed{\delta_L^-(8)\,f_m\le W_L(7.7)+D_\varepsilon W_m(5)+\varepsilon+o_\varepsilon(1)}
\tag{1}
$$
$$
\boxed{\delta_L^-(24)\,f_m\le H_L(12,12)+D_\varepsilon H_m(5,8)+\varepsilon+o_\varepsilon(1).}
\tag{2}
$$

- **只加 [F](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/)** 可得 $\liminf_i f_i>0$。于是沿某列 $L$，若 $\mathcal W_L\to0$ 则 $\delta_L^-(8)\to0$，若 $\mathcal H_L\to0$ 则 $\delta_L^-(24)\to0$。若另行证明该列 $f_m$ 有正下界，可省去 F。
- **再加 [P](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)**，$\liminf_L\mathcal W_L=0$ 或 $\liminf_L\mathcal H_L=0$ 任一成立，均推出每个正整数最终到 1。每个和的两项须沿同一列趋零。前向证明不使用 A。
- **反向** 若所有正整数最终到 1，则在 S 和 [A](https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/) 下，两和均趋零。这里用第 VIII 轮第 5 节。外部证明均按链接的命题口径使用，本库未独立形式化。

## 3　只把大尺度上半区送到小尺度下半区

沿用 [VIII 第 1–2 节](../08-Coalescence/two-scales.md) 的平移、乘 3 和随机选择前缀方法。此处只需二进制余数。关键改动是把目标区间缩短一位，保留随机偏差 $r$，去掉三进制所用的附加平移。

取 $X$ 均匀于 $I_L^+$。置
$$
\Delta=L-m+1,\quad\lambda=\log_2 3,\quad\beta=\frac2{2-\lambda},\quad
t_0=\frac{\Delta}{2-\lambda},\qquad j(t)=\Delta+\lceil\lambda t\rceil .
$$
固定大常数 $M$ 和小常数 $\eta>0$。独立均匀取 $r=0,\ldots,\lceil\eta\sqrt L\rceil-1$。设 $S_j(X)$ 为前 $j$ 步的奇数输入数，在 $|t-t_0|\le10M\sqrt L$ 的整数中选首次 $t-S_{j(t)}(X)=r$ 的 $t$。选中时设
$$
Y=\left\lceil 3^t X/2^{j(t)}\right\rceil.
$$
因 $j(t)\ge L-m+1+\lambda t$，必有 $1\le Y\le 2^{m-1}$。漏选时独立地在 $I_m^-$ 均匀重抽 $Y$。

**选中率。** 窗内 $j=\beta\Delta+O_M(\sqrt L)$，$j/L\to0.53007\ldots$，故 $j<L-1$ 且 $j\ge k_L$。上半区也均匀遍历低 $j$ 位。由 C01，$S_j$ 服从参数 $j,1/2$ 的二项分布。$t-S_{j(t)}$ 每次最多变化 1，端点均值为 $\pm5(2-\lambda)M\sqrt L+O(1)$，方差 $O(L)$。用二阶矩即可得漏选概率 $O(M^{-2})$。首次选中只看已揭示的 $j$ 位。

**小尺度的概率上界。** 对固定 $t,y$，最多 $\lceil 2^j/3^t\rceil\le2^{\Delta+1}$ 个 $X$ 会送到 $y$，每个原像至多对应一个 $r$。按 $X$ 的 $2^{L-1}$ 个可能值归一，对窗内 $t$ 求和再除以 $r$ 的取值数。包括重抽后
$$
\Pr(Y=y)\le D_\varepsilon/2^{m-1},\qquad D_\varepsilon=1+O(M/\eta).
$$
此处只要求受均匀律的固定倍数控制。

**余数独立性。** 给定所选前缀与 $r$，写 $X=2^ju+b,\ 1\le b\le2^j$。此时 $P_0=L-j-1$，$u$ 在 $[2^{P_0},2^{P_0+1}-1]$ 均匀。$R_L(X)$ 已固定，$Y=3^t u+\lceil3^t b/2^j\rceil$ 的步长为奇数，故 $R_m(Y)$ 在此条件下恰好均匀，只需 $P_0\ge k_m$。这由
$$
P_0/L\to0.46992\ldots>0.52\cdot0.89=0.4628
$$
保证。漏选时重抽也满足相同结论。混合后 $R_L(X),R_m(Y)$ **在充分大尺度下精确独立且均匀**。不对时钟是否匹配再作条件化。线性余量很小，不能把这个结论代入本轮的 $L\le28$。

**时钟匹配。** 只在这一步使用 S。取 VIII 所用的标准平衡合流尾界，在 $p$ 位均匀前缀、固定位移 $h$ 下，失败率至多 $C\sqrt{(1+\ln(2+|h|))/(p+1)}$。对奇公差、长度 $2^{P_0}$ 的正整数等差数列取 $p=\lfloor P_0/4\rfloor$，其低位等频。两列中早到 1 的点共至多 $2^{p+1}$ 个。故这个估计也控制平移前后首次时钟不同的概率。利用奇 $z>1$ 时 $T(z)=T(3z+1)$，偶 $z$ 时 $T(z+1)=T(3z+4)$，先对完整数列做位移 1、4 的并集界，另计 $z=1$，得乘 $3^r$ 的失配概率为 $O(r/\sqrt{P_0})$。

给定选中前缀，$Z=T^j X=3^{t-r}X/2^j+C_j$ 是关于 $u$ 的正奇公差数列。$Y-3^rZ$ 为与 $u$ 无关的整数，绝对值至多 $1+3^r C_j$。先乘再移，得条件失配率
$$
O\!\left((1+r+\sqrt{\ln(2+C_j)})/\sqrt{P_0}\right).
$$
对固定 $j$，由 [C04 的平方根递推](core.md) 有 $\sup_j\mathbb E\sqrt{C_j}<\infty$，因 $j<L-1$。求所选偏移的平均时，固定 $X,t$ 最多一个 $r$ 能命中。先对 $r$ 平均再放掉命中限制，偏移项的总贡献为 $O_M(1/(\eta\sqrt L))$。$X$ 在上半区，$K(X)\ge L>j$。故先取大 $M$，再取小 $\eta$，除去概率 $\varepsilon+o_\varepsilon(1)$ 的事件，得到
$$
K(X)=j+K(Y),\qquad j=\beta(L-m+1)+O_\varepsilon(\sqrt L).
$$
无穷时钟按 $\infty+j=\infty$ 处理。漏选已计入误差。

## 4　从耦合推出两条不等式

给定 $X,Y$，分别在各自同前缀的对面半区独立抽取伴点 $X'\in I_L^-$、$Y'\in I_m^+$。由上一节，$X',Y'$ 在各自半区独立均匀。因此事件
$$
E_b=\{K(X')>bL,\ K(Y')\le5m\}
$$
的概率恰为 $\delta_L^-(b)f_m$。大尺度对 $(X,X')$ 正是第 1 节的抽样。小尺度对须写成 **$(Y',Y)$**，其联合律至多是第 1 节抽样律的 $D_\varepsilon$ 倍。后者由 $Y$ 的逐点上界和相同的伴点抽样核得到。

**证明 (1)。** 在 $E_8$ 中，若 $K(Y)>8m$，计入小尺度 $W_m(5)$。否则时钟匹配时
$$
K(X)\le j+8m\le\lfloor7.7L\rfloor,
$$
因为 $\beta<5$ 且 $5\cdot0.11+8\cdot0.89=7.67<7.7$，固定余量吸收取整和 $O_\varepsilon(\sqrt L)$。此时计入大尺度 $W_L(7.7)$。加上失配率即得 (1)。

**证明 (2)。** 在 $E_{24}$ 中，若 $(Y',Y)$ 截至 $8m$ 未遇，计入 $H_m(5,8)$。否则若 $K(Y)\le8m$ 直接有上界，若 $K(Y)>8m$ 则由 C08，$K(Y)\le5m+8m-k_m$。所以在时钟匹配时
$$
K(X)\le j+13m-k_m\le12L,
$$
因为 $5\cdot0.11+(13-0.52)\cdot0.89=11.6572<12$。若 $(X,X')$ 截至 $12L$ 也相交，再用 C08 得 $K(X')\le24L-k_L$，与 $E_{24}$ 矛盾。因此必计入 $H_L(12,12)$。加上失配率即得 (2)。

## 5　从到达比例到排除反例

**F 只负责给 $f_i$ 正下界。** 按 [F 的原始表述](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/)，对每个充分大的 $N=2^i$，至少 $cN$ 个 $n<N$ 在 $10.46\ln n$ 个普通步内到 1。删去 $n<cN/2$，剩余至少 $cN/2$ 个。将它们各自乘以最小的 $2^r$ 使之进入 $I_i^+$。$r$ 仅依赖 $c$ 有界，每个像的原像数也有同一量级的固定上界。由 C08，充分大时这些像的快捷时钟均不超过 $5i$，故 $\liminf f_i>0$。不能直接从整个区间的正比例断言上半区也有正比例。

**量词。** 若 $\mathcal H_L$ 沿一列趋零，固定 $\varepsilon$ 后 $D_\varepsilon$ 已固定，(2) 的右端上极限至多 $\varepsilon$。再让 $\varepsilon\downarrow0$，得 $\delta_L^-(24)\to0$。式 (1) 同理。还可对 $V$ 均匀于下半区，用 S 的位移 1 估计 $K(2V-1)\ne K(2V)$，限制到偶端点只损失因子 2。由 $K(2V)=K(V)+1$，
$$
\Pr_{[1,2^L]}(K>bL+1)\le\delta_L^-(b)+O(L^{-1/2}).
$$
因 $1\leftrightarrow2$ 循环，双双按时必在相应窗口经过 1。由边缘均匀和并集界，第 X 轮 TOP 在 $bL+1$ 步内的未遇率也沿该列趋零，$b$ 分别为 8 或 24。这一步尚未用 P。

**P 的落点。** 若存在反例，在其轨道上可取一个固定的正奇目标且不被 3 整除。先除尽 2，走一次奇数步，再除尽 2 即可。按 [P](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，该目标的全部前驱有正下密度。普通步跳过的中间值均为偶数，所以这些前驱的快捷轨道也经过该奇目标，全部无法到 1。因此在 $[1,2^{L-1}]$ 中 $\delta_L^-(8),\delta_L^-(24)$ 均有固定正下界，矛盾。

**逆方向。** 由 [VIII 第 5 节](../08-Coalescence/two-scales.md) 的 S、A 推导，若所有正整数都到 1，则 $\Pr_{[1,2^i]}(K>8i)=o(1)$。限制到下半区损失至多因子 2，各 $W,H$ 事件都要求下半区超时，故两个和都趋零。此处没有用到第 X 轮有关早遇的其他外部定理。

**下一步仍是一个上界。** 可单独尝试在同一列上控制 $H_m(5,8)$ 与 $H_L(12,12)$。前者允许上半区起点已到 1 后再等 $3m$ 步。根据 C08，可直接数下半区第 $8m$ 步的值避开上半区同前缀轨道尾段的比例。若仅控制 $K<\infty$ 的样本，永久超时的可能性仍在。任何有限实验都不能自行消去它。
