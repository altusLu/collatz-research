# XXIV　T312　从首次到达权重的合并熵读取全部分量的熵

[总览](README.md) · [相对对数](entropy-flow.md) · [高区间](stopped-shell.md) · [三进制常数](ternary-entropy.md) · [直接代回原量](entropy-clock.md) · [分数幂](entropy-power.md)

对正号快捷步，$m(x)=\lim_i\sum_{H_x(u)=i}1/u$，其中 $H_x$ 是对目标 $x$ 的首次到达时间。置
$$
 a=\ln(3/2),\quad b=\ln2,\quad d_0=(b-a)/2,\quad
 K_*=\frac{a^2+b^2}{4}-d_0 I_\infty+d_0\ln d_0,\qquad
 \mathbf H=-\sum_C q_C\ln q_C .
$$
$I_\infty$ 来自 (784)，只取三进制完整周期极限。$\mathbf H$ 包括主分量、所有额外周期分量和所有逃逸分量。$\sum_C q_C=1$ 来自 (664)，$\mathbf H<\infty$ 由 (802)。有
$$
 \boxed{\begin{aligned}
 \mathcal H(Y)&=\sum_{Tx\le Y}m(x)\ln\frac{m(Tx)}{m(x)}\\
   &=d_0\ln Y+K_*-d_0\mathbf H-\mathcal T(Y)
                   +O\big(e^{-c\ln^2(2+\ln Y)}\big),\\
 \mathcal T(Y)&\ge0,\qquad \mathcal T(Y)\downarrow0 .
 \end{aligned}}\tag{803}
$$
这个常数公式不要求预先知道任何一个未知周期的位置或长度。误差对 $\mathcal H$ 的上界有用，**没有**将 $\mathcal T(Y)$ 也估成右边的小误差。

## 1　只有两个相邻实区间

从 (801) 第二行补回 $B$ 上的项，其贡献
$$
 \sum_{b'\in B,\ Tb'\le Y} F(\nu(b'))
 =\sum_{b'\in B}F(\nu(b'))+O(Y^{-0.04})
$$
由 (663)、(665)。其余正好是
$$
 \sum_{\substack{(2Y-1)/3<x\le Y\\x\ {\rm 奇}}} Q(x)\ln Q(x)
 -\sum_{\substack{Y<x\le2Y\\x\ {\rm 偶}}} Q(x)\ln Q(x).
$$
取 $r=\lfloor\log_2(Y/2)/128\rfloor$，充分大的 $Y$ 下可在两段同时用 $\mathscr H_r(x)/x$ 代替 $Q(x)$。由 (786) 先送 $n\to\infty$，若后一段的 $r$ 相差一位，用 (784) 和整周期覆盖。总绝对质量误差 $\ll\eta(\ln Y)$。在 $[0,1]$ 内有 $|F(v)-F(w)|\le C|v-w|\ln(e/|v-w|)$。两种权重在此区间，因为 $Q\le d_0$ 且 $\sup\mathscr H_r\le3^r$。由凹性，在 $O(Y)$ 个位置上对误差求和最多另付对数损失，仍可减小 $\eta$ 的常数吸收。

$3^r$ 与 2 互素，每个奇偶类使用完整周期平均的一半。分别对 $1/x,\ (\ln x)/x$ 分部求和，误差 $O(3^r\ln(2Y)/Y)$，因 $\langle|\mathscr H_r\ln\mathscr H_r|\rangle$ 有界。端点 $(2Y-1)/3$ 移到 $2Y/3$ 在积分中只差 $O(\ln(2Y)/Y)$。用 (784) 换成 $I_\infty$，得到
$$
 \frac12\left(\int_{2Y/3}^{Y}-\int_Y^{2Y}\right)
                    (I_\infty-\ln v)\,\frac{dv}{v}
 = d_0\ln Y-d_0 I_\infty+\frac{a^2+b^2}4 .
$$
这给出 $\mathcal H_Q(Y)$ 的主项和常数。再用 (802) 消去 $\sum F(\nu)$，并用 $\sum_C F(w_C)=d_0\ln d_0-d_0\mathbf H$，得 (803)。

## 2　哪一侧还缺

设 $\Delta(Y)=d_0\ln Y+K_*-\mathcal H(Y)$，$p=q_{C_1}>0,\ z=d_0(1-p)$。有
$$
 \boxed{\begin{gathered}
 2p z\le d_0\mathbf H\le\Delta(Y)+C\eta(\ln Y),
 \qquad\Delta(Y)\longrightarrow d_0\mathbf H,\\
 [\text{式 (221) 消失}]
 \ \Longleftrightarrow\
 \limsup_{Y\to\infty}(\mathcal H(Y)-d_0\ln Y)\ge K_* .
 \end{gathered}}\tag{804}
$$
用 $-\ln t\ge1-t$ 得 $\mathbf H\ge1-\sum_C q_C^2\ge2p(1-p)$，然后用每个非空分量有正质量及 T110。若固定分量 $D\ne C_1$ 非空，常数之差至少为 $d_0 q_D\ln(1/q_D)>0$。$\mathcal H$ 的对数主项即使存在这种分量也完全相同。

所以需要对**合并熵的常数项作下界**。(803) 已给反方向的上界。单靠三进制斜率分布或检验越来越多但仍有限的小目标，都不能把这一侧自动反转。下一页保留入口以后走过的实际步数，用一份单调的对数差直接控制 (221) 的有限层。
