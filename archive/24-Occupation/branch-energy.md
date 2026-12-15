# XXIV　T438　只保留未与较小轨道相遇的起点，给式 (221) 一个有理门槛

[总览](README.md) · [有理数的定义](first-branch.md) · [移位后的合并](relative-lag.md) · [全时钟](lag-energy.md) · [计算](meeting-test.md)

以 $J=J(R,t)$ 如 (1150)，$L=L_t$ 如 (1152)，$C_L=1+2L/31$，令
$$
 P_J=\min\{j\ge1:1-3^{a_j}/2^j<a_j/(3R)+C_L J/3\},
 \qquad a_j=\lfloor j\log_3 2\rfloor .
$$
只要走到 $t$ 步，所有时刻的相遇都可使用。整个平方和满足
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll \frac L n+
       \left(1+\frac n{P_J}1_{\{P_J<n\}}\right)
                  \left(L^{2-g} J+R^{-g}\right)^2,\qquad
                      g=0.0626 .}\tag{1153}
$$
若 $t\le400$，可直接以 (1147) 及 (1152) 的等号代替，费用较低。对更大的 $t$，也可在两种检验间取小。

## 1　把所有时间差都收进去

用 $L=L_t$ 的 (1144)，有 $L\ge B+48t$。因此 (1146) 的证明只需将 $K$ 换为 $L$，倒数和估计仍是 $O(L^{2-g}/b)$，平均时间仍是 $O(L)$。按 (1152)，所有 $b\le R$ 且 $H(b)>t+h_Y$ 的真代表都在 $\mathcal J_{R,t}$。对每个非主周期点 $x\le R$，其代表也在表内，给定代表和有符号时差，至多对应一个周期点。把 $(1+|d|/L)^{-32}$ 对 $d$ 求和，即得低周期点的倒数和至多 $C_L J$。按 (1130) 推出每个非主环长至少 $P_J$。再按 (1147) 的证明在**固定源** $\nu$ 上分别计入总权和延时，得到 (1153)。

取 (1131) 的分母 $v$，$R=v^2,\ n=\lfloor v^{5/4}\rfloor,\ t=5\lceil\log_2R\rceil$，则
$$
 \boxed{\displaystyle
 4v C_L J(v^2,t)\le1\quad\Longrightarrow\quad
            \frac{\mathcal E_n}n\ll n^{-1/3125}.}\tag{1154}
$$
因为 $d_j\ge 1/(4v)$ 对 $1\le j\le v/2$，而右方周期检验量至多 $1/(6v)+1/(12v)$。又 $L\ll(1+\ln v)^{12}$，故 $L^{2-g}J\ll v^{-1}(1+\ln v)^{12(1-g)}\ll v^{-2g}$。固定负幂来自高处余项，仍使用了 $g>1/16$。若该数值条件在无穷多上述分母处成立，即给式 (221) 的消失上界。现有有限核验尚未给出这一步。

## 2　极限恰是每个非主分量的一笔倒数

对每个非主分量 $C$ 记 $m_C$ 为其中最小的正模 3 单位。取任意 $R\to\infty$、$t\ge L_{\lceil\log_2R\rceil}^{\rm read}$，这里 $L_m^{\rm read}=m+\lfloor8m/15\rfloor$，与上面的辅助参数 $L_t$ 不同。则
$$
 \boxed{\displaystyle
  \lim J(R,t)=\sum_{C\ne C_1}\frac1{m_C},\qquad
  \sum_{m_C>X}\frac1{m_C}\ll X^{-g},\qquad
  [\text{式 (221) 消失}]\iff\liminf J(R,t)=0.}\tag{1155}
$$
只要 $b$ 合格，$T^i b\ge b$ 对 $i\le t$，因此 $b\in B''$。该集合的倒数可和并有上述尾界。对固定 $b>Y$，若存在同分量的更小单位 $y$，两者有一个有限的相遇见证，所以 $b$ 最终被删。否则 $b$ 必为某个 $m_C$，从不被删。所有非主分量均有单位且 $m_C>Y$，用支配收敛即得首式。最后用 T110。

这里的极限不是分量密度的平方和。狭义的轨道交集已足够，因为正整数单值映射中，同一分量中任意两条路径在有限步后会合。不能从 $J$ 丢掉一个一直不与较小源相遇的固定整数。
