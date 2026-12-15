# XXIV　T364　用一次奇偶偏差控制原平方和，暂态首项系数可小于 1

[总览](README.md) · [末位比较](marked-bit.md) · [模 4 势](critical-score.md) · [单目标](center-energy.md) · [周期代价](deficit-square.md)

令 $Z_m$ 为 (936) 的 $B_m$ 或 $D_m$。下式也适用于实修正版本
$$
 B_m^\sharp=B_m+\frac1a\sum_{T^N x\ge3}
       \frac{W(x/X)}x\,1_{\{T^N x\ {\rm 奇}\}}
                 \ln\left(1+\frac1{3T^N x}\right),\qquad a=\tfrac12\ln3 .
$$
只读奇偶位时取 $\xi=\xi_{2^{48}}$ 如 (764)，也可取完全初等的
$\xi=2\ln2/\ln(10/3)-1>0$。用 $B_m^\sharp$ 时直接取 $\xi=1/\kappa$。令
$$
 c_g=\int_0^1g(v)\,dv,\qquad
 A=\frac{d_0}{\xi c_g},\quad L=\frac1{\kappa\xi},\quad
 D=(Z_m)_+,\quad \ell_*=102225496 .
$$
则有
$$
 \boxed{\begin{aligned}
 z&\le L Z_m+C/m,\\
 \frac{\mathcal E_m(2^m)}m\le\frac{\mathcal E_m}m
   &\le A D+\frac Cm+
       \min\left\{\frac{(mL D+C)^2}{\ell_*m},\ C m D^{21/10}\right\},\\
 [\text{式 (221) 消失}]
   &\quad\Longleftrightarrow\quad\liminf_m Z_m\le0
       \quad\Longleftrightarrow\quad Z_m\to0 .
 \end{aligned}}\tag{939}
$$
若不用任何大范围核验和对数间距估计，可保留第一种周期项并令 $\ell_*=1$，对纯奇偶位用较小的初等 $\xi$。$B_m^\sharp$ 的 $L=1$，$A=0.9791863997\ldots$。用 $\xi_{2^{48}}$ 时 $A$ 也小于 1。这个常数只乘已经对整个区间求过和的正部，不能分配给每个正分数。没有给出 $C$ 的有效小数。

## 1　只结算一次初始代价

置 $s_j=\nu\{H>j+1\}$，$R_m=\sum_{j\ge1}g(j/m)s_j$。有
$$
 \boxed{\displaystyle
 \xi R_m-C\le m Z_m\le C_0 R_m+C,}\tag{940}
$$
未修正时可取 $C_0=1$，修正后用 $1+\ln(10/9)/a$。

未修正时由 (937) 及 (765) 的初段和比较再用 Abel 求和即可。初始下标从 0 改为 1 只付常数，$g$ 不增。若要取初等 $\xi$，直接对每个 $b$ 的前 $u\le H(b)$ 步相乘，所有奇输入至少为 3，于是
$$
 1\le T^u b\le b(10/3)^{(u+S_u)/2}2^{-u}.
$$
解出 $S_u\ge\xi u-2\ln b/\ln(10/3)$。以后交替，不再损失超过常数。$\omega$ 的和与 $\sigma$ 的和相差至多 1。对 $b$ 按 $\nu$ 求和时 $\ln(2b)$ 可积。

对修正项，在 (938) 的未到入口部分用 (923) 与 $\sum_y y^{-2}<\infty$，原权下一共 $O(1/m)$。入口后用 (930)，真实符号换成带修正的符号。此时 $u\le H(b)$ 的累计值恰为
$$
 \frac u\kappa+\frac{\ln(T^u b)-\ln b}{a},
$$
其中到 1 后的补充段只计交替符号。故下界可取 $\xi=1/\kappa$，包括环上重复访问。各个正时间前缀的误差至多 $C\ln(2b)$，用 $g$ 的单调性再按 $\nu$ 求和得 (940)。在此式中并未假定逃逸时 $\ln(T^u b)/u$ 趋零。

## 2　从加权和到平方和

因为 $s_j\ge z$，$\sum_{j\ge1} g(j/m)=m\kappa+O(1)$，(940) 立刻给 (939) 首行。又由于 $g,s$ 同时不增，
$$
 R_m\ge \frac1m\sum_{j=1}^m g(j/m)\sum_{j=1}^m s_j
           \ge c_g\sum_{j=1}^m s_j-O(1).
$$
第一步可对两列的两两差乘积求和。于是
$\sum_{j=1}^m s_j^2\le d_0\sum_{j=1}^m s_j\le mA D+C$。代入 (681)–(683)，$m(1/m)^{21/10}=O(1/m)$，即得 (939) 次行。$A<1$ 的两个选择也可不用数值积分，利用 $c_g\ge(1-1/(12\kappa^2))/\sqrt\pi$ 即可验证。

若 $\liminf Z_m\le0$，先得 $z=0$，由 T110 排除额外环，(940) 还给 $Z_m\to0$。反之式 (221) 消失时 $s_j\downarrow0$，分开有限 $j$ 及其后各项即有 $R_m=o(m)$。这一步没有把未知收敛速度放进周期项。

## 3　最短的未决不等式

$X=(4/3)^{m^2}$，只取 (936) 的最低一位版本，使用 $\sum_x W(x/X)/x=\ln3+O(1/X)$，得到等价目标
$$
 \boxed{\displaystyle
 \liminf_{m\to\infty}
   \sum_{\substack{X<x<9X\\T^{2m^2}x\ {\rm 奇}}}
              \frac{W(x/X)}x
                   \ \le\ \frac{\ln3}{2}.}\tag{941}
$$
(939) 已给相反方向的下界 $\ln3/2+\kappa\xi z/2$。这里的时间约为初值二进制位数的 $1/(1-\log_2(3)/2)$ 倍，远超过完整低位可以任取的范围。低位字双射只够解释更早的时刻。对偏移 7237，两个不同环都可能每两步奇偶各一，(764) 对永久非主路径的正斜率失败，故不应将 (941) 当作任意偏移下的等价标准。
