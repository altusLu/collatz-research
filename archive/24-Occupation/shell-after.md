# XXIV　T359　单个普通区间的同末点对数只剩入口后的延迟和周期重访

[总览](README.md) · [原量下压](shell-pairs.md) · [未到入口](shell-before.md) · [精确系数](shell-profile.md)

取 $B_m,I_m,X,N$ 如 (924)，含其一般尺度条件。固定上端倍率用 2，换成任一固定 $D>1$ 也成立。记 $s_j=\nu\{H>j+1\}$，令 $w_C=\nu(C)=d_0d(C)$。有
$$
 \boxed{\begin{aligned}
 I_m&\ll \frac{1+\sum_{j=1}^m s_j^2}{m^2}
            +\sum_{C\in\mathcal C}\frac{w_C^2}{\ell_C},\\
 [\text{式 (221) 消失}]
    &\ \Longleftrightarrow\quad\liminf_m m I_m=0
     \quad\Longleftrightarrow\quad I_m=o(1/m).
 \end{aligned}}\tag{926}
$$
其中 $\mathcal C$ 只含额外周期分量。普通区间的统计没有对输入或末点另行配权。原量下一步可在**一个固定时刻的整数计数**上尝试。

## 1　首次入口的确定高斯上界

对 $1\le j\le N,\ t=N-j$，记
$$
 B_{m,j}(b)=\frac1X\#\{X<x\le 2X:\tau(x)=t,\ \psi_\mu(x)=b\}.
$$
对 $b\le e^m$，有
$$
 \boxed{\displaystyle
 B_{m,j}(b)\ll\frac{\nu(b)}m e^{-c(j/m)^2}+\frac{\eta(m)}b ,
 \qquad
 \sum_{j=1}^N\sum_{b>e^m}B_{m,j}(b)\ll e^{-c m}.}\tag{927}
$$
大目标按 $1/X\le 2/x$ 用 (665)、(663) 对至多 $N$ 个时刻求和。对小目标，$x\le 2^t b$ 说明有贡献必有 $t\gg m^2$。由 (667) 可贡献的符号格至多常数个，且 $s=-j/\kappa+O(m)$。对 $3\mid b$ 只有连续偶前驱。对单位可用 $1/b\ll\nu(b)$。在 (899) 的卷积证明中，$i>t/2$ 的误差绝对和至多 $C\eta(t)/b$。若 $|s|>\sqrt t$，把 $i>|s|/2$ 也删掉，仍是 $O(\eta(t)/b)$，允许缩小指数常数。于是余下的二项格 $p_{t-i}(s-u)$ 皆至多 $Ct^{-1/2}e^{-cs^2/t}$，因 $|u|\le i$。若 $|s|\le\sqrt t$ 直接用峰值即可。这证明 (927)。大目标和非单位误差均在求平方以前相加。

## 2　一个始终非负的时间核

令 $G_j=e^{-c(j/m)^2}$，$L_G=\sum_{j\ge1}G_j U^j\nu$。按 (923)、(927)，三角不等式给
$$
 \sqrt{I_m}\ll m^{-1}(1+\|1_{\ge3}L_G\|_2).
$$
展开 $L_G$ 的平方。两个源在非周期部分共同访问的第 $i$ 个点，两边时刻都至少为 $i$，故该项不超过 $G_i^2$，且两边在前 $i$ 步均未到主环。其总贡献至多 $\sum_i G_i^2 s_i^2\ll\sum_{i=1}^m s_i^2$，最后用 $s_i$ 不增及 $\sum_i G_i^2\ll m$。

在长度 $\ell_C$ 的额外环上，一条路径对单个环点的权至多 $1+C_0m/\ell_C$，全环权至多 $C_0m$。故该环的交叉项被 $C_1(m+m^2/\ell_C)w_C^2$ 控制。因 $\sum_C w_C\le z\le s_i$，所有线性项可吸收入 $\sum_{i=1}^m s_i^2$。这给出 (926) 首行，保留了重复到达。若式 (221) 消失，T110 排除所有非主分量，所以 $s_j\downarrow0$ 且无环项，得到 $m I_m\to0$。反向只用 (924)。

## 3　临界强度不能放宽

若有额外环则 $I_m$ 有严格正的下极限，若没有额外环但有逃逸分量，则 $I_m\asymp1/m$。上界由 (926)，下界由 (924) 和原式 (220)–(221) 的增长系数，或在 (925) 中只留一个非主单位入口的全部访问。仅证 $I_m=O(1/m)$ 仍允许某个固定小分量和主分量同时存在。
