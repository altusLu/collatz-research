# XXIV　T398　对每个入口可选不同的提前时限，在多项式小尾上保留相对误差

[总览](README.md) · [普通整数的相位](phase-bits.md) · [逆字头部](shell-profile.md) · [奇步数下半边](negative-law.md)

令 $d_0=\tfrac12\ln(4/3),\ \kappa=\ln3/(2d_0),\ \beta=\ln2/d_0$，$\mu=1/128$，入口为 $B$，首达时间为 $\tau$，落点为 $\psi$。取正整数 $N,Y$ 满足 $|\ln Y-d_0N|\le C_0$。记 $\Pr_Y$ 为 $x=1,\ldots,Y$ 的等权比例，且
$$
 J=N-\tau(x),\quad \varphi(s)=e^{-s^2/2}/\sqrt{2\pi},\quad
 \Psi(s)=\int_s^\infty\varphi(v)\,dv,\quad
 \epsilon_N=N^{-1/22}\sqrt{\ln(2+N)} .
$$
允许 $b\mapsto r_b$ 任意依赖于 $N$，取值于 $[1,\infty]$。对所有固定 $A>0$，
$$
 \boxed{\displaystyle
 \Pr_Y\{J\ge r_{\psi(x)}\}
   =(1+O_{A,C_0}(\epsilon_N))
       \sum_{b\in B}\frac{\nu(b)}{d_0}
             \Psi\left(\frac{r_b}{\kappa\sqrt N}\right)
       +O_{A,C_0}(N^{-A}).}\tag{1040}
$$
$r_b=\infty$ 的项为零，因此可同时选择任意一批入口。这里不要求入口以后的轨道行为相同。该式只涉及已经下降到入口且余下时间至少 1 的部分。

## 1　把误差缩到需要的量级

以下可将 $A$ 预先加大固定常数。取 $D$ 充分大，$K=\lceil D\ln(N+2)\rceil$。删掉 $b>N^D$、$x<YN^{-D}$，实际比例与相应入口总权的损失为 $O(N^{-A})$。用 (663)、(665) 在 $t<N$ 上求和，及 $1/Y\le1/x$。被保留的源有 $t=\tau\gg N$，因 $x\le2^t b$。沿用 (945)–(946) 的 $X=Y/3$、$u_s,\delta_i,F$。以 $\delta_K$ 换 $\delta_t$ 的总误差至多 $O(2^{-K/128}+1/Y)$，在按头部分组前控制硬端点。对原来极小的 $x$ 可直接用 $F$ 的几何衰减，在格和中忽略 $u_s<-D'\ln N$，取 $D'$ 足够大，(665) 给 $O(N^{-A})$。恢复模型中这些格同样花几何尾。

对其余格，$t=N-j,\ s=2A_t-t$，有 $s=-j/\kappa+O_{D,D',C_0}(\ln N)$。从 (899) 证明的卷积式先得到
$$
 h_{t,b}(s)\ll b^{-1}\left(t^{-1/2}e^{-c s^2/t}
                                           +e^{-c'\ln^2 t}\right).
$$
若 $|s|>\sqrt t$，删卷积中 $i>\min(t/2,|s|/2)$ 的误差项，余下二项核为高斯尾。其余格用峰值。故 $j>C_1\sqrt{N\ln N}$ 的实际比例及相应模型尾部都为 $O(N^{-A})$，取 $C_1$ 充分大。这里先有绝对尾估计才缩短窗口。

## 2　窗口内的相对单格估计

对 $|s|\le C_2\sqrt{N\ln N}$ 的合法格及 $t=N-O(\sqrt{N\ln N})$，有
$$
 \boxed{\displaystyle
 \sum_w|h_{t,b,w}(s)-\nu_{b,w}p_t(s)|
     \ll_{A,C_2}
       \frac{(\ln N)^2}{\sqrt N}\frac{p_t(s)}{b}
                       +\frac{N^{-A-4}}b .}\tag{1041}
$$
$w$ 为长 $K$ 的逆头部。按 (929) 的证明，以 $i=2K$ 的头部、计数实际质量为初值。余下卷积误差在第 $i$ 层的总绝对质量至多 $C e^{-c\ln^2(2+i)}/b$。在 $i>N^{1/4}$ 处先删去全部误差及其对极限权的贡献，代价比任意固定负幂小。对其余 $i$ 及 $|v|\le i,\ v\equiv i\bmod2$，
$$
 \frac{p_{t-i}(s-v)}{p_t(s)}
   =1+O\left(\frac{i(1+|s|+i)}N\right).
$$
逐步撤去 $i$ 个指定符号，每次比值 $p_{r-1}(l\mp1)/p_r(l)=1\pm l/r$，误差和趋零。初值质量 $O(1/b)$，用其 $i=2K$ 及其余误差的前两阶矩求和即得 (1041)。

在上述窗口内，二项系数相邻格之比展开给出
$$
 p_t(s)=\frac{2}{\sqrt N}\varphi(j/(\kappa\sqrt N))
                       (1+O((\ln N)^2/\sqrt N)).
$$
例如从 $s=0$ 或 $1$ 的 (901) 出发，用 $p_t(r+2)/p_t(r)=(t-r)/(t+r+2)$，对数逐项展开至误差 $O((r+2)^2/t^2)$，累加为 $O((1+|s|)^3/t^2)$。再用 $s+j/\kappa=O(\ln N)$ 和 $t=N-j$ 换元。单用 (901) 的绝对误差在该窗口边缘并不足够。

实际和中的各格系数为 $F(u_s-\delta_K)$。对任一 $s$ 可用 $C e^{u_s}1_{\{u_s\le\ln3+C\}}$ 同时支配所有头部，这些系数的格和一致有界。故 (1041) 可先按头部再按格求和，单位入口有 $1/b\ll\nu(b)$，非单位在 $t\gg N$ 时只有 $2^{-t}/b$。由 (946) 得到每个 $b,j$ 的主项
$$
 \frac{\varphi(j/(\kappa\sqrt N))}{\sqrt N}
                    \sum_w \nu_{b,w} v_j(b,w),
 \qquad
 v_j(b,w)=\left[3(b-R_K(w))2^{N-j}/Y\right]_3\in(1,3].
$$
所付相对误差为 $O((\ln N)^2/\sqrt N)$，另有合计 $O(N^{-A})$。此处相对比较可用 $v_j\ge1$。

## 3　相位平均在每个半直线上都有效

$v_j$ 对应模 1 旋转 $-\ln2/\ln3$，函数在一周的总变差有界、均值 $2/\ln3$。令 $Q=\lfloor N^{5/11}\rfloor$，取互素 $p,q$，有 $q\le Q,\ |q\ln2/\ln3-p|\le1/Q$。由 [式 (527)](density-rate.md) 反取倒数，$q\gg Q^{1/10}$。任意连续 $q$ 步与等分格逐点距离至多 $1/Q$，故整块和误差 $O(1)$。令 $g_j=\varphi(j/(\kappa\sqrt N))/\sqrt N$，按完整块及分部求和，
$$
 \boxed{\displaystyle
 \left|\sum_{j\ge r}g_j(v_j-2/\ln3)\right|
       \ll q^{-1}\sum_{j\ge r}g_j+q\,g_{\lceil r\rceil}.}\tag{1042}
$$
$1\le r\le C_1\sqrt{N\ln N}$ 时，首项单格除以整尾为 $O(\sqrt{\ln N}/\sqrt N)$。这由在下端 $u=r/(\kappa\sqrt N)$ 右侧长 $1/(1+u)$ 的区间积分得到。故相对误差 $O(\epsilon_N)$，离散尾换为积分的误差更小。连同 $2\kappa/\ln3=1/d_0$ 即得 (1040)。窗口外时限可整批扔入 $O(N^{-A})$，并不要求其相对精度。

这个估计的时间条件是一个半直线。它不能用来重抽时刻 $j$ 的任何一个后续奇偶位。
