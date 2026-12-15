# XXIV　T352　原平方和由一个时刻、一个固定目标的倒数和控制

[总览](README.md) · [单格算术和](center-mass.md) · [投影与环](deficit-square.md) · [长尾强度](center-tail.md) · [数值核对](center-check.md)

这是本轮从式 (221) 直接读上界的入口。记
$$
 C_m=\frac{4^m}{\binom{2m}{m}}
     \sum_{\substack{(4/3)^m/2<x\le(4/3)^m\\ T^{2m-2}x=4}}\frac1x,\qquad
 d_0=\frac{\ln(4/3)}2,\qquad D_m=(d_0-C_m)_+ .
$$
**不得**将固定目标 4 换成已经处在主环上的 1 而保留旧时钟。$D_m$ 在全层求和后才取正部。令 $F_m$ 如 (903)，$z=d_0(1-p)$，置
$$
 G_m=D_m+C\left(\sqrt{D_m/m}+1/m\right),\qquad
 L_m=D_m+C/m .
$$
$C$ 在不同位置可取充分大的绝对常数，$\ell_*=102225496$。对任意 $n,m\ge1$ 有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C(1+\sqrt{mD_m})+n G_m^2\\
 &\quad +\min\left\{\frac{(nL_m+C)^2}{\ell_*},
                             C n^2 L_m^{21/10}\right\}.
 \end{aligned}}\tag{907}
$$
首行是暂态及周期去均值部分的界。最后一项仍包含可能的额外周期，不能直接将它并入 $o(n)$。

## 1　将中心格误差放在平方之前

(903)、(906) 给出
$$
 z\le L_m,\qquad F_m-z\le 2D_m+C/m,\qquad F_m\le G_m.
$$
设 $s_j=\nu\{H>j+1\}$。对有限 $H>j+1$ 有
$1-e^{-H^2/(4\kappa^2m)}\ge 1-e^{-(j+1)^2/(4\kappa^2m)}$。去掉永久项以后得到
$$
 \boxed{\begin{aligned}
 s_j&\le F_m+\frac{F_m-z}{e^{(j+1)^2/(4\kappa^2m)}-1},\\
 \sum_{j=1}^n s_j^2&\le nF_m^2+C\sqrt{m(F_m-z)}
                 \le n G_m^2+C(1+\sqrt{mD_m}) .
 \end{aligned}}\tag{908}
$$
首行的第二项至多 $4\kappa^2m(F_m-z)/(j+1)^2$。因 $0\le s_j,F_m\le d_0$，平方差的正部至多 $C\min(1,m(F_m-z)/(j+1)^2)$。在 $j=\sqrt{m(F_m-z)}$ 处分段求和。直接把前 $\sqrt m$ 个时刻都以常数估计会丢失 $F_m-z$ 带来的节省。

由 (681)–(683)，原量至多 $C+\sum_{j\le n}s_j^2$ 加环均值项。后者按 $nz+O(1)$ 或 $C+Cn^2z^{21/10}$ 估计。代入 (908) 就是 (907)。这里用于放大的是较小的 $L_m$。若不用任何具体环长和双对数间距，只保留第一种环上界并把 $\ell_*$ 取成 1，证明仍成立。

## 2　只查不超过原预算的一层

取 $n\ge2,\ m=\lfloor n/2\rfloor$，(907) 给出
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}{n}
 &\le \frac{\mathcal E_n}{n}
 \le D_m^2+C\left(\sqrt{D_m/n}+1/n\right)
        +\min\left\{\frac{(nD_m+C)^2}{\ell_* n},\
                                    CnD_m^{21/10}+C/n\right\},\\
 \mathcal E_n&\le C(1+n^2 D_m^2).
 \end{aligned}}\tag{909}
$$
这里 $D_m$ 有界，故 $G_m^2-D_m^2\ll \sqrt{D_m/m}+1/m$，且 $n m^{-21/10}\ll1/n$。第二行只用第一种环上界及 $\sqrt u\le1+u^2$，不要求 $\ell_*>1$。所测初值低于 $2^{0.208n}$，至多走 $n-2$ 个快捷步。即使用最朴素的算法，也无需对原来每个末点分别生成原像。

因此
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \quad\Longleftrightarrow\quad
 \limsup_{m\to\infty}
 \frac{4^m}{\binom{2m}m}
   \sum_{\substack{(4/3)^m/2<x\le(4/3)^m\\T^{2m-2}x=4}}\frac1x
      \ge\frac{\ln(4/3)}2 .}\tag{910}
$$
由 (903)，该上极限恰为 $d_0p$。若它达到右侧，则先得 $z=0$，(907) 原证明中环分量质量为零，整项可删或仅留常数。再用 (908) 得消失。反向由 (220)–(221) 或 T110。若只希望在 (909) 中直接代速率，则 $D_m=o(m^{-10/21})$ 足够。若只用第二行，$D_m=o(m^{-1/2})$ 足够。二者均比 (910) 要求的极限更强。

**没有证明 (910) 右侧。** (903) 允许中心行在未知常数 $d_0p<d_0$ 附近稳定。观察到舍入后接近 $d_0$、某一层超过它，或证明 $C_m$ 有极限，都不能补上该缺口。
