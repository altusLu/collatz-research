# XXIV　T492　同时推进首达列和分母，用三进制余数上的二次上界保留抵消

[总览](README.md) · [只推进分母](harmonic-mean.md) · [完整周期的第二项](harmonic-asymptotic.md) · [整数取整](quadratic-grid.md) · [时间层应用](quadratic-time.md)

沿用 (1190)，$f_d=\mathscr H_d=L^d 1$，$W_k=\sum_{i=0}^{k-1}f_i$，$U_{d,k}=\langle f_d^2/W_k\rangle$。给定 $m$ 位三进制余数和 $k_0>m$。以下从 $(d,k)=(m,k_0)$ 出发，每次令 $d,k$ 各增加 1，不再扩大表的余数位数。$\langle\cdot\rangle_r$ 表示在 $y\equiv r\bmod M,\ M=3^m$ 内对共同完整周期取平均。

## 1　一个格只需三个系数

为说明整数取整的方向，允许用非负函数 $F\ge f_d$。对每个实数 $t$ 保持
$$
 \boxed{\begin{aligned}
 \left\langle\frac{(F-t)^2}{W_k}\right\rangle_r
   &\le e_r+v_r(a_r-t)^2,\qquad e_r\ge0,\quad v_r>0,\\
 U_{d,k}&\le\langle e_r\rangle+\langle v_ra_r^2\rangle .
 \end{aligned}}\tag{1310}
$$
起初用 $F=f_m,\ a_r=f_m(r),\ e_r=0$，因为此时 $f_m$ 完全由 $r$ 决定。用 (1191)–(1192) 只计算到 $k_0$，得到 $v_r\ge\langle 1/W_{k_0}\rangle_r$。以后 $a_r$ 通常都不是 $\langle F\rangle_r$。需要同时控制所有的 $t$，只控制 $t=0$ 无法完成下一步。

偶逆像读格 $u=2r\bmod M$。当 $r\equiv2\bmod3$ 时，奇逆像读满足 $3z\equiv2r-1\bmod M$ 的三个格。以横线表示这三项的算术平均。令
$$
 \boxed{\begin{aligned}
 v_o&=\overline v,\qquad a_o=\overline{v a}/\overline v,\qquad
 \delta_o=\overline{v(a-a_o)^2},\qquad e_o=\overline e+\delta_o,\\
 v'_r&=\left(1+\frac{1}{2v_u}+\frac{3}{2v_o}\right)^{-1},\\
 a'_r&=\tfrac12 a_u+\tfrac32 a_o,\qquad
 e'_r=\tfrac12 e_u+\tfrac32 e_o .
 \end{aligned}}\tag{1311}
$$
无奇逆像时删掉所有以 $o$ 为下标的项。首行就是带权平方平移的恒等式，$\delta_o$ 是三个提升之间不能抹去的差异。偶支中 $\langle\cdot\rangle_u$ 确实是均匀平均。奇支的像在三个格上等量，是因为 $y=r+M j$ 时，$(2y-1)/3$ 的步距为 $2M/3$。无需两支的余数独立。

## 2　为何这种平移可以逐层使用

取 $F'=LF$。令 $(c_i)$ 为存在的两支系数 $1/2,3/2$，$F_i,W_i$ 表示在逆像上的旧值。对各格先任选实数 $t_i$。因为 $W_{k+1}=1+LW_k$，有
$$
 \frac{(\sum_i c_i F_i-t)^2}{1+\sum_i c_i W_i}
 \le \left(\sum_i c_i t_i-t\right)^2+
                 \sum_i c_i\frac{(F_i-t_i)^2}{W_i}.
$$
这是柯西不等式。取条件均值，将右边用旧的 (1310) 和三个提升的平方恒等式估计。再对各 $t_i$ 取小，剩下的非常数部分恰为
$$
 \inf_{(t_i)}
 \left[\left(\sum_i c_i t_i-t\right)^2+\sum_i c_i v_i(a_i-t_i)^2\right]
 =\frac{(\sum_i c_i a_i-t)^2}{1+\sum_i c_i/v_i}.
$$
等号可取 $t_i=a_i-(\sum c_i a_i-t)/(v_i(1+\sum c_i/v_i))$。故 (1310) 对新层成立。

若将 $v'_r$ 向上取整，任意 $t$ 的不等式保留。若将 $a'_r$ 增加 $\epsilon_r\ge0$，就把本步的 $F'$ 同时定义成 $LF+\epsilon_{y\bmod M}$。在原不等式中代入 $t-\epsilon_r$ 即可，且仍有 $F'\ge f_{d+1}$。不能只把顶点横坐标向上取整而保持左边的函数不变。

## 3　误差项只需一个总和

在所有 $M$ 个父格上平均，偶支的下标置换全部余数。奇支父格有 $M/3$ 个，三提升无交且覆盖全部余数。因此
$$
 \boxed{\displaystyle
 \langle e'\rangle=\langle e\rangle+
 \frac{1}{2M}\left\{\sum_z v_z a_z^2-
      \sum_{\text{三提升组 }G}
       \frac{(\sum_{z\in G}v_z a_z)^2}{\sum_{z\in G}v_z}\right\}.}\tag{1312}
$$
所以无须存储整张 $e$ 表。每层仅需两张逐格表和一个非减的总误差。第一个和与实际下界相减后再积累。若某一组三个旧 $a_z$ 相同，它不产生任何新增误差。

只用 (1191) 时，$d$ 必须足够小才可直接查分子。这里允许 $d$ 超过 $m$ 很多，同时得到一系列具体的 $U_{d,k}$ 上界。此递推只涉及完整三进制周期。回到稀疏的实际首达层仍需另作论证。
