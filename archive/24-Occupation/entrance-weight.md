# XXIV　T246　把未知正权夹在倒数和倒数乘对数三次方之间

[本轮总览](README.md) · [截停点](stopped.md) · [下界](entrance-floor.md) · [逐落点消项](relative-descent.md) · [未达尾](square-tail.md)

在 $B^\times$ 上有与 $b$ 无关的常数 $0<c<C$ 使
$$
 \boxed{\displaystyle
 \frac c b\le w(b)\le C\,\frac{\ln^3(2b)}b .}\tag{637}
$$
下界由 (635)。为证明上界，仅用 $h_i(b)\to w(b)$ 的绝对误差会损失 $b^{o(1)}$。这里先在大源端取得相对误差，再利用一个倍增档的净流入。

## 1　固定一个截停点

取 $b\in B^\times$，写 $E_b=\{x:\psi(x)=b\}$。虽为不交分区，却**不是**不变集合。对 $Y\ge2$ 有
$$
 \#(E_b\cap[1,Y])\ll Y\ln^2(2Y)\,w(b).
$$
确实由 (621)，这些源仅用 $O(\ln^2(2Y))$ 个截停时刻。每个时刻的倒数和 $h_i(b)$ 由 (636) 至多为 $C w(b)$，每个源的倒数至少 $1/Y$。

取 $X=2^m$，$a=\lfloor\sqrt m\rfloor$，$Y=X2^{-2a}$，$H=m+\lfloor m/5\rfloor$。对 $Y\ge b$，一致有
$$
 \boxed{\displaystyle
 \left|\sum_{\substack{X<x\le2X\\x\in E_b}}\kappa(x)\right|
 \ll e^{-c_1\ln^2(m+2)}w(b)+ X^{-g_6}.}\tag{638}
$$
只需看大 $m$。把 $1_{E_b}(x)$ 换为 $1_{E_b}(T^a x)$，错处必在前 $a$ 步过 $B$，按 (624) 之前的计数与 (621) 的严格余量，所付绝对质量 $\ll X^{-g_6}$。再由 (590)，未在 $H$ 步内降到 $Y$ 的部分也只付 $\ll X^{-g_6}$。其余源的首次低落点 $z$ 必在 $(Y/2,Y]$。因 $b\le Y$，若 $T^a x\in E_b$，从它出发不能在到达这个 $z$ 以前先在别处截停，故 $z\in E_b$。反过来仍保留检验 $1_{E_b}(T^a x)$，以免路径在高处已经截停过。用 (581) 取 $S=E_b\cap(Y/2,Y]$，以上面的计数估计其大小。对 $d(x)/(2x)$ 分部求和，剩余分母修正 $O(1/X)$，得 (638)。

## 2　只留下一个源档

取 $Z$ 为不小于 $b^{18}$ 的最小 2 的幂，$b$ 充分大时所有 $X\ge Z$ 都有 $Y\ge b$。(626) 在 $b$ 坐标结合 (638) 给
$$
 w(b)=\frac1b+\sum_{x\in E_b,\ x\le Z}\kappa(x)
       -\sum_{c\in B,\ Tc\in E_b}\frac1c
       +O\left(e^{-c_2\ln^2(2+\ln Z)}w(b)+Z^{-g_6}\right).
$$
把有限 $\kappa=Uv-v$ 换元。$x\notin B$ 时 $1_{E_b}(Tx)=1_{E_b}(x)$，$B$ 内起点只保留 $b$，其 $-1/b$ 与首项抵消。$Tc\in E_b$ 且 $c\in B$ 的有限正项完全被第三项覆盖。因此前三项至多为
$$
 \sum_{x\notin B}(1_{\{Tx\le Z\}}-1_{\{x\le Z\}})1_{E_b}(x)/x
 \ \le\sum_{x\in E_b,\ Z<x\le2Z}1/x .
$$
这一步只删了负贡献，没把 $E_b$ 当作全程不变标签。吸收小系数，并用 $18g_6>1$，得到
$$
 w(b)\ll b^{-1}+\sum_{x\in E_b,\ Z<x\le2Z}1/x .
$$

## 3　同一个档内的总时刻数与修正

对最后的 $x$，按 (621) 的逐档证明把路径切在每次降到较低档或截停处。每个起始档 $I_j$ 只开一段，至多 $l_j$ 步，该段输入全大于 $2^{j-1}$。设 $b\in I_k$，不会从 $j<k$ 的档开始。故在 $t=\tau(x)$ 时
$$
 t\ll\ln^2(2b),\qquad
 0\le\ln\frac{2^t b}{3^{A_t(x)}x}
     \le\sum_{j\ge k}\frac{l_j}{3\cdot2^{j-1}}\ll\frac{\ln(2b)}b .
$$
固定 $t$，$x\in(Z,2Z]$ 使可能的 $A_t(x)$ 只有常数个，因为相邻斜率比为 3。对一个给定计数，用 (274) 的短区间积分，倒数和 $\ll Z^{-1}+\ln(2b)/b$。再乘时刻数，证得 (637)。有限个小 $b$ 缩放常数即可。
