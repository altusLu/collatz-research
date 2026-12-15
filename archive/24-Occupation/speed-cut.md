# XXIV　T392　截到临界高度以下，只留奇步偏多的实际起点，仍控制原平方和

[总览](README.md) · [删源不等式](speed-energy.md) · [首次访问的实修正](sharper.md) · [高源](source-exponent.md) · [奇步数读出未达尾](speed-count.md)

令 $A_n(x)$ 为前 $n$ 步奇输入总数，$d_0=\ln2-\tfrac12\ln3$。选一个固定数 $10^{-14}\le\rho<1$，例如 $1/16$。给定 $w\ge0$，只保留下列有限源，不需要先识别入口或周期。
$$
 \boxed{\begin{aligned}
 D_n(x)&=d_0 n-\ln x,\\
 X_{n,w}&=\{x\ge1:D_n(x)\ge w,\quad
    (A_n(x)-n/2)\ln3>\ln2+(1-\rho)D_n(x)\},\\
 F_{n,w}&=\sum_{y=3}^{2^n}
     \left(\sum_{\substack{x\in X_{n,w}\\T^n x=y}}\frac1x\right)^2 .
 \end{aligned}}\tag{1022}
$$
**原平方和的单侧界。** 对 $n\ge1,\ w\ge0$，有
$$
 \boxed{\displaystyle
 0\le \mathcal E_n(2^n)-F_{n,w}
   \le \mathcal E_n-F_{n,w}
   \le C(\sqrt n+w)\left(1+\frac{\mathcal E_n}n\right).}\tag{1023}
$$
从而对任意 $w=w_n=o(n)$，
$$
 \boxed{\begin{aligned}
 \mathcal E_n&\le(1+O(n^{-1/2}+w/n))F_{n,w}+O(\sqrt n+w),\\
 [\text{式 (221) 消失}]&\ \Longleftrightarrow\
          \liminf_n F_{n,w_n}/n=0 .
 \end{aligned}}\tag{1024}
$$
从 (1023) 移项即得。这里 $\mathcal E_n$ 包含所有 $y\ge3$，左侧仅需有限末点表。因为 $T^n x+1\le(3/2)^n(x+1)$，且 $d_0+\ln(3/2)<\ln2$，充分大 $n$ 时所有保留源的像都不超过 $2^n$。有限小 $n$ 可统一增大常数。

例如 $w=\sqrt n\ln(n+1)$，只需 $x\le (4/3)^{n/2}(n+1)^{-\sqrt n}$，奇步数还要在半数以上多出至少 $(1-\rho)\sqrt n\ln(n+1)/\ln3$。若取 $w=0$，加性误差只有 $O(\sqrt n)$，同时保留相对误差项，不能在可能有额外周期的情形将相对误差改写为同量级的加性误差。

## 1　检验直线来自实数乘积

第二个条件等价于
$$
 3^{A_n(x)}x/2^n>2e^{-\rho D_n(x)} .
$$
设 $y=T^n x\ge3$，$\tau_\mu(x)=t=n-j,\ b=\psi_\mu(x),\ 1\le j\le n$。先证
$$
 D_n(x)\ge\max\{w,0.9 d_0 j\}\quad\Longrightarrow\quad x\in X_{n,w}.
$$
若这是首次到 $y$，由 (399)
$$
 3^{A_n}x/2^n=y e^{-\Delta_n}\ge 3e^{-\Delta_n}
          >3\cdot81/121>2.
$$
若不是首次到 $y$，则 $y$ 属于额外环，整条路径在 $Y=2^{48}$ 以上。到 $b$ 是首次，(399) 给 $\Delta_t<0.147$，以后即使反复绕圈，$\Delta_j(b)\le j/(3Y)$。于是
$$
 \ln y-\Delta_n>\ln2-j/(3Y)
         \ge \ln2-\rho D_n(x)
$$
用 $1/(3Y)<0.9\cdot10^{-14}d_0$。这一步没有把互异点修正套到整条重复轨道。(399) 与低位覆盖均在库内，若只要 (1023) 量级，也可换用下方的较粗方案。

## 2　删掉的入口权符合 (1019)

由 (667)，$s=2A_t-t$ 时，
$$
 D_n(x)=d_0 j-\ln b+\tfrac12s\ln3+\Delta_t,\qquad\Delta_t\ge0 .
$$
对 $j<w/(0.9d_0)$ 直接用 (665) 的上界。其余 $j$ 若删掉仍通往 $y\ge3$ 的源，就有 $D_n(x)<0.9d_0j$。若 $\ln b\ge0.05 d_0 j$，按 (663)、(665) 在这些大 $b$ 上对 $j$ 求和只花常数。其余必须 $s<-0.1d_0j/\ln3$。

由 [T350](center-row.md) 第 1 节的整轴卷积，$\sum_s s^2 h_{t,b}(s)\ll(t+1)/b$。确实 $p_t$ 的二阶矩为 $t$，在第 $i$ 项平移 $|l|\le i$ 后至多为 $t+i^2$，乘 $\|\epsilon_{i,b}\|_1$ 后可和，$t=0$ 直接成立。切比雪夫不等式和总量上界给每个 $b$ 的删去量至多 $C b^{-1}\min(1,n/j^2)$。对单位入口以 (665) 换成 $C\nu(b)\min(1,n/j^2)$，非单位入口全部时间的权重和由 (665)、(663) 有界。故 (1019) 可取
$$
 G_j=C\left(1_{\{j<w/(0.9d_0)\}}+\min(1,n/j^2)\right),
 \qquad D=C'(\sqrt n+w).
$$
由 (1020) 证毕。这里的 $\sqrt n$ 来自对临界时钟波动的累加，整个证明没有对入口后续奇偶进行抽样。

## 3　不使用大规模低位筛查的版本

若只求固定 $\rho=3/4$，可以连 (399) 与 $2^{48}$ 覆盖都不用。此时 $T^j b\ge3$ 强制全部 $j$ 步输入至少为 3，故
$$
 y\le b(10/3)^{A_j(b)}2^{-j}.
$$
由 $y\ge1$ 有
$$
 A_j(b)-j/2\ge\left(\frac{\ln2}{\ln(10/3)}-\frac12\right)j
                                  -\frac{\ln b}{\ln(10/3)} .
$$
当 $\ln b\le c j$ 且 $|s|\le c j$，小的固定 $c>0$ 下有 $D_n(x)=d_0j+O(cj)+O_\mu(1)$，而
$(A_n-n/2)\ln3\ge(0.075\ln3-O(c))j$。因 $0.075\ln3>d_0/4$，对足够大的 $j\ge2w/d_0$ 两项条件都成立。其余小 $j$、大入口和双侧偏差照第 2 节估计。所以这个版本仅需 (662)–(665) 和二阶矩。偏移 $7237$ 的 119 环有一半奇输入，$10/3$ 这项实数上界对该系统失效。

**仍缺的估计。** (1024) 允许去掉临界高度及以上的全部源，甚至向下移动任意次线性对数距离。剩下的是实际整数中奇步数高于随 $\ln x$ 变化的直线、且在同一末点相碰的部分。若有一个固定非主分量，入口后积累的偏差本来就会使这些起点通过第二道条件。仅凭完整字的二项尾不能把 $F_{n,w_n}$ 压成 $o(n)$。
