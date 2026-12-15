# XXIV　T145–T146　从一个根的实偏移矩给式 (221) 上界

[总览](README.md) · [双时钟极限](fibre-limit.md) · [统一间隙](primary.md) · [全部末点](integer.md) · [分数核验](checks/moments.py)

令 $p$ 为正号主分量的自然密度，$q=1-p$，$d_0=\ln(4/3)/2$。下文把 [式 (221)](../22-Balance/limits.md) 的两个增长系数都用一个根 $y=1$ 的量控制。先固定多项式次数，再令逆深度趋于无穷。两者的误差有不同来源。

## T145　只留下首次到达

在 [T143](fibre-limit.md) 取目标 1，令 $L(t)=1/4+3t/4$，$L_*$ 为测度的像。负下标的测度取零。置
$$
 \Xi_n=\mu_{n,1}-\tfrac34 L_*\mu_{n-2,1},\qquad
 \widetilde\Xi_k=\nu_{k,1}-\tfrac34 L_*\nu_{k-1,1}.
 \tag{379}
$$
两者均非负。第一式中，提前到 1 的所有字都以 $1\to2\to1$ 结束，末两步的实仿射式为 $L$，斜率 $3/4$。第二式从根逆读，第一个几何指数为 2 时恰绕这一圈，其他合法选择必为至少 4 的偶数。提前到达 1 将迫使该指数等于 2。于是两式均不计重复绕圈。第二式 $k>0$ 的源只取奇数，几何逆字的总快捷步数不固定。

令 $I=[0,32/81]$，$f(t)=(1-t)^{-1}$。由 (378) 两种测度都支撑于 $I$。由 (373) 它们有共同极限
$$
 \Xi=\eta_1-\tfrac34L_*\eta_1,\qquad
 \Xi(1)=\mathscr H(1)/4.
$$
这里 $\Xi(1)$ 表示常数函数的积分。取 $f$ 在 $I$ 外作常值延拓，得到有界 Lipschitz 函数。任一首次到达项有 $A_{n,x} f(R_{n,x})=1/x$，故
$$
 \boxed{\begin{aligned}
 h_n:=\sum_{H(x)=n}\frac1x&=\Xi_n(f),&
 \sum_{n\ge0}|h_{n+1}-h_n|&<\infty,\\
 \lim_n h_n=\Xi(f)&=\lim_k\widetilde\Xi_k(f)=d_0p,&
 \sum_{k\ge0}|\widetilde\Xi_{k+1}(f)-\widetilde\Xi_k(f)|&<\infty .
 \end{aligned}}\tag{380}
$$
常数的确定也可直接用 [式 (197)](../21-Clock/trace.md)。现在有两种逐层序列的绝对增量和收敛。该结论不等于 $\sum_n|h_n-d_0p|<\infty$。

## T146　固定次数时给出双侧界

取 $N\ge1$。令 $T_N$ 在本段表示第一类切比雪夫多项式，$T_N(\cos u)=\cos(Nu)$。令
$$
 \begin{aligned}
 P^{[N]}(t)&=\frac{1-T_N((81t-16)/16)/T_N(65/16)}{1-t},\\
 \epsilon_N&=\frac{1}{T_N(65/16)}
             =\frac{2}{8^N+8^{-N}},\\
 A_N&=\Xi(P^{[N]})=\lim_{n\to\infty}\Xi_n(P^{[N]}).
 \end{aligned}\tag{381}
$$
在 $t=1$ 分子为零，所以 $P^{[N]}$ 是次数至多 $N-1$ 的多项式。$I$ 映到 $[-1,1]$，而 $65/16=(8+1/8)/2$，故
$$
 (1-\epsilon_N) f(t)\le P^{[N]}(t)\le (1+\epsilon_N) f(t)\quad (t\in I).
$$
对固定 $N$，$A_N$ 只涉及 $N$ 个矩。若用奇步数截层，也给相同的 $A_N$。积分得
$$
 \boxed{\displaystyle
 \max(0,d_0-A_N/(1-\epsilon_N))
 \le d_0q\le U_N:=d_0-A_N/(1+\epsilon_N)
 \le d_0q+2\epsilon_N d_0 .}\tag{382}
$$
由 [式 (220)](../22-Balance/limits.md)、[式 (287)](overlap.md) 和 [式 (326)](cycles.md)，
$$
 \boxed{\displaystyle
 \lim_n\frac{\mathcal E_n^{\rm off}}{n}
 \le\lim_n\frac{\mathcal D_n}{n}\le U_N^2,\qquad
 \lim_n\frac{\mathcal E_n^{\rm cyc}}{n^2}
 \le \frac{U_N^2}{102225496}.}\tag{383}
$$
$\mathcal D_n$ 是按回访数除过的能量，$\mathcal E_n^{\rm cyc}$ 只取额外环点。要回到未除回访数的 (221)，需要 $U_N\to0$。这等价于 $\limsup_N A_N\ge d_0$，由 (382) 及 [T110](../23-Internal/bridge.md) 即得。单个很小的正上界不够。

**还可强制上界单调。** 令 $B_N=A_N/(1+2\epsilon_N)$。它逐个 $N$ 不减且趋于 $d_0p$。确实 $P^{[N]}/((1+2\epsilon_N)f)$ 与 1 的正差额在
$[\epsilon_N/(1+2\epsilon_N),3\epsilon_N/(1+2\epsilon_N)]$。$\epsilon_1=16/65$，$\epsilon_{N+1}/\epsilon_N\le65/512$，所以后一档上端点小于前一档下端点。于是 $d_0-B_N$ 是向下收敛到 $d_0q$ 的另一列上界。该单调性适用于次数，未赋予逆深度任何单调性。

## 3　可逐项重算的整数实验

在深度 $n$，令 $a=A_n(x)$，$u=2^n-3^a x$，则矩为
$$
 \Xi_n(t^j)=2^{-n(j+1)}\sum_{H(x)=n}3^a u^j .
 \tag{384}
$$
[程序](checks/moments.cpp) 从 $H=1$ 的 2 及 $H=2$ 的 4 起算，之后逆边 $2y$ 总合法，$(2y-1)/3$ 在 $y\equiv2\bmod3$ 时合法。只从 4 的子树延长，避免重入 1。$x,3^a\le2^n$，乘积用 128 位复查。度 $j$ 的每项至多 $2^{n(j+1)}$，项数至多 $2^n$，所以 $n\le62$ 时 $j+2$ 个 64 位字足够。每项还直接检查 $81u\le32\cdot2^n$。表内各矩的分子为[十六进制整数](checks/moments.csv)。

[独立核验](checks/moments.py) 在 $n\le16$ 按正向首次到达直接重算全部矩，在每层用 [T141 的递推](checks/flux.csv) 扣除回返项核对零阶矩，还与 [T87](../21-Clock/checks/trace.csv) 的倒数和取整区间交叉比较。取 $N=10$，只使用 0 至 9 阶矩，以有理数代入 (381)，得到[各层区间](checks/first.csv)。例如
$$
 \begin{aligned}
 0.102467779507&\le h_{50}\le0.102467779890,\\
 0.122432585178&\le h_{62}\le0.122432585636 .
 \end{aligned}
$$
第 62 层恰有 37,423,702 个首次到达点。上式的端点已经向外取整。$N=10$ 给 (382) 的附加误差 $2\epsilon_N d_0<5.36\cdot10^{-10}$，前提是使用**极限矩**。用有限的 $\Xi_{62}$ 只能算 $h_{62}$ 的区间。逆深度方向尚无足以把这个数变成 $p$ 的窄区间的尾界。
