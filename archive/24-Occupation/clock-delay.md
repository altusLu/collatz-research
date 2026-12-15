# XXIV　T405　把首达主环和首达入口相减，缺额正比于一段累计未达权

[总览](README.md) · [入口的单格误差](clock-quantile.md) · [逆字相对估计](negative-clock.md) · [负尾校准](clock-shift.md) · [平方和上界](clock-energy.md)

本页取 (1059) 的 $0\le q\le C_1\sqrt{t\ln(2+t)}$，$\ln Y=d_0t+a_0q+\theta,\ |\theta|\le C_0$。记
$$
 M=\left\lfloor\frac{t}{\sqrt t+q}\right\rfloor,\quad
 U_M=\sum_{j=1}^M s_j,\quad s_j=\nu\{H>j+1\},\qquad
 W(Y,t)=\Pr_Y\{H\le t\}.
$$
还可直接检查末点。若 $T^t x=2$ 且此前未到 1，则 $H=t+1$。因此实际有
$\Pr_Y\{T^t x\le2\}=\Pr_Y\{H\le t+1\}$。以下同时给两个量的精度。保持 $B=B(t,q)$，对大 $t$ 有
$$
 \boxed{\begin{aligned}
 B&\asymp M p_t(q),\\
 c\,U_M/M&\le
 \frac{\Pr_Y\{\tau\le t\}-W(Y,t)}{B}
            \le C\,U_M/M,\\
 c\,U_M/M-C/M&\le1-W(Y,t)/B\le C(1+U_M)/M .
 \end{aligned}}\tag{1061}
$$
同一末行适用于 $\Pr_Y\{T^t x\le2\}$。区别一个末端格的费用为 $O(1/M)$，不能当作集合完全相同。

## 1　对各个落点只需单格上下界

先说明 $B$ 的大小。二项格从 $q$ 开始向外，每两步的比为 $(t-s)/(t+s+2)$。因此 $0\le i\le M$ 时 $p_t(q+2i)\asymp p_t(q)$，因为 $(qM+M^2)/t=O(1)$。一般 $i\ge0$ 的比至多 $C\exp[-c(qi+i^2)/t]$。按 $q\le\sqrt t$ 或 $q>\sqrt t$ 求和得首行。

取 $D$ 足够大。记 $b=\psi(x)$，$b$ 总在 (662) 所用的 $B_\mu$ 中，下文固定 $3\nmid b,\ b\le t^D$。对 $0\le j\le M$ 及任意 $j\ge0$ 分别有
$$
 \boxed{\begin{aligned}
 \Pr_Y\{\tau=t-j,\ \psi=b\}&\asymp \nu(b)p_t(q)
                      &&(0\le j\le M),\\
 \Pr_Y\{\tau=t-j,\ \psi=b\}
     &\ll \nu(b)p_t(q)\exp[-c(qj+j^2)/t]+t^{-A}/b
                      &&(0\le j\le t).
 \end{aligned}}\tag{1062}
$$
$A$ 为足够大的给定常数，界常数可依赖 $A,D,C_0,C_1$。在第二行允许将区间改成任意 $Z e^{-1}<x\le Z$，其中 $Y t^{-D'}\le Z\le Y$，右端再乘 $Z/Y$，常数允许依赖固定 $D'$。

具体地，取 $N=t+\lceil\kappa q\rceil+1$，$|\ln Y-d_0 N|=O(1)$。故 (1041) 证明中的 $j$ 换成 $N-t+j$。在 $j\le C_2\sqrt{t\ln t}$ 的窗口内，和
$p_t(q)$ 比较的高斯比为
$$
 (1+o(1))\exp\left(-\frac{qj}{\kappa t}
                      -\frac{j^2}{2\kappa^2t}\right).
$$
这是因为 $N-t=O(\sqrt{t\ln t})$，换分母的指数误差为 $O((\ln t)^{3/2}/\sqrt t)$。按 (946)，保留头部求和的系数在两个正常数之间。硬端点误差先按 (1040) 的证明取小于 $t^{-A-D-5}$，故也可逐个 $b,j$ 使用，充分大时小于任一所需下界的一半。由 (665)，单位有 $\nu(b)\asymp1/b$。

上界还可直接对窄区间使用 (1041) 的空头部版。用 $1/Y\le (Z/Y)/x$，由 (667) 对应 $S_{t-j}$ 至多取常数个值，均为 $-q-j/\kappa+O_{D,D'}(\ln t)$。窗口以外先用 [T398 第 1 节](negative-clock.md) 的逐格高斯粗界，把 $C_2$ 取得足够大，便落入 $t^{-A}/b$。仅当 $t-j\gg t$ 才需此估计，因为 $x\le2^{t-j}b$。对整个 $(0,Y]$ 也可先删除 $x<Yt^{-D'}$，令 $D'$ 足够大，再按 $Z/Y$ 的几何级数相加。

## 2　不需要按旋转平均处理不同的后续时限

若 $b>t^D$，由 (665)、(663) 和 $1/Y\le1/x$，全体 $\tau\le t$ 中这部分实际比例以及相应极限权都小于任意指定的 $t^{-A}$，先选大 $A$ 再选 $D$。余下的非单位只沿偶前驱倍增，$x\gg Yt^{-D'}$ 时 $t-j\gg t$，由 (665) 忽略。下文把这些小误差整体取到 $o(p_t(q))$，这是 $q$ 范围的用处之一。

因为 $1\in B_\mu$，故 $H(x)=\tau(x)+H(\psi(x))$，包括无穷值。于是
$$
 \boxed{\displaystyle
 \Pr_Y\{\tau\le t\}-W(Y,t)=
       \sum_{b}\sum_{0\le j\le t,\ j<H(b)}
                        \Pr_Y\{\tau=t-j,\ \psi=b\}.}\tag{1063}
$$
用 (1062)，上下界分别与
$p_t(q)\sum_b\nu(b)\min(H(b),M)$ 同阶。对于上界，只要 $\sum_{j\ge0}\exp[-c(qj+j^2)/t]\ll M$。下界只取开头 $M$ 格。该加权和与 $U_M$ 相差至多 $2d_0$，且 $U_M\ge s_1>0$，例如检查 $7\in B_\mu$ 且 $H(7)>2$，由 (665) 知其权为正。连同 (1059) 就是 (1061)。

$H(x)=t+1$ 的点在 $\tau\le t$ 部分对每个 $b$ 只可能取一个 $j$，用 (1062) 和 $\sum_b\nu(b)=d_0$ 得 $O(p_t(q))$。其余只可能 $\tau=t+1$，用同一单格估计，将 $t$ 改为 $t+1$、$q$ 改为 $q+1$ 即可。这就证明末点在 $\{1,2\}$ 的版本。

当 $q=0$ 并取 $Y=\lfloor(4/3)^{t/2}\rfloor$ 时，只需普通前缀区间的主环频率。相位误差来自全部入口，剩余缺额的两侧估计只需正权和单格正下界。即使 $U_M$ 增长得极慢，也没有用 $M^{-\delta}$ 的小幂误差盖住它。
