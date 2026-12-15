# XXIV　T413　提前到达的比例很小时，入口前的有符号均值也按该比例缩小

[总览](README.md) · [一致界](stopped-sign.md) · [二项分母](clock-quantile.md) · [负尾时段](early-sign.md)

沿用 (1084)。$d_0=\ln(4/3)/2,\ a_0=\ln3/2,\ \kappa=a_0/d_0$。记
$$
 \boxed{\begin{aligned}
 c_\mu^*&=\frac1{d_0}\int_{\mathbb R} G_\infty(w)\,dw,\qquad
 \mathbb E_Y S_\tau\ \longrightarrow\ c_\mu^*,\\
 \mathbb E_Y S_{t\wedge\tau}
   &=(c_\mu^*+o(1)) B(t,q)
       \quad\left(\ln Y=d_0t+a_0q+\theta,\quad |\theta|\le C_0\right).
 \end{aligned}}\tag{1085}
$$
第二行如 (1059)，$0\le q\le C_1\sqrt{t\ln(2+t)},\ q\equiv t\bmod2$，$B(t,q)=\sum_{s\le-q}p_t(s)$，$\mathbb E_Y$ 取整数 $1,\ldots,\lfloor Y\rfloor$ 等权。积分绝对收敛，未要求常数非零。第二行左边包括**尚未到达入口**的全部样本。它不是在事件 $\tau\le t$ 上取的条件均值。

## 1　整条时间轴

由 (1082) 和固定起高下辅助游走趋向负无穷，$\mathsf P^j F_\infty(u)\to0$。可用 (1084) 后的指数矩直接证明。于是
$$
 F_\infty(u)=\sum_{j\ge0}\mathsf P^j G_\infty(u),\qquad
 W(v)=\sum_{r\in\mathbb Z}G_\infty(v+r\ln3),\qquad
 \overline W=\frac1{\ln3}\int_{\mathbb R}G_\infty(w)\,dw .
$$
$W$ 是有界、黎曼可积的周期函数。紧区间只涉及有限个实际起点，因而截断后的函数只有有限个跳跃，截断尾一致趋零。第 $j$ 项的取样点正是 $w=u-j\ln2+r\ln3$，概率为 $p_j((w-u+d_0j)/a_0)$。

先把 $w$ 限制在 $[-1,D]$ 内，超出部分由 (1084) 后的单位区间计数一致控制。记 $J=u/d_0$，在 $|j-J|\le A\sqrt J$ 且 $w$ 在以上紧区间时，用 (901) 和相邻比或阶乘展开，
$$
 p_j((w-u+d_0j)/a_0)=
   \frac{2+o(1)}{\sqrt{2\pi J}}\exp\left(-\frac{(j-J)^2}{2\kappa^2 J}\right).
$$
只在合格的格上使用。以外的总和在 $A\to\infty$ 时一致趋零。事实上
$p_j(s)\le C j^{-1/2}e^{-s^2/(2j)}$ 对所有 $j\ge1$ 成立。$|s|\le j/2$ 时由二项熵下界 $s^2/(2j^2)$ 及阶乘界，外侧的熵不等式多出严格的固定余量，能吸收平方根。故在 $J/2\le j\le2J$ 有可求和的高斯尾，其余有指数尾。

因 $\ln2/\ln3$ 无理，沿 $u-j\ln2$ 对 $W$ 或其紧支撑截断的周期和作长段平均，误差对起始相位一致趋零。对任一非零整数频率，这是有限几何级数除以段长。连续函数用三角多项式逼近，有限个跳点以积分差任意小的连续上下界夹住，再用一致尾。对上述高斯权，将窗口切成有限个等比例小段，先取长段极限再缩小网格即可。故极限为 $2\kappa\overline W=c_\mu^*$。

## 2　在提前尾上保留相对阶

取 $M=t/(\sqrt t+q)$。按 (1084) 写 $i=t-j$，令 $w=\theta+i\ln2+r\ln3$，格上的概率为 $p_{t-i}(-q-i/\kappa+(w-\theta)/a_0)$。只取 $w\le t^{1/8}$。其余部分按单位区间总计，衰减快于任意负幂，可以除以 $B(t,q)$。对 $1\le i\le t/2$，有
$$
 \boxed{\begin{aligned}
 \frac{p_{t-i}(-q-i/\kappa+(w-\theta)/a_0)}{p_t(q)}
 &\ll e^{-c(qi+i^2)/t},\\
 &= (1+o(1))\,e^{-qi/(\kappa t)-i^2/(2\kappa^2t)}
                                  \quad(i\le A M,\ |w|\le D).
 \end{aligned}}\tag{1086}
$$
首行用上节的全格上界和 $p_t(q)\asymp t^{-1/2} e^{-q^2/(2t)}$。平移 $O(t^{1/8})$ 的线性项由 $qt^{-7/8}=o(1)$ 和 $i^2/t$ 的一小部分吸收。$i>t/2$ 同样给指数小的总和，包括 $t-i=0$ 时不可能入格的情形。次行在固定 $A,D$ 时用阶乘展开，换分母的误差 $O_A((q+\sqrt t)^2/\!t^{3/2})=o(1)$，四次余项也一致趋零。

因此 $i>A M$ 及 $w>D$ 的费用除以 $M p_t(q)$ 后，在 $A,D\to\infty$ 时趋零。在紧区间上把 $G_i$ 换成 $G_\infty$ 只涉及有界个 $i$，总费用 $O_D(p_t(q))$。最后
$$
 \boxed{\displaystyle
 \sum_{i\ge1}e^{-qi/(\kappa t)-i^2/(2\kappa^2t)}
        \ \sim\ 2\kappa\frac{B(t,q)}{p_t(q)} .}\tag{1087}
$$
确实右侧的二项比值和在第 $h$ 格等价于
$\exp(-2qh/t-2h^2/t)$，一致于 $0\le h\le AM$，其余用 (1061) 后的相邻比界。两组单调权均与积分差 $O(1)$，以 $i=2\kappa h$ 换元即得。带权旋转同第 1 节，或对单调权作分部求和。故主项为 $2\kappa\overline W B(t,q)$。将分母换为 $\lfloor Y\rfloor$ 的误差可以忽略，证得 (1085)。以上无须给无理旋转指定数值化的收敛速度。
