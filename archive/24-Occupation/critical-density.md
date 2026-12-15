# XXIV　T345　所有前缀奇步严格过半的整数有精确主项，并保留分量比例

[总览](README.md) · [逐目标区间](critical-shell.md) · [稀疏速率入口](rate-gate.md) · [临界入口](critical-gate.md) · [迟到统计](critical-sample.md)

记 $d_0=\ln(4/3)/2$，$T_X=\ln X/d_0$。对 $X\ge3$ 及 $u\ge0$ 定义
$$
 \sigma_X^+(b,u)=
 \frac{\sqrt{2\pi d_0\ln X}}{X}
 \#\{1\le x\le X:\ x\in\mathcal P,\ \psi_\mu(x)=b,\
                         S_{\tau_\mu(x)}(x)\le u\sqrt{T_X}\}.
$$
包括 $u=\infty$，$\mu=1/128$。则
$$
 \boxed{\displaystyle
 \sup_{0\le u\le\infty}
 \sum_{b\in B_\mu}
   \left|\sigma_X^+(b,u)-(1-e^{-u^2/2})\nu(b)\right|
     \ll (\ln X)^{-1/22}.}\tag{883}
$$
因此对所有 $T^{-1}G=G$，误差一致，
$$
 \boxed{\begin{aligned}
 \#\{x\le X:x\in\mathcal P\}
   &= X\sqrt{\frac{d_0}{2\pi\ln X}}\left(1+O((\ln X)^{-1/22})\right),\\
 \frac{\#(\mathcal P\cap G\cap[1,X])}{\#(\mathcal P\cap[1,X])}
   &=d(G)+O((\ln X)^{-1/22}).
 \end{aligned}}\tag{884}
$$
第二式在分母非零的充分大 $X$ 上使用。$G$ 可以是任意一批分量的并。尤其当 $G=C_1^c$ 时右边仍含未知的 $1-p$。$\mathcal P$ 要求的是**每个**非空前缀，不是某个特定长度。由 (752) 可以有限判定。

## 1　逐个入口保留高度截断

把 (880) 中的 $S_n(x)=l$ 另限为 $l\le L$。若 $v=\ln(X/b)\ge1$，主项只要乘
$$
 1-e^{-L^2/(2T)},\qquad T=v/d_0 .
$$
因为 (881) 中 $l=u_n+O(1)$，界线附近只涉及 $O(1)$ 个整数 $n$，代价 $O(1/(bT))$。将 $D_T$ 截到 $u_s\le L$，峰值与总变差仍为 $O(1/T)$，(882) 的积分换元给出该因子。$L$ 可为任意非负实数。若改查 $\tau_\mu\le T+\kappa u\sqrt T$，其中 $\kappa=(\ln3)/(2d_0)$，则同一主项因子为 $1-e^{-u^2/2}$，直接截断 (881) 的时间即可。

在任意 $(U,2U]$ 用分部求和把倒数权恢复为等权，$U/b\ge e$，得
$$
 \boxed{\begin{aligned}
 &\#\{U<x\le2U:x\in\mathcal P,\ \psi_\mu(x)=b,\ S_{\tau_\mu(x)}\le L\}\\
 &\qquad =
 \frac{U\,\nu(b)}{\sqrt{2\pi d_0\ln(U/b)}}
       \big(1-e^{-d_0 L^2/(2\ln(U/b))}\big)
  +O\left(\frac{U(1+g(b))}{b\ln(U/b)^{1/2+1/22}}\right).
 \end{aligned}}\tag{885}
$$
用分部求和时须对同一外尺度 $U$ 的所有子区间使用 (880)。若先换成每个小区间自己的尺度，常数因子的处理会不同。

## 2　汇总时不放大误差

先去掉 $x\le 2 X^{3/4}$，归一化后代价 $O(X^{-1/4}\sqrt{\ln X})$。对 $b>\sqrt X$，按 (771)、(663) 可直接扔掉，误差 $O(X^{-\gamma/2}\sqrt{\ln X})$，$\gamma=0.046$。对保留的 $b$ 将 $[1,X]$ 自上而下按 $U=X/2^j$ 分段，保留 $U\ge X^{3/4}$ 的完整段。此时 $\ln(U/b)\ge(\ln X)/4$。用 $L=u\sqrt{T_X}$，令 $r=\ln(U/b)/\ln X$。主项换回 $X$ 的系数为
$$
 r^{-1/2}(1-e^{-u^2/(2r)})
      =1-e^{-u^2/2}+O((j+\ln b)/\ln X),
$$
因 $r\in[1/4,1]$，关于 $r$ 的导数对 $u$ 一致有界。求和时有 $\sum_{j\ge1}(1+j)2^{-j}<\infty$，且 $\sum_B(1+\ln b)/b<\infty$，得 (883)。令 $u=\infty$，先对全体再对 $b\in G$ 求和，利用 (664) 和 $\nu(B)=d_0$ 得 (884)。若不用 (527)，按 [T344](critical-shell.md) 末段作两次极限可将各处误差改为 $o(1)$。

同一证明给 $\tau_\mu\le T_X+\kappa u\sqrt{T_X}$ 的版本，因时间阈值在每段的标准化偏移量为
$u/\sqrt r+O((j+\ln b)/\sqrt{\ln X})$，瑞利分布函数的导数及其乘自变量均有界。后文使用这一版本直接比较首次到 1 的步数。
