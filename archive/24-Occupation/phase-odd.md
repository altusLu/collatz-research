# XXIV　T369　等权完整区间只数末点奇数，仍能检出每一个固定非主分量

[总览](README.md) · [两批逆源](phase-split.md) · [模 4 版本](phase-energy.md) · [定量形式](phase-gap.md)

令 $N=\lfloor\beta l\rfloor,\ m=\lfloor\sqrt{N/2}\rfloor$，也可以取任意满足 $|N-\beta l|\le C_0$ 的整数时刻。取
$$
 \boxed{\begin{aligned}
 P_l&=\frac1{2^l}\#\{1\le x\le2^l:T^N x\ {\rm 奇}\},\qquad V_l=2P_l-1,\\
 c\sum_{H(b)=\infty}\frac{\nu(b)}{b^2}
        &\le\liminf_l V_l\le\limsup_l V_l\le \frac{3\kappa}{2} z,\\
 [\text{式 (221) 消失}]
     &\quad\Longleftrightarrow\quad\liminf_l P_l\le\tfrac12
       \quad\Longleftrightarrow\quad P_l\longrightarrow\tfrac12 .
 \end{aligned}}\tag{954}
$$
与 (941) 不同，这里对每个起点的计数都是 1。与 (950) 不同，这里没有用下一个奇偶位。最需要的第一行奇数比例的**上界**仍未得到。

## 1　哪个地方要用实偏移

在 (945) 中将 $\omega$ 换成 $\sigma$，左侧换成 $V_l$。该证明的入口前部分已对单个符号成立，入口后可以乘任何有界函数。故只要逐个 $b$ 研究正项
$\nu_{b,w}g(j/m)$ 乘 $v_j(w)\sigma(T^j b)$ 的和。相位由 (951) 的 $\alpha=3\cdot2^N/Y$ 给出，$Y=2^l$。同一个 $j,b$ 的后续奇偶位与头部 $w$ 无关。

置 $e_j=1_{\{T^j b\ {\rm 奇}\}}$，$c_j=c(v_j(w))$。由 (942) 开始处的旋转恒等式，逐项有
$$
 \boxed{\displaystyle
 v_j(w)\sigma(T^j b)
  =2(v_{j+1}(w)-v_j(w))+4(e_j-c_j)+2M_j(w),}\tag{955}
$$
其中 $M_j$ 用 (952) 中的 $d_j=e_j$。第一项沿任一时段只留下有界端点。第二项与起点真实高度的关系为
$$
 \sum_{j=1}^u(e_j-c_j)=
 \frac{\ln(T^{u+1}b/Tb)-\Delta_u(Tb)}{\ln3}+O(1).
$$
若 $b$ 在逃逸分量，$T^j b\to\infty$，逐步修正趋零，故 $\Delta_u(Tb)=o_b(u)$。对数比下界为 $-\ln(2b)$。用 (953) 和 (955) 得
$$
 \liminf_{u\to\infty}\frac1u
   \sum_w\nu_{b,w}\sum_{j=1}^u v_j(w)\sigma(T^j b)
                \gg \nu(b)/b^2
$$
对 $\alpha,K$ 一致。高斯权不增，用 Abel 求和即可将 $1/u$ 的初段平均换成 $m^{-1}g(j/m)$ 加权总和，极限下界再乘 $\kappa$。特别地，这里允许逃逸高度增长得任意慢。

## 2　额外周期和主环不能沿用逃逸的误差

若最终进入长 $q$、有 $a$ 个奇输入的环，每个模 $q$ 的时刻类上，$v_j$ 都按无理步长 $-q\theta$ 旋转。由 (953) 的网格论证和分段求和，在任一初相下平均都趋于 $\int v\,d\mu=2/\ln3$，且对初相一致。因此
$$
 \lim_{m\to\infty}\frac1{2m}\sum_w\nu_{b,w}
             \sum_{j\ge1} g(j/m)v_j(w)\sigma(T^j b)
           =\frac{\kappa\nu(b)}{\ln3}\left(\frac{2a}q-1\right).
$$
进入环前只有固定多个位置。主环 $q=2,a=1$，结果是零。额外周期上奇输入至少 3，对一整圈用 $1\le(10/3)^a2^{-q}$，所以括号至少 $2\ln2/\ln(10/3)-1>0$。没有把单个主环相位的末点当作奇偶等概率。

每个 $b$ 的加权项绝对值被 $(3\kappa/2+O(1/m))\nu(b)$ 控制，入口总权有限。截有限批后取下极限，再令所截尾趋零，得到 (954)。由 (664) 永久非主质量恰为 $z$，若正则某个有限的 $b$ 有正权。此处不用具体的环长下界、固定低区覆盖或外部间距定理。对偏移 7237，额外零分环的奇输入比例可以恰为一半，且经过 1 的分量最终也不走 $1,2$ 交替，故这一论证不能原样套用。
