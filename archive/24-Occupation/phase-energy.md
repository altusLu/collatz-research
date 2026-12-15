# XXIV　T367　式 (221) 可在原步数内只查一次等权模 4 计数

[总览](README.md) · [相位余量](phase-score.md) · [真实整数相位](phase-bits.md) · [原式](../22-Balance/limits.md) · [第 XIV 轮末段](../14-Variance/mod4.md)

令
$$
 d_0=\tfrac12\ln(4/3),\quad \beta=\ln2/d_0=4.81884\ldots,\quad
 N=\lfloor\beta l\rfloor,\quad Y=2^l,\quad m=\lfloor\sqrt{N/2}\rfloor .
$$
从 $1,\ldots,2^l$ **全部**正整数出发，只读取同一个快捷时刻 $N$ 的末点模 4。定义整数差的等权平均
$$
 \boxed{\displaystyle
 \Omega_l=\frac{
    \#\{x\le2^l:T^N x\equiv3\bmod4\}
    -\#\{x\le2^l:T^N x\equiv0\bmod4\}}{2^l}.}\tag{947}
$$
没有时间窗口求和，没有按分量、入口或首次时刻选择样本。其余数号与 (22) 正号一致。下文 $z=d_0(1-p)$，$p$ 为主分量自然密度。

## 1　先给出方向和尺度

令 $g$ 如 (945)，$R_m=\sum_{j\ge1}g(j/m)s_j,\ s_j=\nu\{H>j+1\}$。则
$$
 \boxed{\begin{aligned}
 \tfrac{11}{100} R_m-C\ln(2+m)&\le m\Omega_l
                                \le\tfrac32R_m+C\ln(2+m),\\
 \tfrac{11\kappa}{100}\, z\ \le\ \liminf_l\Omega_l
 &\le\limsup_l\Omega_l\ \le\ \tfrac{3\kappa}{2}\,z .
 \end{aligned}}\tag{948}
$$
对 (945) 中给定的 $b,w$，用 (942) 的每个初段和，再对不增的 $g(j/m)$ 作 Abel 求和。$\min(k,H(b))$ 与 $\sum_{j=1}^k 1_{\{H(b)>j+1\}}$ 差至多 2，且 $\sum_w\nu_{b,w}=\nu(b)$。按 $b$ 求和后 $\ln(2b)$ 只有常数费用。除以 2 得首行。$s_j\downarrow z$ 和 $\int_0^\infty g=\kappa$ 给次行。两个系数不同，不要求未解决的轨道在长段上有固定的奇偶比例。

## 2　同一步数给原平方和上界

取 $D_l=(\Omega_l)_+$，$\epsilon_m=\ln(2+m)/m$，$c_g=\int_0^1g$。由 $s_j$ 不增及 (948)，
$$
 z\le\frac{100}{11\kappa}D_l+C\epsilon_m,\qquad
 s_m\le\frac{100}{11c_g}D_l+C\epsilon_m .
$$
用 (681)–(683)，对任意 $n\ge m$ 有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le\left(\frac{100}{11c_g}D_l+C\epsilon_m\right)^2+
          C\frac{m+1}n\\
 &\quad+\min\left\{
 \frac{\left(n(\frac{100}{11\kappa}D_l+C\epsilon_m)+C\right)^2}{102225496\,n},\
           Cn(D_l+\epsilon_m)^{21/10}\right\},\\
 \frac{\mathcal E_N(2^N)}N
 &\ll D_l^2+N D_l^{21/10}
               +N^{-1/20}\ln^{21/10}(2+N).
 \end{aligned}}\tag{949}
$$
前 $m$ 个 $s_j$ 用总质量，此后用 $s_m$。这里观察 $N$ 步的同一批整数就给 $n=N$ 的上界，最大初值是 $2^l<2^{0.208N+1}$。若要对每个 $n$ 保留步数预算，可改取 $l=\lfloor n/\beta\rfloor$，所读的 $N\le n$ 且只差常数。末行的明确速率用了 (683)。若不用该式，首行的第一种周期项仍有效，分母 102225496 还可改为 1。

## 3　不必先证明幂次速率

$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \quad\Longleftrightarrow\quad\liminf_l\Omega_l\le0
 \quad\Longleftrightarrow\quad\Omega_l\longrightarrow0 .}\tag{950}
$$
由 (948) 及 T110。具体地，若有趋近零或更小的子列，先得 $z=0$，没有额外周期，(949) 的最小值才可以删掉。反过来 (948) 两端归零。不能只从 $D_l=o(1)$ 形式代入 $N D_l^{21/10}$。这个等价判据不依赖周期长度间距、(399) 的低区常数或外部文献。

**核心缺口还在。** 已证的是任一固定非主分量会造成同刻模 4 计数的正偏差。仍须给 (947) 的反向上界，哪怕只在一个无穷子列上。直接用前 $l$ 位的双射把第 $N$ 步也算作公平，会恰好抹去 (948) 中未知的 $z$。
