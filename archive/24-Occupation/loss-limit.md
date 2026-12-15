# XXIV　T139–T140　用一个正项级数控制式 (221) 的两个系数

[本轮总览](README.md) · [逆字收敛](loss.md) · [有限层测量](loss-test.md) · [原判据](../22-Balance/limits.md)

取 [式 (357)](loss.md) 的 $\mathscr H_n(y)$ 及其极限 $\mathscr H(y)$，令 $G(y)=\mathscr H(y)/y$。记 $H(y)$ 为首次到 1 的步数，$H(y)=\infty$ 也允许。定义
$$
 \mathcal L(A)=\sum_{\substack{y\in A\\y\ {\rm 奇}}}
         \frac{\mathscr H(y)}{y(3y+1)},\qquad
 \mathcal L=\mathcal L(\mathbb N),\qquad
 \mathcal L_t=\mathcal L(\{H\le t\}).
 \tag{361}
$$
$\mathcal L_t$ 的目标集可由有限逆字枚举，满足 $\mathcal L_t\le\mathcal L_{t+1}$。每个权重用 (358) 的极限，不用初始若干层的最大值。记 $d_0=\ln(4/3)/2$，$p$ 为主分量自然密度。

## T139　任意位置上的损失质量

沿用 $g(x)=1_{\{x\ {\rm 奇}\}}/(3x+1)$、$w_j(x)=\prod_{i<j}(1-g(T^ix))$。对任意固定集合 $A$ 置
$$
 F_A(x)=\sum_{j\ge0} w_j(x)g(T^j x)1_A(T^j x),\qquad 0\le F_A(x)\le1.
$$
每个源可理解为带单位质量沿唯一轨道前移，到奇状态 $y$ 就扣除到达时剩余质量的 $1/(3y+1)$。$F_A$ 只累计扣在 $A$ 中的部分。则
$$
 \boxed{\displaystyle
 \mathcal L(A)=d_0\lim_{X\to\infty}\frac1X\sum_{x\le X}F_A(x).}\tag{362}
$$
**证明。** 由 $F_A(x)=g(x)1_A(x)+(1-g(x))F_A(Tx)$ 得一步差至多 $g(x)\ll1/x$，故均值存在，论证见 [式 (335)](phase.md) 的近似不变函数。且 $F_A(2x)=F_A(x)$。由 (358)–(360) 有
$$
 \begin{aligned}
 \mathcal L(A)
 &=\sum_{y\in A}g(y)v(y)+\sum_{j\ge0}\sum_{y\in A}g(y)(V^j\xi)(y)\\
 &=\sum_{y\in A}g(y)v(y)+\lim_{R\to\infty}\sum_{x\le R}\xi(x)F_A(x).
 \end{aligned}
$$
最后一步先截掉 $x>R$。由 T138 第 3 节，这对全部时间和的误差至多 $C\eta(R)$，再在有限源上展开。不能对 $\xi(x)F_A(x)$ 先取逐源绝对值。

将 $\xi=(V-I)v$ 按一步原像换元，
$$
 \sum_{x\le R}\xi(x)F_A(x)
 =\sum_x (1_{\{Tx\le R\}}-1_{\{x\le R\}})\frac{F_A(x)}x
      -\sum_{Tx\le R}\frac{g(x)1_A(x)}x .
$$
后一项以绝对收敛的方式抵消第一行的初始项。前一项按偶、奇分成 $(R,2R]$ 的正和与 $((2R-1)/3,R]$ 的负和，由 $F_A(2x)=F_A(x)$ 及均值存在，两类各取一半，分部求和得 (362)。

若 $C$ 为周期分量，$F_C=1_C$，因重复绕圈使 $w_j\to0$。若 $C$ 逃逸，$F_C=1_C(1-e^{-\delta(x)})$。由 (335) 及 [式 (349)](gap.md) 记号得
$$
 \mathcal L(C)=
 \begin{cases}
   d_0q_C & C\ {\rm 周期},\\
   d_0(q_C-m_{C,-}) & C\ {\rm 逃逸}.
 \end{cases}
 \qquad
 \boxed{\displaystyle
 \mathcal L=d_0\left(1-\sum_{C\ {\rm 逃逸}}m_{C,-}\right),\qquad
 \lim_t\mathcal L_t=d_0p .}\tag{363}
$$
此处按分量相加合法，左边为正项级数，右边用 [T94](../22-Balance/limits.md) 的可数可加性。各逃逸分量都有 $e^{-\delta}q_C\le m_{C,-}\le q_C$，其中 $\delta=0.260$。

## T140　两个上界和一个单调的检验

分别令 $\mathcal E_n^{\rm cyc}$、$\mathcal E_n^{\rm off}$ 取 [式 (220)](../22-Balance/limits.md) 规定的额外环点和所有非周期点。对任意 $t\ge1$ 有
$$
 \boxed{\begin{aligned}
 0\le\lim_n\frac{\mathcal E_n^{\rm cyc}}{n^2}
  &\le \frac{(\mathcal L-\mathcal L_t)^2}{102225496},\\
 0\le\lim_n\frac{\mathcal E_n^{\rm off}}{n}
  &\le e^{2\delta}(d_0-\mathcal L)^2,\\
 0\le \lim_n\frac{\mathcal D_n}{n}
  &\le(d_0-\mathcal L_t)^2 .
 \end{aligned}}\tag{364}
$$
第一式用 [周期下界 (326)](cycles.md) 及 $d_0\sum_{\rm 额外周期}q_C\le\mathcal L-\mathcal L_t$。第二式用 $\sum q_C^2\le(\sum q_C)^2$ 在逃逸分量上及 (363)。第三式用 [式 (287)](overlap.md) 及 $d_0(1-p)\le d_0-\mathcal L_t$。这些估计没有把 $\mathcal D_n$ 当成原来未除回访数的平方和。

于是 (221) 的消失等价于
$$
 \boxed{\displaystyle \sup_{t\ge1}\mathcal L_t\ge d_0 .}\tag{365}
$$
$\mathcal L\ge d_0$ 单独等价于没有逃逸，仍允许任意多额外环。$\mathcal L=\lim_t\mathcal L_t$ 则要求主分量外没有正损失质量。两个目标的差别使有限层的查验方向很重要。

### 用一层首次到达点代替整棵树

有正项恒等式
$$
 \boxed{\displaystyle
 \mathcal L_t=\sum_{H(y)=t+1}G(y)\quad(t\ge1),\qquad
 \mathcal L_{t+1}-\mathcal L_t
     =\sum_{H(y)=t+1}g(y)G(y)\ge0 .}\tag{366}
$$
事实上 $VG=G$，$G(1)=G(2)$ 且 $G(2)=G(4)+\tfrac34G(1)$，所以 $G(4)=G(1)/4=\mathcal L_1$。对 $j\ge2$，$H(y)=j$ 的全体一步原像恰为 $H=j+1$，不在主环上重复计数。按 $VG=G$ 在这一层求和即得归纳。这里单调的是 $G$ 的首次到达层和，原有 $1/y$ 的层和没有这项单调性。

若要直接用有限字，对 $k\ge0$ 置
$$
 \mathcal L^{(k)}(A)=\sum_{y\in A} g(y)G_k(y),\qquad
 \epsilon_k=\sum_{j\ge k}\sum_{y\ge1}
      |\mathscr H_{j+1}(y)-\mathscr H_j(y)|/y^2.
$$
由 (358)，$\epsilon_k\downarrow0$，故
$$
 \boxed{\begin{aligned}
 \sup_A|\mathcal L^{(k)}(A)-\mathcal L(A)|&\le\epsilon_k/3,\\
 \lim_{\min(k,t)\to\infty}\mathcal L^{(k)}(\{H\le t\})&=d_0p .
 \end{aligned}}\tag{367}
$$
例如 $k=t$ 即为每一项都只取有限余数和有限目标的对角式。不能将 (367) 的误差直接用于 (366) 右端，那里缺少 $g$ 因子。也没有得到 $\epsilon_k$ 的实用数值上界。

### 还能用低区控制主分量的截断比

若已核实 $x\le R$ 的所有源都在 $t$ 步内到 1，且 $t\ge1$，则对主分量内每个 $x$，在首次进入 $\{H\le t\}$ 以前，路径高于 $R$ 且无重复。之后该集合前向不变，后续剩余质量全部在其中扣完。故由 [T129](reciprocal.md) 对该高段的上界 $\delta_R$ 得
$$
 e^{-\delta_R}d_0p\le\mathcal L_t\le d_0p .
$$
只知道 $[1,R]$ 全部收敛时，这个结论对充分大的 $t$ 成立。不能把 [T127](cycles.md) 的分批采样下降时刻直接当作到 1 的总时钟。

**剩余难点。** 现在需要下界的是由 (357) 的极限权重构成的正项和。若仅在小目标观察到 $\mathscr H_n(y)$ 暂时很大，或在某一有限 $k$ 观察到 $\mathcal L^{(k)}(\mathbb N)>d_0$，都不能据此断言 (365)。下一页给出实际反向波动。
