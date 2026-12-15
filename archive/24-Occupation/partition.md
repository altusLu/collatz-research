# XXIV　T215　对多项式个标签同时作全变差估计

[本轮总览](README.md) · [条件矩形概率](conditional-clock.md) · [缩短步长](grid-transfer.md) · [原前缀](prefix-limit.md) · [首次低落点](stopped-law.md)

取 [式 (525)](prefix-limit.md) 的原始抽样和时钟。设 $D>0$ 固定，$F_a$ 将一对整数映到至多 $N^D$ 个标签上，允许标签规则随尺度和前缀奇步数变化。记 $\mathcal L$ 为概率律，$\|\mu-\nu\|_{\rm TV}=\frac12\sum_z|\mu(z)-\nu(z)|$。存在 $\gamma>0$，使
$$
 \boxed{\displaystyle
 \mathbb E_c\left\|
 \mathcal L(F_a(A_{k+L}(x),T^{k+L}x)\mid c)
 -\mathcal L(F_a(a+A_L(Z_a),T^L Z_a))
 \right\|_{\rm TV}
 \ll_{\epsilon,D}N^{-\gamma},\qquad a=A_k(c).}\tag{553}
$$
指数可以与 $D$ 无关。映射须预选，分出标签之后，可在每个 $c$ 各自选最不利的标签子集。若逐个标签套用 (525) 再求和，标签数大时会失去这个结论。

## 1　只对例外付标签数

沿用 [T201](grid-transfer.md)，先将列均值 $g$ 改为标签分布向量，检验的输出改为坐标单位向量。记 $d$ 为标签数，$d\le C_0M^D$。在单段取 $l=\lfloor(\log_2 P)/8\rfloor\gg\sqrt M$。对 $B_{i(I)}$ 的标签写 $z(t,r,I)$，$I$ 是计数格，$p_I$ 为相应的标准正态质量，外尾分作两格。(521) 的合流成功确保整个标签相同，故用选定候选替代真实标签的积分全变差至多
$O(1/R+\sqrt{\ln(2l)/l})$。

余下差向量为各格的和。先对整个范数积分作 $r\mapsto r+w$，再把候选标签移回 $r$。对每格的代价至多 $O(\delta(1+\max_i P3^i2^{-l}))$，按取整边界计数，和 $d$ 无关。对一个固定格，剩下要估计的是
$$
 \mathbb E_{r,w}\sum_z\left|D_z\right|,\quad
 D_z=\mathbb E_t b_{t,z}\big(1_{\{Y(t,r+w)\in I\}}-p_I\big),
 \quad b_{t,z}=1_{\{z(t,r,I)=z\}} .
$$
在给定 $r$ 时写 $g_z=\mathbb E_t b_{t,z}$。令 $B(r,t,t')$ 为 [式 (550)](conditional-clock.md) 的坏事件，包含所有可能失败的商对，未删掉 $t=t'$。对好商对，两个中心化指标乘积对同一个 $w$ 的平均由一个联合矩形和两个边缘控制，上界 $3l^{-c}$。平方后得
$$
 \begin{aligned}
 \mathbb E_w D_z^2&\le 3l^{-c}g_z^2+
                  \mathbb E_{t,t'} b_{t,z}b_{t',z}1_{B(r,t,t')},\\
 \mathbb E_{r,w}\sum_z |D_z|
    &\le \sqrt3\,l^{-c/2}+\sqrt{d\Pr(B)}
         \ll_{D,C,C_0} l^{-c/2}.
 \end{aligned}\tag{554}
$$
最后一步在坏项上使用柯西不等式和 $\sum_z b_{t,z}b_{t',z}\le1$，取 (550) 的 $A>2D+4$。好项直接用 $\sum_z g_z=1$，没有乘上 $\sqrt d$。

共有 $O(R^2)$ 格。取 $R$ 为 $l^\tau$ 的整数部分，$0<\tau<\min(1/40,c/8)$，得到向量版 (520)，左端改成 $L^1_r$ 中的全变差，右端为 $O(l^{-c_1})$，$c_1>0$。

## 2　只在最后中心化一次

沿 [式 (523)](grid-limit.md) 递归。在终段，(515)、(246) 所给的合流保证一切标签相同，因此终段列分布可统一换为其 $r$ 平均，误差 $O(M^{-1/20})$。向上逐层保留这些**常数分布的凸组合**。每个节点用三角不等式和非负权，总代价不超过最大路径误差和，故得到一个与 $r$ 无关的分布 $\nu_0$，使 $\mathbb E_r\|g(r)-\nu_0\|_{\rm TV}\ll M^{-c_2}$。

此时才将 $\nu_0$ 换成 $\mathbb E_r g(r)$，至多付两倍误差。若每层都作此中心化，全变差中的两倍因子会累积。再用 (522) 末尾的首尾修正及分段，得到 (524) 的平均全变差版。

最后，(526) 的合流也同时保持整个标签。$u$ 换成同一小段中任一点时，与参考律的全变差改变至多两列间的全变差。按 T203 在联合质量上补齐高三进制位，处理小 $k$ 及不典型 $a$，代价同阶。证得 (553)。此处控制的是大部分类的整张有限分布，仍未断言每个类的每个稀有格都具有小的相对误差。
