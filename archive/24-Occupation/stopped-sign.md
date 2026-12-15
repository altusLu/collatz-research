# XXIV　T412　等权起点走到入口或任意时限，奇偶总分的均值一致有界

[总览](README.md) · [区间递推](clock-recursion.md) · [速率入口](rate-gate.md) · [均值的首项](stopped-constant.md) · [去掉截停](ordinary-sign.md)

取 (662) 的任一 $\mu$，记 $B=B_\mu,\ \tau=\tau_\mu,\ b=\psi_\mu(x)$，$\sigma(x)=2(x\bmod 2)-1$，$S_t(x)=\sum_{0\le i<t}\sigma(T^i x)$。本页证明
$$
 \boxed{\displaystyle
 \sup_{Y\ge1,\ 0\le t\le\infty}
     \left|\frac1{\lfloor Y\rfloor}
             \sum_{x\le Y}S_{t\wedge\tau(x)}(x)\right|<\infty.}\tag{1082}
$$
$t$ 取非负整数或无穷。这里绝对值在所有整数求和之后。另一方面，$\tau$ 具有平方根量级的时间涨落，不能对每个起点先用绝对值再求同一估计。此前 (777) 的处理对入口前的有符号和付了整个对数时间。

## 1　截停后才是末点函数

记 $f_t(x)=S_{t\wedge\tau(x)}(x)$，$d(y)=3\,1_{\{y\equiv2\bmod3\}}-1$，$\eta(v)=\exp(-c\ln^2(2+v))$。对 $Z\ge1$，一致于 $t$，有
$$
 \boxed{\displaystyle
 \left|\sum_{1\le y\le Z}d(y) f_t(y)\right|\ll Z\eta(\ln Z).}\tag{1083}
$$
取 $a=\lfloor\sqrt{\ln Z}\rfloor$。同 (1056)，删去 $\tau(y)\le a$ 的代价至多 $O(Z^{1-0.04}(1+\ln Z))$，因为 (662) 控制了 $f_t$ 和 $f_{t-a}(T^a y)$ 的大小。若 $t<a$，把整个函数换成 $S_t$。若 $t\ge a$，则替换为 $S_a(y)+f_{t-a}(T^a y)$，约定 $\infty-a=\infty$。在 $3\cdot2^i$ 的完整块上，$d(y) S_i(y)$ 的和为零，余块花 $O(a2^a)$。这里用 $S_i$ 由模 $2^i$ 决定，且 3 与 $2^i$ 互素。

只剩 $f_{t-a}(T^a y)$，末点至多 $2^a Z$，在此范围函数的绝对值至多 $C_\mu(1+\ln Z)$。按 [式 (1056) 的逐列证明](clock-recursion.md) 使用 (582)，并把这个对数吸收到较小的 $c$，即得 (1083)。$\mu=1/65536$ 时 (663) 的节省更大，同一证明有效。

## 2　累计时不乘上总步数

令 $u=\ln Y,\ F_i(u)=e^{-u}\sum_{x\le e^u} f_i(x)$，负 $u$ 时取零。用 (1057) 的算子 $\mathsf P$。对 $i\ge1$ 及 $i=\infty$ 定义
$$
 \boxed{\begin{aligned}
 G_i&=F_i-\mathsf P F_{i-1},\qquad
       |G_i(u)|\ll 1_{\{u\ge-1\}}\eta(u_+),\\
 G_i(u)&=G_\infty(u)\quad(i>C_\mu(1+u_+)),\qquad
 F_t=\sum_{j=0}^{t-1}\mathsf P^j G_{t-j}\quad(t<\infty).
 \end{aligned}}\tag{1084}
$$
在 $x\notin B$，有 $f_i(x)=\sigma(x)+f_{i-1}(Tx)$。起点在 $B$ 时按 (663) 付 $O((1+u)e^{-gu})$，完整区间的 $\sigma$ 只剩一个端点。偶分支直接得算子首项，奇分支按 (1083) 删去模 3 限制，移动端点至多花 $O((1+u)e^{-u})$。负高度直接查支撑。第二行用 (662) 于 $e^u$ 及两个相邻的高度，再从 $F_0=0$ 迭代。

为说明总和一致有界，可只对算子 $\mathsf P$ 取独立增量 $-\ln2,\ln(3/2)$ 各半的辅助随机游走，初值 $u$。**实际轨道没有引入任何抽样。** 每个单位区间被访问的期望次数一致有界。确实，若首次访问发生，从该时刻起第 $j$ 次增量和必须至少为 $-1$ 才能在原区间。取小的 $\alpha>0$，由负漂移 $-d_0$ 有 $m=(2^{-\alpha}+(3/2)^\alpha)/2<1$，该概率至多 $e^\alpha m^j$。先按首次到达的有限字分组即可使用这一界。将每个区间上的 $\eta$ 上确界求和便给出 (1082)，$t=\infty$ 对每个固定 $Y$ 取最终相同的值。换成 $\lfloor Y\rfloor$ 作分母只差至多两倍。

同一证明还给 $\sup_Y|\mathbb E_Y\tau-\ln Y/d_0|<\infty$。实际等式为
$\ln b=\ln x-d_0\tau+(\ln3/2)S_\tau+\Delta_\tau$。由 (662) 有 $\Delta_\tau\le\sum_{i\ge1}2^{-\mu i}/(3b)$，由 (771)、(663) 有 $\mathbb E_Y\ln b\ll1$，而 $\mathbb E_Y\ln x=\ln Y+O(1)$。没有对未截停的 $H$ 使用这条均值界。
