# XXIV　T401　用同一批整数的提前计数归一化，得到没有幂次误差放大的原量上界

[总览](README.md) · [普通整数负尾](negative-ratio.md) · [时钟格](negative-clock.md) · [投影](deficit-square.md)

沿用 (1046)，写 $r=r_N,\ u=r/\sqrt N$，并置
$$
 j_0=\lfloor\kappa(r-1)\rfloor+1,\quad
 M=\lfloor\kappa\sqrt N/(1+u)\rfloor,\quad
 D_l=\Pr_Y\{J\ge j_0\},\quad
 B_l=\Pr_Y\{S_N\le-r\}.
$$
$J=N-\tau_\mu(x)$，$Y=2^l$。当 $l$ 充分大时 $D_l>0$。在 $D_l=0$ 的有限例外时刻把 $L_l$ 定为零，其余取
$$
 \boxed{\begin{aligned}
 L_l&=1-B_l/D_l
     =\frac{\#\{x\le Y:J\ge j_0,\ S_N>-r\}}
                 {\#\{x\le Y:J\ge j_0\}},\\
 0\le L_l&\le1,\qquad L_l\longrightarrow 1-p,\\
 c\,U_M/M&\le L_l\le C(1+U_M)/M
                    \qquad(l\text{ 充分大}).
 \end{aligned}}\tag{1049}
$$
这个分母可在 $N-j_0$ 步内检查。$B_l$ 与 (1046) 的分子取同一批整数。相比 (1048)，这里使用同一个入口的实际位置，不将转动相位误差当成入口后迟到。第一个分式等式在 $D_l>0$ 时使用。

## 1　先核对两件事确有包含关系

$s_j=\nu\{H>j+1\},\ U_M=\sum_{j=1}^M s_j$。在主分量上，$H(x)\le N$ 时用 (1047) 证明的恒等式及 (399)，得到
$$
 -S_N\le (J-H(b))/\kappa + \frac{2(d_0+0.379)}{\ln3}
                              < (J-H(b))/\kappa+1 .
$$
用到 $0\le\ln Y-d_0 N<d_0$。若 $H(x)>N$，此前的修正同样以首次到 1 的修正为上界，故 $-S_N<1$。非主分量在入口前全部点互异，修正至多 $0.147$，遇到入口后每步至多 $\ln(10/9)$。所以 $-S_N<1+\gamma_*\max(J,0)/\kappa$。因此
$$
 \boxed{\begin{aligned}
 S_N\le-r,\ H(b)<\infty &\ \Longrightarrow\ J\ge j_0+H(b),\\
 S_N\le-r,\ H(b)=\infty &\ \Longrightarrow\ J>\kappa(r-1)/\gamma_* .
 \end{aligned}}\tag{1050}
$$
$r\ge1$，这就证明 $B_l$ 的事件包含于 $D_l$ 的事件。由 (1040)，$D_l/b_N\to1$，结合 (1046) 得 $L_l\to1-p$。第二行右端对充分大的 $l$ 超过 $j_0+M$，因为 $r/M\to\infty$。

## 2　短段逐格计数，得到相对界

取固定大 $D$。在 $b\le N^D,\ 3\nmid b$ 及 $j_0\le j<j_0+2M$ 上，第 (1041) 式及其后单格计算给
$$
 \Pr_Y\{J=j,\ \psi=b\}\asymp_D \nu(b)b_N/M .
$$
下界需要逐个 $b,j$。在 (1040) 证明的端点替换中可先把 $K$ 取到足够大的 $\ln N$ 倍数，使**全部**端点误差和格截断误差小于 $N^{-D-10}$，从而也小于任何一格主项的固定小比例。这里 $\nu(b)\gg1/b$，$v_j\in(1,3]$，且 $j/(\kappa\sqrt N)=u+O(1/(1+u))$，故 $\varphi(j/(\kappa\sqrt N))/\sqrt N\asymp b_N/M$。未用短段上的相位均匀性。按 (665)、(663)，选 $D$ 足够大可使 $b>N^D$ 的实际权与极限权都小于 $b_N/N^3$。

对每个这样的 $b$，从 $j_0$ 开始的 $\min(M,H(b))$ 个格全部由 (1050) 排除在 $B_l$ 之外。逐格加总再除以 $D_l\asymp b_N$，得到 $L_l\ge cU_M/M-O(N^{-2})$。因 $s_1\ge\nu(7)>0$，可吸收末项。

反向，先把 $H(b)\ge M$ 的全部入口用 (1040) 整体估计，对 $L_l$ 的贡献至多 $C\sum_{H(b)\ge M}\nu(b)+O(N^{-2})$。对其余 $b$，再删 $x<YN^{-D}$，将剩余样本分成 $Ye^{-d-1}<x\le Ye^{-d}$，$0\le d\le D\ln N$ 为整数。若 $J\ge j_0$ 但 $S_N>-r$，按第 1 节的主分量恒等式及 $\Delta_{H(x)}\ge0$ 必有
$$
 j_0\le J<j_0+H(b)+C(1+d).
$$
若 $J<H(b)$ 此界也直接成立。上端小于 $j_0+2M$。固定 $d,j,b$ 时有贡献的 $S_t$ 只有常数个，由 (667) 及对数区间长度为 1 得出，其位置与 $-j/\kappa$ 相差 $O_D(\ln N)$。按 (1041) 取空头部，或将全部头部求和，单格质量至多 $C b_N/(M b)$，乘 $x/Y\le e^{-d}$ 即可。非单位在这些时刻的总贡献指数小。对 $d$ 求和用 $\sum(1+d)e^{-d}<\infty$，故此部至多 $C M^{-1}\sum_{H<M}(1+H)\nu(b)$。合并得到 (1049) 的上界。

## 3　直接代回完整平方和

由 $\sum_{j\le M}s_j^2\le d_0 U_M,\ z\le U_M/M$ 及 (681)–(683)，有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_M(2^M)}M\le \frac{\mathcal E_M}M
 \ \ll\ M^{-1}+L_l+ M L_l^{21/10}.}\tag{1051}
$$
若无额外周期，最后一项可以删除。即使没有消失速率，只要 $\liminf L_l=0$，先由 (1049) 得 $p=1$，再用 (633) 即可推得所有时刻的消失。这里没有把某一列 $M$ 的界当成对相邻时刻自动单调。使用 $L_l$ 的代价是需要分母中的有限入口识别。若只研究等价性，(1046) 连这一步也不用。

式 (1051) 仍要求控制明确的整数集合。尤其在入口已经很早、后面仍有多步可走时，须说明奇步数为何确实落在负尾内。时钟本身的局部极限定理不能给出这一步。
