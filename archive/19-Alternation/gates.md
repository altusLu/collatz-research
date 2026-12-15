# XIX　T59　用两段交替率控制 T58

[总览](README.md) · [原式 (108)](../18-Front/pairs.md) · [偏移 7237 的严格对照](control.md) · [首次奇落点](landing.md)

本页第 1–3 节不需要任何外部命题。沿用 $i=N+1,\ x\le2^N,\ b=\lfloor\beta i\rfloor,\ \beta=2/(2-\log_2 3)$。先均匀取类 $c\bmod 2^k$，再在类中独立均匀抽两个起点 $x,x'$，允许自配对。可取任意 $0\le k\le N$，包括 $k=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。记 $Y_j=T_d^jx$，$e_j=Y_j\bmod2$。时间下标均为快捷步数。

## 1　把逐步零分与零均值分开

令 $s_d(y)=1_{y\equiv-d\ (4)}-1_{y\equiv0\ (4)}$。逐步有
$$
 s_d(Y_j)=e_j+e_{j+1}-1,\qquad
 A_d(Y_j)=1-|s_d(Y_j)|=(e_j-e_{j+1})^2.
 \tag{109}
$$
本页 $A_d$ 表示相邻两位不同。记 $D_x=h^{-1}\sum_{j=0}^{h-1}s_d(Y_{b+j})$，$\overline A_x[u,v)=(v-u)^{-1}\sum_{j=u}^{v-1} A_d(Y_{b+j})$。

固定 $0<\xi<1/8$，定义
$$
 u=\lfloor \xi h/2\rfloor,\quad t=\lceil9h/16\rceil,\quad
 V(x)=\overline A_x[u,h),\quad W(x)=\overline A_x[t,t+2h).
$$
$V,W$ 只在本轮表示这两个比例。对任意正整数 $L,J_0$，取
$$
 R_i(L,J_0)=\mathbb E\big[W(x')^L(1-V(x)^{J_0})\big]
 =\big\langle\mathbb E_c W^L\cdot(1-\mathbb E_c V^{J_0})\big\rangle .
 \tag{110}
$$
这个量非负，固定 $J_0$ 时随 $L$ 单调不增。它是两条实际轨道奇偶位的次数至多 $2(L+J_0)$ 的多项式。幂只表示有限平均相乘，可有重复时间下标，不需要各位或各时间段独立。$W$ 需要另算到 $b+t+2h$，原事件仍在 $[b,b+h)$ 计算。额外时长用于给两种偏移建立相同的检验。

## 2　原事件的有限上界

从此节起先取 $d=1$。置
$$
 U_i(\xi)=\Pr(D_{x'}<1/8,\ D_x-D_{x'}\ge\xi),\qquad
 E_i=\Pr\big(D_{x'}<-\xi/6\ \text{或}\ (D_{x'}<1/8,\ W(x')<1)\big).
$$
则同时对所有 $h\ge1,L,J_0\ge1$，
$$
 \boxed{U_i(\xi)\le E_i+
       \frac{R_i(L,J_0)}{1-(1-\xi/3)^{J_0}}.}\tag{111}
$$
事实上，删去例外，若原事件发生则 $W(x')=1$ 且 $D_x\ge5\xi/6$。本端至少有 $5\xi h/6$ 步的绝对记分为 1。去掉前 $u$ 步还剩至少 $\xi h/3$ 步，故 $V(x)\le1-\xi/3$。在这些有序对上 (110) 的被积项足够大。此步只用 (109)，对其他偏移也成立。符号差别在下一步。

**正号的例外消失。** 令 $B(z)=4e(z)+5\lceil\log_2 z\rceil$。由 [XIV 式 (26)](../14-Variance/mod4.md)，窗口中处于 $\{1,2\}$ 外的步数 $n_x$ 满足
$$
 0\le n_x\le4hD_x+B(Y_b).
$$
若 $B(Y_b)\le\xi h/2$，则 $D_x\ge-\xi/8$。再有 $D_x<1/8$ 时，$n_x<h/2+\xi h/2<9h/16$。进入主环后不会离开，之后的每一步都严格交替，故 $W(x)=1$。这里必须保留高度误差，不能直接由低分断言半窗时已经入环。

由 [XVIII 式 (83)](../18-Front/height.md)，在 $h/a_N\to\infty,\ a_N=\sqrt{N\ln N}$ 时，对每个固定 $A>0$，
$$
 E_i\le\Pr(B(Y_b)>\xi h/2)=O_{A,\xi}(N^{-A}).
 \tag{112}
$$
也可始终用 (111) 中实测的 $E_i$。对原两尺度 $r,\lfloor0.89r\rfloor$ 分别使用，窗长和次数两端可不同。固定 $J_0=1$ 时因子为 $3/\xi$。取 $L=J_0=\lceil\ln N\rceil$，因子为 $1+o(1)$，次数只有 $O(\ln N)$。若改取足够大的常数倍 $\ln N$，因子误差可小于指定负幂。

## 3　上界究竟还包含哪些配对

令 $T(x)$ 是首次进入 $\{1,2\}$ 的时刻，未达为无穷。定义
$$
 F_x=1_{\{T(x)=\infty\}},\quad
 P_i=\Pr(F_{x'}=0,F_x=1)=
 \langle\pi_c(C_1)(1-\pi_c(C_1))\rangle,\quad
 \delta_i=\Pr(b+u<T<\infty).
$$
若 $T\le b+u$，则 $V=W=1$。若 $T=\infty$，在 $B(Y_b)\le h/64$ 时，对任意长度 $n$ 从 $b$ 开始有至少 $(n-B(Y_b))/4$ 次非交替。对 $V$ 用 $n=h$ 再扣 $u$。对 $W$ 用 $n=t+2h$ 再扣 $t$，得到
$$
 2h(1-W)\ge h/2-3t/4-B(Y_b)/4 .
$$
因 $t\le9h/16+1$，对充分大的 $h$，$V,W$ 均至多 $31/32$。由两个边缘的并集界，
$$
 \boxed{\big|R_i(L,J_0)-P_i\big|
 \le 2\delta_i+(31/32)^L+(31/32)^{J_0}+O_A(N^{-A}).}\tag{113}
$$
这里和下文的负幂误差均在 (112) 的窗长条件下使用。若只关心指定固定非主分量 $D$，则
$$
 \langle\pi_c(C_1)\pi_c(D)\rangle
 \le \frac{R_i(L,J_0)}{1-(31/32)^{J_0}}+\delta_i+O_A(N^{-A}).
$$
证明只保留 $x\in D,\ T(x')\le b+u$，此时 $W(x')=1$。非主分量可以逃逸，不用假定奇步频率存在。

还有一个不靠外部命题的诊断。对 $\epsilon=\xi/4$，取 $\delta'_i=\Pr(b+\lfloor\epsilon h\rfloor<T<\infty)$。早入者 $|D_x|\le\epsilon$，永久不达者在上述高度好集上 $D_x\ge(1-1/64)/4$。故两端都不在例外时，原联合事件恰好等于 $F_{x'}=0,F_x=1$。于是
$$
 |U_i(\xi)-P_i|\le2\delta'_i+O_A(N^{-A}).\tag{114}
$$
这也解释了有限时钟为什么不可混同于永久归属。

## 4　T62　采用 B(2) 后只剩一个乘积

采用 [B 的式 (2)](https://rstation.ai/problems/collatz/papers/102)，由 [XVIII 第 2 节](../18-Front/pairs.md) 的有限迟到估计，$\delta'_i,\delta_i=o(1)$。因此对 $L,J_0\to\infty$，一致于允许的原前缀，
$$
 R_i(L,J_0)=U_i(\xi)+o(1)=P_i+o(1).
 \tag{115}
$$
固定 $J_0=1$ 时仍有 (111) 及 $R_i(L,1)\le P_i+2\delta_i+(31/32)^L+O_A(N^{-A})$。所以只求消失可保持本端线性，只在伴点一边提高次数。

**边界。** T59 指 (109)–(114)。用 (111) 推出 T58 的充分性仍取原 [S、J](../18-Front/pairs.md)，无需 B。式 (115) 是更强的双向比较。即便在主分量上，后段交替率为 1 也不能迫使同一前缀类的另一端入环。尚未得到 $R_r+R_s=o(1)$。
