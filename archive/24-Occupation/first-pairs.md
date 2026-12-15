# XXIV　T178–T179　绝对收敛的首达乘积和与严格的截点余量

[总览](README.md) · [一步差与固定截点](mergers.md) · [首达层](domination.md) · [低位验证](cycles.md) · [有限复算](checks/branch_limit.py)

以下 $y_k=3k+2$，$a_k=2k+1$，$b_k=6k+4$，$k\ge1$。$f_n(y)$ 为首达层的逆像倒数和，$m(y)=\lim_n f_n(y)$。$p$ 为主分量密度，$d_0=\ln(4/3)/2$，$m(4)=d_0p$。$\Gamma_C$ 是周期分量 $C$ 环外的直接入口。

## T178　去掉整圈后，乘积和总有有限极限

取 $K(n)\to\infty$ 任意慢，允许为无穷。令 $P=\sum_{C\ne C_1,\ C\ {\rm 周期}}q_C^2$，$E=\sum_{C\ {\rm 逃逸}}q_C^2$。有
$$
 \boxed{\begin{aligned}
 W&:=\lim_n\left(2\sum_{1\le k\le K(n)}f_n(a_k)f_n(b_k)-f_n(4)^2\right)\\
 &=2\sum_{k\ge1}m(a_k)m(b_k)-m(4)^2\\
 &=d_0^2(E+2P)+
     \sum_{C\ne C_1,\ C\ {\rm 周期}}\ \sum_{z\in\Gamma_C}m(z)^2,\\
 d_0^2(E+2P)&\le W\le d_0^2(E+3P).
 \end{aligned}}\tag{466}
$$
因而 [式 (221)](../22-Balance/limits.md) 的消失等价于下面这条**尚待证明**的绝对收敛级数不等式
$$
 \boxed{\displaystyle 2\sum_{k\ge1}m(2k+1)m(6k+4)\le m(4)^2 .}\tag{467}
$$
$W$ 保留了反例的两种来源，即便存在额外环也不发散。相比 [式 (464)](mergers.md)，此处先把重复到达改成首次到达。

**证明。** 在非周期合并点上，直接用 (462)，其中 $\Gamma$ 的主环项是 $m(4)^2$。对额外环的合并点，用环内前驱 $w(z)$ 的 $m(w(z))=d_0q_C$ 和 $\sum_{z\in\Gamma_C}m(z)=d_0q_C$，每条环的两向总量为 $2d_0^2q_C^2$。二者相加得到中间的两行及收敛性。对有限层用 (460) 的支配，非单位 $a_k$ 仍由 $O(2^{-n/2})$ 的柯西估计处理，得第一行。最后一行用入口平方和不超过入口总和的平方。

### 原平方和上界怎样接回

由 [式 (220)](../22-Balance/limits.md)、[式 (287)](overlap.md) 和 [T171](second.md)，设 $l_*=102225496$，有
$$
 \boxed{\begin{aligned}
 &\lim_n\mathcal D_n/n\le W\le 3\lim_n\mathcal D_n/n,\\
 &\lim_n\mathcal E_n^{\rm off}/n\le W,\qquad
 \mathcal E_n\le \frac{W}{2l_*}n^2+O(n).
 \end{aligned}}\tag{468}
$$
$\mathcal D_n$ 为回访归一化量。若 (467) 成立，第一个式子与 (287) 即足够。也可用非负性及 T110 先消去所有额外环，再用第二行的非周期系数。单看最后一个 $O(n)$ 不能推出 $o(n)$。

## T179　主分量本身已经用完右端的全部质量

取 $\mathcal K_1=\{k\ge1:y_k\in C_1\}$。无须假设 $p=1$，总有
$$
 \boxed{\displaystyle
 2\sum_{k\in\mathcal K_1}m(a_k)m(b_k)=m(4)^2,\qquad
 W=2\sum_{k\notin\mathcal K_1}m(a_k)m(b_k).}\tag{469}
$$
**证明。** 上界是 [T176](mergers.md) 的不交矩形计数，所有这些矩形均落在 $B_4\times B_4$ 内。对每条额外环的环外部分，再按首次入环的前驱 $z\in\Gamma_C$ 分开。每组矩形均落在 $B_z\times B_z$ 内，故其和至多 $m(z)^2$。对每个逃逸分量，矩形都在 $C\times C$ 中，和至多 $d_0^2q_C^2$。这些逐组上界相加恰等于 (462) 的非周期合并点总量。各组差额都非负，故每组均为等号。这里用 (462) 证明了没有在无限深处遗漏质量，未直接假设自然密度可数可加。

### 主分量的严格余量

有绝对常数 $c>0$，使每个 $K\ge1$ 都有
$$
 \boxed{\displaystyle
 2\sum_{\substack{k\le K\\k\in\mathcal K_1}}m(a_k)m(b_k)
   \le m(4)^2-c/K .}\tag{470}
$$
先对充分大的 $K$ 证明。在 $K<k\le2K$ 中只取 $k\equiv0\bmod3$。此时 $y_k\equiv2\bmod9$，$a_k,b_k$ 均为模 3 单位。由 [T149](progressions.md) 对固定类和不变标签 $1_{C_1}$ 的结论，该区间中合并点在主分量内的个数为 $(p/3+o(1))K$。具体地，$y_k$ 落在长 $3K$ 的普通区间内，模 9 固定，先走允许的缓冲步再读相同的不变标签，普通区间均值由主分量自然密度得到。$p>0$ 由 [T104](../23-Internal/blocks.md)。对这些项分别用 (460) 得 $m(a_k)m(b_k)\gg K^{-2}$，保留这一段即有 $c/K$ 的尾量。有限个小 $K$ 可将 $c$ 缩小，因为每个尾部都包含某个充分大的正质量段。证毕。

### 有限范围内已经能确定的极限符号

由 [T127](cycles.md)，若 $K\le2^{47}-1$ 则每个 $k\le K$ 有 $a_k\le2^{48}$，故 $a_k$ 在主分量，$y_k$ 和 $b_k$ 也一样。此处不要求 $b_k\le2^{48}$。于是
$$
 \boxed{\displaystyle
 \lim_{n\to\infty}V_n(K)
   =2\sum_{k\le K}m(a_k)m(b_k)-m(4)^2
   \le-c/K,\qquad 1\le K\le2^{47}-1 .}\tag{471}
$$
这些点均在主环以外，不必扣回返。整个范围是有限的，故存在共同的充分大时间使右端改为 $-c/(2K)$ 的不等式同时成立。**时间门槛与 $c$ 未数值化。** 这没有证明某个已计算的早期层已经跨过门槛。

记 $A_K=2\sum_{k\le K}m(a_k)m(b_k)-m(4)^2$。它随 $K$ 不减且趋于 $W$。若有任一非主分量，$W>0$，故存在某个有限的 $K$ 使 $A_K>0$。若全部收敛，则每个 $K$ 都有 $A_K\le-c/K$。因此**对无界多个截点分别证明 $A_K\le0$ 就足够**，不要求它们相邻或有界间距。尚需的是对超出任何固定验证范围的截点给出这样的算术控制。
