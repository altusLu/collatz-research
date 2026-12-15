# XV　T37　用时钟差和高度给出大差值概率上界

[总览与抽样](README.md) · [上轮式 (33)](../14-Variance/bit.md) · [同一分量](components.md) · [精确表](checks/terminal.csv)

$T_\sigma$ 对偶数折半，对奇数取 $(3x+\sigma)/2$，$\sigma=\pm1$。记 $\lambda=\log_2 3,\ \beta=2/(2-\lambda),\ b=\lfloor\beta i\rfloor,\ t=5i,\ h=t-b,\ D=\lceil h/8\rceil$。以下亦允许 $t\ge5i$。记 $L=L_i(x)$ 为从 $b$ 至 $t-1$ 的奇输入数，$x'$ 为下半区同前缀伴点，$G_i^\sigma=\Pr(|L-L'|\ge D)$。抽样含重复起点。

## 1　两种方向的整数取整

先用纯有限算术。写 $z=T_\sigma^b x$。在 $z$ 开始的窗口内，遇到指定目标就截断，未遇到则走满 $h$ 步。正号目标为 1，负号目标可取 $1,5,17$。记截断长度 $d$，终点 $w=T_\sigma^d z$，这 $d$ 步中的奇输入数 $a$。截断后余下 $h-d$ 步从 $w$ 开始逐步计算，若 $d<h$ 就只需周期表。即使 $x$ 在 $b$ 前到过目标，也要从 $b$ 的实际相位重新算。

对 $d$ 步相乘，取自然对数，有
$$
 \ln(2^d w/z)=a\ln3+\sigma E,\qquad
 E=\sum_{y\ \mathrm{odd}}\left|\ln(1+\sigma/(3y))\right| .\tag{34}
$$
若 $E<\ln3$，正号取 $\lfloor\log_3(2^d w/z)\rfloor$ 就得到 $a$，负号取 $\lceil\log_3(2^d w/z)\rceil$。比值恰为 3 的幂时两者相同，不能把任一方向换成严格不等式。

若截断段的奇输入互异且均不小于 3，按从小到大排列，第 $j$ 个至少为 $2j+1$。由递减函数的积分比较，
$$
 \begin{aligned}
 E_+&\le\sum_{j=1}^d(6j+3)^{-1}\le\tfrac16\ln(2d+1),\\
 E_-&\le\sum_{j=1}^d(6j+2)^{-1}\le\tfrac16\ln(3d+1).
 \end{aligned}
$$
对 $d>0$ 最后的积分比较严格。故正号 $d\le364$，负号 $d\le242$，上述取整必然正确。这是充分范围。若已知轨道最终命中目标集合，首次命中前无重复，截在更早时刻也无重复。[本轮程序](checks/terminal.cpp)对样本内每点查至目标，未判定即报错。对未知循环不可直接使用互异前提。

**只保留高度比的一个整数。** 设 $j=\lfloor\log_2(2^d w/z)\rfloor\ge0$。对 $j/\lambda$ 与 $(j+1)/\lambda$ 用相应的同向取整，截到 $[0,d]$，再加上周期段奇数步数，得到 $L\in[l,u]$，$u-l\le1$。在上述适用范围内，有限概率有如下夹界
$$
 \Pr(\max(l-u',l'-u)\ge D)
 \le G_i^\sigma\le
 \Pr(x\ne x',\ \max(u-l',u'-l)\ge D).\tag{35}
$$
当 $D=1$ 时，两个可能方向会在相同的宽度 1 区间上重叠。若这样的区间出现 $n$ 次，两个方向之和含 $2n^2$，应只保留 $n(n-1)$。因此表中上界减去了 $n(n+1)$。分母仍保留所有对。这里计算的区间依赖截断位置和两端高度，不提供这些量本身的分布。

## 2　正号按时对能有多大的差值

以下不受 $d\le364$ 限制。记 $K$ 为首次到 1 的时刻，$H=\log_2 z,\ H_t=\log_2 T_+^t x$，
$$
 \rho=\frac1\lambda-\frac12=0.13092975357\ldots,\qquad
 q_*=\frac{1}{8\rho}=0.95471041982\ldots .
$$
若 $K\le t$，则 $w=1$，余下奇数步数为 $\lceil(h-d)/2\rceil$。由 (34)
$$
 L-h/2=\rho d-H/\lambda-E/\ln3+\xi,\qquad 0\le\xi\le1/2 .
$$
$K\le b$ 时 $d$ 可能是 1，此处保留相位。若两个点都按时，则
$$
 |L-L'|\le\rho|d-d'|+\max(H,H')/\lambda+\ln(2h+1)/(6\ln3)+1/2.
$$
误差中高度与修正积都单向出现，因此取最大值即可。给定 $0<\epsilon<q_*$，若两点起始高度足够低且 $h$ 充分大，要达到 $D$ 就必须有 $|d-d'|\ge(q_*-\epsilon)h$。单凭 $K\le t$ 得不到这个结论，不能省掉高度项。

## 3　正号双超时对必须有一端快速增长

取固定 $R_0\ge32$，要求所有小于 $R_0$ 的正奇数已经核实到 1。令
$$
 \lambda_0=\log_2(3+1/R_0),\qquad
 \theta_0=\lambda(1/\lambda_0+1/8)-1.
$$
若 $K>t$，窗口中小于 $R_0$ 的奇输入各至多一次。取 $C_0=\sum_{3\le y<R_0,\ y\ {\rm odd}}\log_2(3+1/y)$，由 (34) 得
$$
 (h-H-C_0)/\lambda_0\le L\le (h+H_t)/\lambda .
$$
若 $K,K'>t$ 且 $L-L'\ge D$，大计数端满足
$$
 H_t\ge \theta_0 h-\lambda(H'+C_0)/\lambda_0 .
$$
只用 3 至 31 的[小证书](../14-Variance/checks/verify.py)，$\theta_0=0.1887758401\ldots$。用[上轮枚举](../14-Variance/checks/windows.cpp)的 $R_0=2^{29}$，为 $0.1981203120\ldots$。后者的 $C_0$ 可能很大。不能把固定的 $R_0$ 擅自送到无穷。

## 4　合并为一个类内上界

$I_i(t)$ 是下半区同前缀一端超时、另一端按时的指定方向概率。记
$$
 B_i(\epsilon)=\Pr\big(K,K'\le t,\ |d-d'|\ge(q_*-\epsilon)h\big),\quad
 V_i(\epsilon)=\Pr\big(K>t,\ H_t\ge(\theta_0-\epsilon)h\big).
$$
对任意固定 $0<\epsilon<\min(q_*,\theta_0)$，取
$\delta=\tfrac12\epsilon\min(\lambda\rho,\lambda_0/\lambda)$。在充分大的尺度上，
$$
 \boxed{\quad G_i^+\le 2I_i(t)+B_i(\epsilon)+2V_i(\epsilon)
             +2\Pr(H>\delta h).\quad}\tag{36}
$$
证明只把有序对分成标签不同、均按时、均超时。最后一项用两个端点的均匀边缘作并集界。到此无外部依赖。若想保留精确的前缀增益，可将 $2V_i$ 改成 $2\langle v_c p_c\rangle$，其中 $v_c$ 是 $V_i$ 事件在类 $c$ 中的比例，$p_c$ 是超时比例。因为给定 $c$ 后两起点是独立抽取的，故这一步成立。

采用 S，[T30](../14-Variance/height.md)使最后一项为 $o(1)$。采用 B 的式 (2) 则有[指数小的替代界](landing.md)。再用 S、A 时，$B_i(\epsilon)=o(1)$，因为它至少需要一端在 $b+(q_*-\epsilon)h$ 以后才有限到 1。这给出与[式 (33)](../14-Variance/bit.md)相反方向的上界，尚有 $V_i$。下一步可把它限到[不同分量、至少一个逃逸的配对](components.md)。没有证明永久不达只能缓慢增长。
