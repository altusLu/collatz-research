# XXIV　T260　高处入口权的系数由有限三进制位一致逼近

[总览](README.md) · [速率截停](rate-gate.md) · [相对收敛](rate-weight.md) · [四个算术系统](rate-offset.md) · [模 81 证书](rate-81.md)

固定 $\mu=1/q$，$q=128$ 或 $65536$。从末点反向读长 $r$ 的二进制字 $e_1,\ldots,e_r$，1 表示取奇前驱，0 表示取偶前驱。记
$$
 a_j=\sum_{i\le j}e_i,\qquad A_j=3^{a_j}2^{-j},\qquad
 R_j=\sum_{i\le j,\ e_i=1}3^{a_i-1}2^{-i}.
$$
此页 $A_j$ 是斜率。由仿射反演，第 $j$ 个前驱是 $(b-R_j)/A_j$。所有前驱为整数的条件是单个 $b\equiv R_r\pmod{3^{a_r}}$，因为以后增加的项都不改变所需的低位。定义非负周期函数
$$
 \boxed{\displaystyle
 F_{\mu,r}(z)=\sum_{e\in\{0,1\}^r}
  A_r\,1_{\{z\equiv R_r\ (3^{a_r})\}}
       1_{\{3^{q a_j}<2^{(q-1)j}\ (1\le j\le r)\}} .}\tag{672}
$$
模 $3^r$ 已足够，$F_{\mu,0}=1$。每个二进制字是实际逆解的候选，不给目标的未来指定随机分布。

## 1　先确定时刻，再选任意大入口

当 $b\in B_\mu$ 且 $b\ge C_\mu 2^{2qr}$ 时，
$$
 0\le b h_{\mu,r}(b)-F_{\mu,r}(b)\ll_\mu 1/b .
$$
若按时刻 $r$ 首次到达 $b$，(662) 保证所有 $A_j\le2^{-\mu j}$。等号不可能，因 $3^{q a_j}\ne2^{(q-1)j}$。反过来，给定 (672) 中的字，$0\le R_j\le\sum_{i\ge1}2^{-\mu i}/3$。升至 $q$ 次方可得
$$
 1-2^{\mu j}A_j\ge q^{-1}2^{-(q-1)j}.
$$
所以每个反演所得的前驱 $z_j$ 满足 $z_j\ge b2^{\mu j}>b$。它是正整数，且 $l_{m(z_j)}\ge r$。从它直接走 $j$ 步到达 $b$ 就是合格下降，途中不会先遇到 $B_\mu$。其源贡献 $b/z_r=A_r/(1-R_r/b)$，与 $A_r$ 的相对差 $O_\mu(1/b)$。由 (665) 求和即得。

对给定 $s$ 和任一模 $3^s$ 的余数，存在任意大的 $b\in B_\mu$ 属于此类。取充分大 $m$，再指定
$b\equiv-1\pmod{2^{\lceil l_m/\lambda\rceil}}$，$\lambda=\log_2 3$。如 (659) 的第一段，至 $l_m$ 全程不低于 $b$。两个同余合并后的模数为 $o(2^m)$，故可在第 $m$ 档取到。

## 2　统一极限及平均

存在只由三进制位确定的有界函数 $F_\mu$，使
$$
 \boxed{\begin{aligned}
 \sup_z |F_{\mu,r}(z)-F_\mu(z)|&\ll_\mu e^{-c_\mu\ln^2(r+2)},\\
 c_\mu 1_{\{3\nmid z\}}\le F_\mu(z)&\le C_\mu 1_{\{3\nmid z\}},\\
 |b w_\mu(b)-F_\mu(b)|&\ll_\mu e^{-c_\mu\ln^2(2+\ln b)}
                      \qquad(b\in B_\mu).
 \end{aligned}}\tag{673}
$$
固定两个深度 $r,s$，在任意模 $3^{\max(r,s)}$ 的余数类内，让上节选出的 $b$ 趋于无穷。由 (665)，$|F_{\mu,r}-F_{\mu,s}|$ 一致受该页的两个尾界控制，故有一致极限，上下界也由同一方法得到。最后在给定的大 $b$ 处取 $r=\lfloor(\log_2 b)/(4q)\rfloor$，小 $b$ 调常数。这里 $\sup_z$ 可以只取整数，也可以取全部相容的三进制位序列。

对周期函数以 $\langle\cdot\rangle$ 表示完整周期均值，一致极限的均值按连续延拓定义。令 $t_k$ 为字中第 $k$ 个 1 的下标，$S$ 表示全部 $j\ge1$ 都有 $3^{q a_j}<2^{(q-1)j}$。对每个固定 $h\ge1$ 和 $u\bmod3^h$，
$$
 \boxed{\displaystyle
 \left\langle 1_{\{z\equiv u\bmod3^h\}} F_\mu(z)\right\rangle
   =\Pr_{\rm 字}\left(S,\ 
        \sum_{k=1}^h 3^{k-1}2^{-t_k}\equiv u\pmod{3^h}\right).}\tag{674}
$$
右边用完整二进制字的等权测度。有限深度 $r$ 中每字的 $A_r$ 乘自身合法余数所占比例 $3^{-a_r}$，恰好是 $2^{-r}$。若 $a_r\ge h$ 则目标类由第 $h$ 个 1 以前的位确定。否则该批字的均值贡献至多 $2^{-r}\sum_{j<h}\binom rj\to0$。再由条件逐层减少即得。对 $u$ 求和给 $\langle F_\mu\rangle=\Pr_{\rm 字}(S)$。

平均是联合质量。若要模 $3^h$ 指定类内的条件平均须乘 $3^h$。要把这一公式用于实际截停集合内的平均，还需证明相应的余数分布。仅由 (673) 不可假定长截停条件和目标类无关。
