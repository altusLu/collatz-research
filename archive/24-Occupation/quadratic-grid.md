# XXIV　T493　二次上界只用整数递推，三提升的扣除取切线下界

[总览](README.md) · [二次上界](quadratic.md) · [原分母算法](harmonic-mean.md) · [枚举](checks/quadratic.cpp) · [复核](checks/quadratic.py) · [小表](checks/quad5.csv)

取 $M=3^m,\ 2\le m\le19$，$S=2^{29},\ A=2^{22}$。在 (1310) 中存 $v=V/S,\ a=X/A$，起始中心 $A f_m$ 为整数。$m<k_0\le k\le4096$。偶支用下标 $u$，奇支的三个提升作一组 $G$，无奇支时下面相关项均取零。设置
$$
 \boxed{\begin{aligned}
 B_G&=\sum_G V,\qquad P_G=\sum_G V X,\qquad
 d_G=\lfloor P_G/B_G\rfloor,\qquad r_G=P_G-B_G d_G,\\
 D&=2S+\lfloor S^2/V_u\rfloor+\lfloor 9S^2/B_G\rfloor,\quad
 V'=\lceil2S^2/D\rceil,\\
 X'&=\left\lceil\big(X_u+3(d_G+1_{\{r_G>0\}})\big)/2\right\rceil .
 \end{aligned}}\tag{1313}
$$
首个式子使用真正的总和，未先把三个权重各自截去余数。分母向下、曲率向上取整。新中心以不小于 (1311) 的值推进，依据 (1310) 后的函数平移解释。

记 $N=\sum_y V_y X_y^2$。以 $2MSA^2$ 作公分母，$E$ 是累计误差的分子，初值为零。每步只用旧表给出
$$
 \boxed{\begin{aligned}
 D_*&=\sum_G d_G(P_G+r_G)
      =\sum_G (P_G^2-r_G^2)/B_G,\\
 E'&=E+N-D_*,\qquad
 U_{d,k}\le\frac{2N+E}{2MSA^2}.
 \end{aligned}}\tag{1314}
$$
$D_*$ 是真实可扣量的下界，$N-D_*\ge0$ 由加权柯西得到。最后一项只用该层的 $N,E$，不能搭配更新以后的 $E'$。相同中心的一组必须没有舍入残差。这样不用对两个 128 位整数做除法。

## 1　坐标与整数范围

第 $k$ 层取 $q=2^k y\bmod M$。偶支读旧层同下标。对奇支，旧下标满足 $3q'=q-2^k\bmod M$。初始化 $2^m f_m$ 时已将坐标预乘 $2^{k_0-m}$，所以不再置换大表。模 3 的零类无奇支，中心和曲率各只存一个共同值。零类参与全部总和，不能丢掉。程序每一步检查
$$
 \boxed{\displaystyle
 1\le V\le S,\qquad X<2^{41},\qquad VX<2^{54},
 \qquad 2N+E\le2MSA^2 .}\tag{1315}
$$
$V$ 的范围由 (1313) 直接保证，非负性和上限检查也由整数类型和程序实现。初始 $2^m f_m\le4^m$，乘 $A2^{-m}$ 之前不会溢出。每组 $P_G<2^{56}$。$D<2^{64}$，每步的 $N<3^{19}2^{95}<2^{126}$。在 $X,VX$ 的乘积检查通过后才用窄整数保存。由 (1314) 的非负扣除及上一步 (1315)，更新和下次检查均在 128 位内。任何检查失败都不能给出证书。

## 2　两种复核

[整数脚本](checks/quadratic.py) 用原余数坐标直接计算每一组三提升，重做小表的每一列。在更小的时限上，还按完整的 $3^{k-1}$ 周期直接形成 $f_d^2/W_k$ 的上取整，核实它没有超过递推证书。对大表，默认核对层号、共同分母、扣除、误差累加、曲率与中心总和的范围，且每一层都核查 $1/k$ 的必要下界。大表的上界依靠整数核遍历全部余数。全量复算可传入 --replay 和编译产物。
