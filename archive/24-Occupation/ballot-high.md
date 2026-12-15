# XXIV　T289　把式 (221) 的上界截到任意高度并给出两端误差

[总览](README.md) · [短时钟原量](tilted-bound.md) · [字数主项](ballot-profile.md) · [余数平均](ballot-shell.md) · [有效倒数界](ballot-envelope.md)

仍取 $D=1,\ \mu=1/128,\ \rho=(1-\mu)/\lambda,\ \gamma=1-H_\rho$。记
$$
 Y_m(R)=\sum_{\substack{128<b\le\min(R,2^m),\ 3\nmid b\\ b\in J_m}}\Phi_m(b),
 \quad
 L(R)=R^{-\gamma}(1+\ln R)^{-3/2}e^{-c\ln^2(2+\ln R)},\qquad R\ge128.
$$
这里 $Y_m(R)$ 只读有理数，所有约束见 (716)。下面 $c$ 可减小，$C$ 可增大。

## 1　不把远离位数边界的代表混进边界层

对充分小的固定 $c_0>0$，令 $t_s=\lfloor c_0\ln^2(s+2)\rfloor,\ u_s=\min(t_s,m-s)$，其中 $1\le s\le m$。由 (733)–(744) 有
$$
 \boxed{\begin{aligned}
 \sum_{b\in I_s\cap J_m}1/b
   &\le C(s+u_s)^{-3/2}2^{-\gamma(s+u_s)},\\
 0\le\beta_m-Y_m(R)
   &\le C\big(L(R)+(1+\ln^2(m+2))\pi_m\big).
 \end{aligned}}\tag{745}
$$
首行先将 $J_m$ 放宽为 $J_{s+u_s}$，只数 $b\le2^s$，再用 (738) 及 (743) 估计。若 $u_s=t_s$，对所有 $s\ge\lceil\log_2 R\rceil$ 按几何尾求和得到 $O(L(R))$。若 $u_s=m-s<t_s$，总共只有 $O(1+\ln^2(m+2))$ 档，每档至多 $C\pi_m$。最后用 (710) 及 $3\mid b$ 时 $\Phi_m(b)=2^{-m}/b$。后者总贡献为 $O(2^{-m})$，已被吸收。

边界项的量级不能随意删去。令 $t=\lfloor c_5\ln^2(m+2)\rfloor$，$c_5>0$ 足够小。由 (740) 对最后 $t+1$ 档相加，得到
$$
 \boxed{\displaystyle
 \sum_{\substack{2^{m-t-1}<b\le2^m\\ b\in J_m}}\Phi_m(b)
  =(t+1)(\ln2)\pi_m
       \left(\langle F_\mu\rangle+
                         O(e^{-c\ln^2(2+\ln(m+2))})\right).}\tag{746}
$$
$\langle F_\mu\rangle>0$ 由 (673)。这部分的精确阶不代表全部 $\beta_m$ 的阶。

## 2　只留下一个可任意指定的低区

取 (718) 的 $m=m(n)$，定义 $u=Y_m(R)+C L(R)$。则
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n
 \le u^2+\frac{C(1+m)}n+
   \min\left\{\frac{(nu+C)^2}{102225496\,n},\
                          C n u^{21/10}\right\}.}\tag{747}
$$
因为 $n^2(1+\ln^2(m+2))\pi_m=O(1)$，(745) 的边界项可与 (718) 的时间误差一同吸收。回访项也允许用真实 $z$ 代替 $u$，无额外周期时可删去。

特别令 $r_m$ 是 $128<b\le2^m,\ b\in J_m,\ 3\nmid b$ 中最小者，空集取无穷。对有限 $r_m$ 可取 $R=r_m-1$，此时 $Y_m(R)=0$，而 $\beta_m\ge c/r_m$。后者来自 (710) 的一致收敛与单位下界，有限个短层用全偶逆字补足。空集时 $\beta_m=O(2^{-m})$。所以若 $r_m$ 沿一列趋无穷，(745) 先给 $z=0$，再由 (708)–(711) 排除额外周期，原量即消失。反过来，任何固定的永久单位代表都会使 $r_m$ 最终有界。

**仍待证明的是真实 $r_m$ 无界。** 上界 (747) 允许低区 $R(n)$ 以任意慢的速度趋于无穷。只有有限范围的查验时，$L(R)$ 仍是固定数，不能把它当成趋零误差。
