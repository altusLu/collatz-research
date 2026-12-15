# XXIV　T399　临界奇步数的负半轴上，主环、额外环和逃逸有不同的系数

[总览](README.md) · [不同入口的提前尾](negative-clock.md) · [单个末位](phase-odd.md) · [随层移动的门槛](negative-ratio.md)

取 $N,Y,J$ 如 (1040)，$S_N=2A_N-N$。对任一周期分量 $C$，设环长为 $\ell_C$，环中奇输入数为 $a_C$，定义
$$
 \gamma_C=\frac{\ln2-(a_C/\ell_C)\ln3}{d_0}.
$$
对主环 $C_1$ 有 $\gamma_{C_1}=1$。额外周期则有
$$
 \boxed{\displaystyle
 0<\gamma_C\le\gamma_*:=\frac{\ln(10/9)}{d_0}<\frac34 .}\tag{1043}
$$
左端严格不等号用整圈增长等于 1 且每个实际奇步比 $3/2$ 大。右端将每个奇输入的对数修正按 $1/(3x)\ge0$ 的方向正确处理，实际修正是 $\ln(1+1/(3x))\le\ln(10/9)$，因这些奇输入都至少是 3。最后的常数可用 $(10/9)^8<(4/3)^3$ 核对。若调用 $2^{48}$ 覆盖，右端还可换成 $1/(3\cdot 2^{48}d_0)$。

对每个固定 $s>0$，
$$
 \boxed{\displaystyle
 \lim_{N\to\infty}\Pr_Y\{S_N\le-s\sqrt N\}
   =p\Psi(s)+\sum_{C\in\mathcal C}d(C)\Psi(s/\gamma_C).}\tag{1044}
$$
$\mathcal C$ 只计额外周期分量，$p=d(C_1)$。即使逃逸轨道高度增长得比任何幂次都慢，它在这半轴的极限贡献也为零。公式只对固定正 $s$ 作断言，不能把 $s$ 直接设成零而不查边界。

## 1　负偏差强制已经遇到入口

由实际乘积对数式，
$$
 -S_N=\frac{2}{\ln3}
       \left(\ln x-d_0N-\ln(T^N x)+\Delta_N(x)\right).
$$
若 $\tau\ge N$，由 (662) 整段修正至多 $C_\mu$，所以 $-S_N\le C$。这已经排除其对固定正 $s$ 的贡献。若 $\tau=N-j<N$，记 $b=\psi(x)$。此时
$$
 -S_N=\frac{2}{\ln3}
   \left(\ln x-d_0N+\Delta_{\tau}(x)
             +\Delta_j(b)-\ln T^j b\right),\qquad
                  0\le\Delta_\tau(x)\le C_\mu .
$$
在除去 $x<Y/N$ 的比例 $O(1/N)$ 后，$\ln x-d_0N=O(1+\ln N)$。对每个固定周期分量中的固定 $b$，有
$$
 -S_N=\gamma_C j/\kappa+O_b(1+\ln N),
$$
因为进入环之前只花固定时间，任意整圈修正为 $\ell_C d_0\gamma_C$，末点高度有界。对逃逸分量，前 $j$ 个输入彼此不同，所以 $\Delta_j(b)\le(1+\ln(j+1))/3$，且 $-\ln T^j b\le0$，不会有要求的负偏差。

## 2　先固定入口，再放开

对固定的周期入口，上式把事件夹在 $j\ge\kappa s\sqrt N/\gamma_C\pm O_b(1+\ln N)$ 的两条半直线之间。用 (1040) 取该单点，得极限 $\nu(b)\Psi(s/\gamma_C)/d_0$。对所有未处理入口的总量，(1040) 取 $r_b=1$ 或 $\infty$ 即能一致控制。先截有限集，后放开，由 $\nu(C)=d_0 d(C)$ 得 (1044)。不需要提前知道周期个数，也没有对某个越来越长的周期使用固定周期余项。

记 $\mathcal B_N(s)=2^{-N}\#\{w\in\{0,1\}^N:2|w|_1-N\le-s\sqrt N\}$。由二项式中央极限或 (901) 截窗求和，$\mathcal B_N(s)\to\Psi(s)$。因而
$$
 \boxed{\begin{aligned}
 (1-p)\big[\Psi(s)-\Psi(s/\gamma_*)\big]
 &\le\lim_N\left[\mathcal B_N(s)-\Pr_Y\{S_N\le-s\sqrt N\}\right]
       \le(1-p)\Psi(s),\\
 [\text{式 (221) 消失}]
 &\iff\limsup_N\Pr_Y\{S_N\le-s\sqrt N\}\ge\Psi(s).
 \end{aligned}}\tag{1045}
$$
只需一个指定 $s>0$，例如 $s=1$。由 (1043)，中括号是严格正数。使用的是**实际整数样本的下界**。把其后续位直接视作二项式，等于事先把 (1045) 中待证的下界写入模型。

特别地，若先取 $N$ 的极限再令 $s\downarrow0$，(1044) 的右端趋于所有周期分量密度之和的一半。反向让 $s$ 增大，则额外环的比例相对主环的正态尾迅速衰减。[下页](negative-ratio.md) 将这两个极限中的后一种合成一列普通整数试验。
