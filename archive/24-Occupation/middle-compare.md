# XXIV　T532　把逃逸用的整数列和回访用的截距分别代回原量

[总览](README.md) · [原上界](middle-bound.md) · [整数列](middle-trits.md) · [未扣尽的质量](middle-loss.md) · [两套余数](middle-carry.md)

用 (1414)、(1420)、(1427) 的非负量。这里的 $D_m^-$ 和 (1394) 中逐点的 $D_m^+(y)$ 含义不同。对所有 $M\ge m\ge1$，
$$
 \boxed{\displaystyle
 F_m\ll D_m^-+\rho_M+\frac1m .}\tag{1430}
$$
这个不等式是在同一批入口上作出了选择。仅知道各自极限不能推出它。

## 1　由真实损失时刻而非每步平均决定

若 $H(b)\le m$，置 $t=H(b)$，否则置 $t=m$。对有限主环到达段有 $u_t(b)\ge e^{-0.379}$，即使 $t<H(b)$。若 $u_t<1/4$，则 $H(b)=\infty$、$t=m$，且 $b$ 已通往非主环，由 (1380) 或 (399)。在 (1420) 只用 $i\le m$ 即得到该 $b$ 的贡献至少为 $(1-G(1))B_m(b)\ge(1-G(1))\nu'(b)/2$。这批全部交给 $\rho_M$。

若 $u_t\ge1/4$，在 (1427) 对 $b$ 的括号中只保留 $u_\infty$ 和 $i>t$ 的损失，系数总和为 $u_t$。对每个这样的 $i$，
$$
 \boxed{\displaystyle
 (s_i(b))_+\ge c_1 t-C\ln(2b),\qquad
 G\big((s_i(b))_+/m\big)\ge c G\big(H(b)/(\kappa m)\big)
                               -C\ln(2b)/m.}\tag{1431}
$$
若 $i<H$ 且 $T^i b\ge3$，用 (1397) 的线性下界；其余情形只要 $H<\infty$，用 $a s_H=d_0H-\ln b-\Delta_H$、$|s_{H-1}-s_H|\le1$ 和主环交替。再用 $G(v)\asymp \min(v,1)$ 对 $v\ge0$ 及 $t=\min(H,m)$。对 $u_\infty$ 的因子 1，第二式同样有效。由 $d_-(b)\asymp \nu'(b)$ 和 (1355)，这批的总量由 $D_m^-+O(1/m)$ 的常数倍控制，证得 (1430)。

## 2　保持单边符号

取 $m=\lceil\sqrt n\rceil$、$M\ge2N_0(n)$，则
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
  \ll \frac1n+\big((W_m^0)_+\big)^2
                 +n\big((R_M^0)_+\big)^{21/10}.}\tag{1432}
$$
由 (1422)–(1423)，先用 $1/n+F_m^2+n\rho_M^{21/10}$。代入 (1430) 后，$\rho_M^2\le 1/n+n\rho_M^{21/10}$，只需按 $\rho_M\le n^{-1/2}$ 与否分开。最后用 (1418)、(1427)，两边都只在取完整行的和以后取正部。

若已排除额外环，(1432) 对所有 $n$ 的右侧只要 $W_{\lceil\sqrt n\rceil}^0$ 一列，完全不需要计算截距。该列可以只用模 $3^{m^2}$ 的加法、乘法和逆元生成，每一项再查模 4。若尚未排除周期，省掉最后一项会违反 (1429) 的适用范围。
