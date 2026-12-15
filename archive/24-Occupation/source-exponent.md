# XXIV　T387　对每个固定高于临界的起点指数，原平方和的外源贡献指数消失

[总览](README.md) · [最低点两侧](minimum-column.md) · [原来的两项误差](source.md) · [完整配对指数](pair-exponent.md) · [原式](../22-Balance/limits.md)

仍记 $P_{n,>X}(y)=\sum_{x>X,\ T^n x=y}1/x$。令 $d_0=\ln2-\ln3/2$。对固定 $0<s<1/2$ 置
$$
 C_s=2^{s-1}(1+3^{-s}),\qquad p_s=\frac1{1+3^s}.
$$
在全部正整数末点上有一致上界
$$
 \boxed{\displaystyle
 \|P_{n,>X}\|_2
       \le X^{-s} C_s^n\exp(o_s(n))\qquad(X\ge1).}\tag{1007}
$$
这里连主环的 1、2 都没删。由此对每个固定 $u>d_0$、$X=e^{un}$，整个高起点平方和指数衰减。相比 (298) 少了第二项的对数平方误差，可以明确给出指数下界。近临界的移动窗口仍用 (298)，不能将固定参数的余项当成对 $s\to0$ 一致。

## 1　倒数尾的严格分解

按 (1004) 的前段定义，置
$$
 h_{t,X}(z)=\sum_{\substack{x>X,\ T^t x=z\\ T^i x>z\ (0\le i<t)}}1/x .
$$
记 $A=3^{A_t(x)}/2^t$。因前向偏移非负，$A\le z/x<z/X$。有精确关系 $W_{p_s}(x,t)=C_s^{-t}A^{-s}$。于是 (1004) 给
$$
 \boxed{\displaystyle
 P_{n,>X}=\sum_{t=0}^n V_{n-t}h_{t,X},\qquad
 h_{t,X}(z)\le X^{-s}C_s^t e^{o_s(t)} z^{s-1}.}\tag{1008}
$$
包括 $t=0$，此时 $z=x>X$。等式按整段第一次取到最低值的时刻得到，后段用 $S_{n-t}$ 允许再次取到最低值。每条轨道在右端出现恰好一次。因 $\sum z^{2s-2}<\infty$，用 (1005) 的多项式算子界后在二范数里作三角不等式。$\ln C_s$ 在 0 处为零，导数 $d_0>0$，且为凸函数，故 $C_s>1$。求和中至多多出一个多项式和统一的次指数因子，得 (1007)。这一步没有将投向同一末点的不同最低时间当作正交。

## 2　优化指数

用自然对数的二元熵 $H$，记
$$
 p_*=(1+\sqrt3)^{-1},\qquad
 u_*=\ln2-p_*\ln3,\qquad \Lambda=2/3+1/\sqrt3 .
$$
有
$$
 \boxed{\begin{aligned}
 \limsup_{n\to\infty}\frac1n
       \ln\sum_{y\ge1}P_{n,>e^{un}}(y)^2&\le-I(u),\\
 I(u)=\sup_{0<s<1/2}2(su-\ln C_s)
 &=\begin{cases}
 0,& 0\le u\le d_0,\\
 2(\ln2-H((\ln2-u)/\ln3)),& d_0<u\le u_*,\\
 u-\ln\Lambda,&u\ge u_* .
 \end{cases}
 \end{aligned}}\tag{1009}
$$
对 $s$ 求导得 $(\ln C_s)'=\ln2-p_s\ln3$。内部极大点使 $p_s=(\ln2-u)/\ln3$。另一端用 $C_{1/2}^2=\Lambda$。取上极限以后才对固定 $s$ 取上确界。特别当 $u\downarrow d_0$，$I(u)=4(u-d_0)^2/(\ln3)^2+O((u-d_0)^4)$。对 $u\ge\ln2$，(996) 夹逼给出等号。其余区间不能仅从这一优化声称等号。

## 3　直接接回式 (221) 本身

定义 $\mathcal E^{\le X}_n(M)$ 为只取 $1\le x\le X$ 后的原平方和，末点 $3\le y\le M$。若 $u>d_0$ 固定，$X=e^{un}$，则
$$
 \boxed{\displaystyle
 0\le\mathcal E_n(M)-\mathcal E^{\le X}_n(M)
       \le\exp\big[-n I(u)/2+o_u(n)\big]\qquad(3\le M\le\infty).}\tag{1010}
$$
保留的低源表二范数不超过总倒数和 $1+un$。将 (1009) 的平方根与它相乘两倍，再加尾平方即得。由此得到的是**原量的加性误差**，适用 $M=2^n$ 及 $M=\infty$，不需要先排除额外周期或逃逸。

**仍缺什么。** 式 (1010) 把每个固定高于 $d_0$ 的指数以外的全部源移掉，含与低源的交叉项。它在 $u=d_0$ 的指数变成零。还要控制临界及更低的真实整数来源，即尚未得到 $\mathcal E^{\le e^{un}}_n(2^n)=o(n)$。降低奇步数的倾斜能压掉过快下降的长段，对已经走到小整数之后的永久非主路径没有同样的作用。
