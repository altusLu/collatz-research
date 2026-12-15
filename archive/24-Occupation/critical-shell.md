# XXIV　T344　普通高区间中每个速率入口的临界点数

[总览](README.md) · [联合计数](critical-ballot.md) · [两对数间距](density-rate.md) · [全部临界点](critical-density.md)

沿用 [T343](critical-ballot.md)，令 $d_0=\tfrac12\ln(4/3),\ a=\tfrac12\ln3,\ B=B_{1/128}$。对 $b\in B,\ X/b\ge e$，记 $v=\ln(X/b)$。若 $X\le X_1\le X_2\le2X$，则
$$
 \boxed{\displaystyle
 \sum_{\substack{x\in\mathcal P\cap(X_1,X_2]\\ \psi_\mu(x)=b}}\frac1x
   =\frac{\nu(b)\ln(X_2/X_1)}{\sqrt{2\pi d_0 v}}
       +O\left(\frac{1+g(b)}{b\,v^{1/2+1/22}}\right).}\tag{880}
$$
下面给出端点、余数相位与常数的推导。只要求 $o(v^{-1/2})$ 时可不用 (527) 的指数。

## 1　把坐标从末高度换回整数位置

设 $n=\tau_\mu(x)$，$l=S_n(x)>0$，$T^nx=b$。按 (662)，
$$
 v/\ln2\le n\le (v+\ln2)/(\mu\ln2),\qquad
 \ln(x/X)=d_0 n-a l-v-\Delta_n(x).
$$
这里 $\Delta_n=\ln(b/(b-R_n))\ge0$。取 $T=v/d_0$ 作为本页的实时间参数，$k=\lceil 512\log_2(T+2)\rceil$。先取 $T$ 充分大使 $k\le n/8$。对可出现的 $k$ 位逆字头部 $w$，写
$$
 \delta_w=\ln(b/(b-R_k)),\qquad
 0\le \Delta_n-\delta_w\le C 2^{-k/128}/b .
$$
这是因为 (667) 对每个近端前缀成立，故 $A_i\le2^{-i/128},\ b-R_n\ge b e^{-C/b}$，且 $R_n-R_k\ll2^{-k/128}$。不能将未知实偏移直接删掉。若头部没有可行源，$\nu_{b,w}=0$，无需对它定义对数。

在 $\ln(X_1/X),\ln(X_2/X)$ 的两个端点分别向内、向外放宽 $O(T^{-4})$，用 $\delta_w$ 代 $\Delta_n$ 得上下两套计数。空的内区间用零。对给定 $n$，全部头部可用的 $l$ 均在 $(d_0 n-v)/a+O(1)$ 内，因为 $\Delta_n\le C/b$。故可在应用 (877) 时先对 $w$ 求绝对和，不乘头部的数量。

## 2　只有宽度平方根乘对数的一段时间重要

对给定 $n,b$，不限制上界的全部入口源中 $|S_n|>\sqrt n\ln n$ 的倒数和 $\ll\eta(n)/b$。在 (842) 的整轴递推中，取第 $\lfloor\sqrt n\rfloor$ 层为起始层，质量 $\le C/b$，支撑在距离零点 $\sqrt n$ 内。余下的二项式传播有该尾界，传入的全部算术误差由 (842) 直接求和。故在 (880) 中只需保留
$$
 |n-T|\le C_1\sqrt T\ln T
$$
其中 $C_1$ 固定充分大。其余按上述 $n\asymp T$ 的范围求和仍为快速误差。保留段内，(877) 第一行的累计误差为 $O((1+g(b))\ln^2(T+2)/(bT))$。

令 $u_n=(d_0 n-v)/a$。同奇偶格上 $l=u_n+O(1)$，有
$$
 \boxed{\displaystyle
 B_n(l)=D_T(n)+O\big((1+\ln T)^6 T^{-3/2}\big),\qquad
 D_T(s)=\frac{2(u_s)_+}{T\sqrt{2\pi T}}
                 \exp\left(-\frac{u_s^2}{2T}\right).}\tag{881}
$$
由二项中心项 $p_n(0)$ 或 $p_n(1)$ 与相邻比，在 $|l|\le C_2\sqrt T\ln T$ 逐项展开对数得
$p_n(l)=2(2\pi n)^{-1/2} e^{-l^2/(2n)}(1+O((1+\ln T)^4/\sqrt T))$。具体地，相邻比的对数为 $-(2l+2)/n+O((l+2)^2/n^2)$，误差到该范围求和足够。换 $n$ 为 $T$、$l$ 为 $u_n$ 的变化由求导控制。对 $l\le0$ 同样适用，因 $u_n$ 若为正也只是 $O(1)$。从而可以在计数时让 $l$ 跑完与 $n$ 同奇偶的整条格，非法项按零。总余项可被 (880) 的误差吸收。

## 3　相位平均与系数

写 $m=(n+l)/2$，则 $d_0n-a l=n\ln2-m\ln3$。对每个头部 $w$，余下的条件是 $n\ln2-m\ln3-v-\delta_w$ 落在指定的对数区间内。记区间长 $s$，计重后在 $n\ln2/\ln3\bmod1$ 上的均值为 $s/\ln3$。这一旋转与实际整数层求和的顺序不可互换，下面直接在该时间和上估计。

令 $Q=\lfloor T^{5/11}\rfloor$。抽屉法给互素 $p,q$，$q\le Q,\ |q\ln2/\ln3-p|\le Q^{-1}$。由 (527) 对倒数同样有 $q\gg Q^{1/10}$，因为 $p\asymp q$ 且 $|q-p\log_2 3|\ll Q^{-1}$。每个长 $q$ 的时间块内，旋转与某个平移的 $1/q$ 格只差 $1/Q$，故块计数误差 $O(1)$，对所有端点及相位平移一致。$D_T$ 非负单峰，峰值和总变差 $O(1/T)$。将每块的权先取块首值，再还原，费用至多 $Cq/T$。块首权的总和至多 $O(T^{-1/2}/q+1/T)$，因为
$$
 \boxed{\displaystyle
 \int_{\mathbb R}D_T(s)\,ds
       =\frac{2a}{d_0\sqrt{2\pi T}},
 \qquad \frac{1}{\ln3}\int_{\mathbb R}D_T(s)\,ds
       =\frac1{\sqrt{2\pi d_0 v}}.}\tag{882}
$$
这里把时间主项延长至整轴只损失高斯尾，求和与积分误差 $O(1/T)$。代入 $Q$，总旋转误差 $O(T^{-1/2-1/22})$。乘每个 $\nu_{b,w}$ 并利用其和等于 $\nu(b)\ll1/b$，即得 (880)。时间 $T$ 有界时用 (771) 的常数上界。端点开闭的影响也已包含在旋转计数内。

若不用 (527)，可对任一固定的良有理逼近先让 $T$ 趋大，再令分母沿无穷列增大。$\ln2/\ln3$ 的无理性来自 $2^a\ne3^b$。于是对每个固定 $b$ 得 $o_b(v^{-1/2})$，以上分块证明同时给随 $b$ 可求和的支配。没有给端点以后位另行分配概率。
