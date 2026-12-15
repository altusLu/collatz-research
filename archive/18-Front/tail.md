# XVIII　T53　穿过临界区以后的逐时刻分解

[总览](README.md) · [T52 的逐时刻比较](boundary.md) · [原 T33](../14-Variance/mod4.md) · [T50 的分量对](../17-Landing/product.md)

本页只讨论 $3x+1$，只采用 S 和 [B 的式 (2)](https://rstation.ai/problems/collatz/papers/102)。S 见[上一页](boundary.md)。B 用来把多项式以上的下降连接到固定小整数。无须假设存在天然密度、全部轨道最终周期，或逃逸轨道有增长极限。

## 1　从 $2^m$ 到固定低区只留短暂过渡

沿用 $m=\lceil N^{2/5}\rceil,\ \tau=\min\{j:Y_j\le2^m\}$。对于任意 $\epsilon>0$，存在固定 $B_0$，使
$$
 \Pr(\tau<\infty,\ \text{在 }\tau\text{ 至 }\tau+30m
       \text{ 间未见不超过 }B_0\text{ 的奇数})<\epsilon\tag{91}
$$
对充分大 $N$ 成立。

**证明。** 对原源用 [XV 式 (43)](../15-Tails/landing.md)。在每个 $l_0<l\le m$，将 $[1,2^l]$ 中前 $l$ 位奇步数超过 $0.55l$ 的奇数标坏。所占整区间比例至多 $e^{-l/200}$。由 B，实际首次奇落点缺失或标坏的总概率，按层求并至多
$$
 \sum_{l>l_0} C e^{C\sqrt l}(e^{-l/200}+2^{-gl}),\qquad
 g=1-H_2(\log_3 2)+1/351 .
$$
选固定大 $l_0$ 令其小于 $\epsilon$。从 $\tau$ 开始至第一个不超过 $2^m$ 的奇数至多 $m$ 步。从第 $l$ 层的首次奇落点开始，至 $l'=\max(l_0,\lfloor0.9l\rfloor)$ 层至多 $l$ 步便落到数值区间内。否则乘积式使末点对数至多 $0.55\lambda l+O(l2^{-l'})<l'$。再折半至奇数至多 $l'$ 步。由于各层嵌套，取得的正是下一层的首次奇落点。各阶段合计小于 $30m$，$B_0=2^{l_0}$。整个证明使用原区间的首次落点上界，从未在 $Y_\tau$ 上重新套用均匀起点定理。

以 $\mathcal P$ 表示所有最终周期分量，$\mathcal E$ 表示所有永不重复的起点。对 $\mathcal P$ 中每个分量 $C$，其环为 $O_C$，奇输入比例为 $a_C$，记 $\sigma_C=2a_C-1$。若 $C=C_1$ 则 $\sigma_C=0$。由 (90)、(91)，一致对 $j\ge N-1$，
$$
 \Pr(\tau\le j,\ x\notin\mathcal E,\ Y_j\notin O_{C(x)})=o(1).
 \tag{92}
$$
先删去 $\tau\in[j-32m,j]$。其余成功者在 $j-2m$ 前经过 $B_0$ 内的一个固定整数。对于其中最终周期者，所有剩余入环时间有固定的有限最大值。取上极限再令 $\epsilon\downarrow0$。同理，逃逸者在 $\tau\le j$ 后仍在任一固定高度以下的联合概率为 $o(1)$，因为对有限个不重复轨道，每个有限区间都只被访问有限次。先固定高度，再选择 $B_0$，最后令 $N$ 增大。

## 2　周期相位在整个源区间上抵消

对固定周期 $O$，长度 $q$，取 $z\in O$。则
$$
 \sup_{j\ge N-1}
 \left|\Pr(Y_j=z)-q^{-1}\Pr(Y_j\in O)\right|\to0 .\tag{93}
$$
给定小 $\delta>0$，对每个 $a\bmod q$ 选取固定正整数 $t\equiv a\bmod q$ 和 $u$ 使 $|t-u\lambda|<\delta$。存在性由 $q/\lambda$ 无理及其整数倍小数部分稠密得到（抽屉原理先取任意小的非零步长，再用其倍数铺满圆周）。正号在 (87) 可取 $L=1$。于是 $Y_j,Y_{j-t}$ 的律相距 $O(\delta)+o_\delta(1)$。落在环上的概率单调不减，所以这 $t$ 步新入环者也至多占此误差。已在环上的质量只作 $t$ 步轮换，故当前环上各点质量两两相差 $O(\delta)+o_\delta(1)$。先固定 $\delta$ 再送零即得 (93)。这是整体结论，不能对给定长前缀重新条件化。

对任意 $\epsilon>0$，由 (91) 可保留有限多个在 $[1,B_0]$ 有代表的分量，舍去 $\tau\le j$ 中其余分量至多损失 $\epsilon+o(1)$。保留的周期本身都在 $[1,2^m]$ 内，对充分大 $N$ 成立。故可将 (92) 与 (93) 合用，把已下降的整个周期部分逐时刻替换为周期平均，误差一致为 $o(1)$。

## 3　T33 的逐时刻公式

置 $c_\lambda=2/\lambda,\ \gamma=c_\lambda-1$，$V(y)=e(y)+c_\lambda\log_2 y$。对 $j\ge0$ 定义
$$
 \begin{aligned}
 p_j(C)&=\Pr(x\in C,\tau\le j),&
 p_j^e&=\Pr(x\in\mathcal E,\tau\le j),\\
 G_j&=\mathbb E[1_{\{x\in\mathcal E,\ \tau\le j\}}
                      (V(Y_j)-V(Y_\tau))].
 \end{aligned}
$$
未进入时被积项取零。减去实际入口势值可消除新增入口的边界项。由于 $Y_\tau\le2^m$，$G_j\ge-1-c_\lambda m$。于是
$$
 \boxed{\frac{\Delta_j^+}{M}=
 \sum_{C\in\mathcal P\setminus\{C_1\}}\sigma_C p_j(C)
 +\gamma p_j^e+G_{j+1}-G_j+o(1),
 \qquad \text{一致对 }j\ge N-1.}\tag{94}
$$

**证明。** $\tau>j$ 部分用 (86)，$\tau\le j$ 的最终周期部分用第 2 节。其余用逐点式
$$
 s_+(y)=\gamma+V(T_+y)-V(y)
         -c_\lambda e(y)\log_2(1+1/(3y)).
$$
最后一项在已下降的逃逸者上平均为 $o(1)$，因为固定低点的联合概率已由 (92) 后的论证控制，高点上可统一取小。入口新增项在 $G_{j+1}$ 中恰为零。取任意固定误差做上述分解再放开即可。

**区别。** 一个未知非主周期产生持续的正均值。逃逸项还带有势值差分，可以在单独某些时刻为负。未证明 $G_{j+1}-G_j=o(1)$。不能因不重复轨道最终离开每个有限区间就作此推断。

## 4　单尺度对共存质量的约束

设 $b=\lfloor\beta(N+1)\rfloor$，$h/a_N\to\infty$。记 $p_\infty=\Pr(K=\infty)$，$\pi_c(C)$ 为原前缀类的分量权重。由 (83)，$\sum_{j=b}^{b+h-1}\Pr(\tau>j)/h=o(1)$，且 $|G_b|=O(a_N)$。对 (94) 作望远镜求和，得
$$
 D(b,h)=\sum_{C\in\mathcal P\setminus\{C_1\}}\sigma_C\Pr(x\in C)
       +\gamma\Pr(x\in\mathcal E)
       +G_{b+h}/h+o(1).\tag{95}
$$
固定已验证范围 $R_0\ge32$，置 $g_*=2/\log_2(3+1/R_0)-1>0$。非主周期一圈的乘积式保证 $\gamma>\sigma_C\ge g_*$。逃逸差分和的负部为 $o(1)$，而 $G_{b+h}/h\le (1-\gamma)\Pr(x\in\mathcal E)+o(1)$，因为每步对数增长至多 $\log_2(3/2)$ 加上奇步修正，逃逸轨道的互异奇输入使修正和至多 $O(\ln(h+1))$，起始势取 (83)。因此
$$
 g_*\,\langle\pi_c(C_1)\pi_c(D)\rangle\le
 g_*p_\infty\le D(b,h)+o(1)\le p_\infty+o(1)\tag{96}
$$
对任意固定非主 $D$ 都成立。该式为有向配对。若要对所有非主分量相加，先用并集版本。

同理 (91) 和 (83) 使 $\Pr(b+h<K<\infty)=o(1)$，因为一旦在 $[1,B_0]$ 出现，能到 1 的那些固定点剩余用时有有限上界。由此即使 $h=o(N)$，在所列增长条件下，末段均值的非消失也不能归因于大量有限迟到者。这一迟到估计只用 B 和库内初等推导。

若没有正整数反例，(94) 使 $\sup_{j\ge N-1}|\Delta_j^+|/M\to0$，覆盖整个临界区和任意晚时刻。如果另取 [P](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，有反例则 (96) 的中项有严格正下界。尚未在不预设结局时证明该逐时刻上界趋零。式 (94) 处理了到达小区间前的全部推前偏差，留下的质量正是需攻克的部分。
