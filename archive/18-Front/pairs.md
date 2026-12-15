# XVIII　T57　把模 4 记分放回原前缀类

[总览](README.md) · [逐时刻分解](tail.md) · [两尺度 T50](../17-Landing/product.md) · [临界高度](height.md)

本页在标准正号上沿用 (83) 的 $N,b,a_N$，取 $h/a_N\to\infty$。允许任意 $0\le k\le N$，特别是原题的线性长度。给定 $c=x\bmod 2^k$，类内两端 $x,x'$ 独立均匀，包含自配对。这是抽起点的约定，完全不规定轨道后续位。记
$$
 D_x=h^{-1} S_+(Y_b,h),\quad d_c=\mathbb E_c D_x,\quad
 p_c=\pi_c(C_1),\quad g_*=2/\log_2(3+1/R_0)-1 .
$$
$R_0\ge32$ 为已核实到 1 的固定范围。下文的 $D$ 仍表示非主分量。

## 1　先保留一个指定对手，无外部依赖

设 $c_*=2/\log_2(3+1/R_0)$，$\ell_x=(1+c_*\log_2Y_b)/h$。对任意永久不到 1 的起点，所有奇输入都大于 $R_0$。于是 $0\le\log_2 Y_{b+h}\le\log_2Y_b-h+A_h(Y_b)\log_2(3+1/R_0)$，所以
$$
 g_*-\ell_x\le D_x\le1,\qquad \mathbb E\ell_x=O_{R_0}(a_N/h)
$$
（期望对全区间取）。写 $P_D=\langle p_c\pi_c(D)\rangle$。则
$$
 g_*P_D-O_{R_0}(a_N/h)
 \ \le\ \mathbb E[1_{\{x'\in C_1,\ x\in D\}}D_x]
 \ \le\ P_D .\tag{105}
$$
把 $D$ 换成任意非主分量的并集亦可。两个界不含该分量的最小元、周期或增长率。由于仍需真实分量标签，(105) 单独不能给出可计算的排除试验。

## 2　按类控制误差，只用 B 的式 (2)

对 $x\in C_1$，从到 1 起每一步都零分。置
$$
 r_x=1_{\{K<\infty\}}\min(1,(K-b)_+/h),
$$
未命中时按零计。则主分量上 $|D_x|\le r_x$。给定任意 $\epsilon>0$，由 [B 式 (2)](https://rstation.ai/problems/collatz/papers/102) 得到的[式 (91)](tail.md)和 (83) 保证 $\Pr(b+\epsilon h<K<\infty)=o(1)$。因为 $\epsilon h\gg a_N$ 且比 $30m$ 大，剩余有限点的时钟可在固定门槛后逐个吸收。这里先将 (91) 的容许失败概率任取小，再令 $N$ 增长。故 $\mathbb E r_x\le\epsilon+o(1)$，送 $\epsilon\downarrow0$ 即得 $o(1)$。**这一步没有使用 S 或 A。**

取 $e_c=\mathbb E_c(\ell_x+r_x)$。于是同时对每一类，
$$
 \boxed{g_*(1-p_c)-e_c\le d_c\le1-p_c+e_c,\qquad
 \langle e_c\rangle=o(1).}\tag{106}
$$
误差在类平均下消失，没有推出最大类误差消失。乘以任意 $[0,1]$ 值类权重都保留同一总误差。取权重 1 便在 B 单独成立时恢复 (96) 的均值比较，取 $p_c$ 则直接对准有向共存质量
$$
 g_*P\le\langle p_cd_c\rangle+o(1)\le P+o(1),\qquad
 P=\langle p_c(1-p_c)\rangle.
$$
从两种分量在同一类共存，到正号末段的有符号均值，中间无需再付层数、模数或稀疏系数。

## 3　两端均只读模 4 记分

设 $\rho$ 为任意固定 $0<\rho<g_*$，例如 $R_0=32$ 时可取 $1/8$。完全舍去未知分量标签，改算
$$
 q_c=\Pr_c(D_x<\rho),\qquad
 Z_{N,k,h}=\langle q_c d_c\rangle
          =\mathbb E[1_{\{D_{x'}<\rho\}}D_x].
$$
由 Markov 及第 1、2 节，$\langle|p_c-q_c|\rangle\le\mathbb E r_x/\rho+\mathbb E\ell_x/(g_*-\rho)=o(1)$。所以
$$
 \boxed{g_*P-o(1)\le Z_{N,k,h}\le P+o(1).}\tag{107}
$$
有限尺度 $Z$ 可为负。若要求非负目标，可把 $D_x$ 换为正部，代价至多 $\mathbb E(\ell_x+r_x)$。也可直接计算 $\langle q_c(1-q_c)\rangle=P+o(1)$。这两项测试各自只用同前缀两端的余数 3、0 计数和固定阈值，不需标出任何环或算首次相遇。它们的两尺度消失仍然待证。单尺度 $Z\to0$ 容许几乎所有类分别纯化成不同标签，和单尺度 T33 约束全体超时率的强度不同。

若另采 S、P，且存在反例，按 [T50 证明](../17-Landing/product.md) 在删除大分量之前的两尺度比较，$P_r+P_{\lfloor0.89r\rfloor}$ 有正下极限，只需 S、P。于是加上 B 后，(107) 的两尺度和也有正下极限。为得到该充分判据，无须再假定 A。每个尺度取自己的 $N=i-1,b_i,h_i$，满足 $h_i/\sqrt{N\ln N}\to\infty$ 即可。

## 4　T58　只求充分性时可以绕过有限迟到定理

另走一条独立路径。只用 [S](https://arxiv.org/html/2611.39424v1) 和 [J](https://rstation.ai/problems/collatz/papers/12)，固定 $\rho=1/8$。取 $s=\lfloor0.89r\rfloor$，两端用原 $k_i$，各取任意 $h_i/\sqrt{i\ln i}\to\infty$，不要求长度之比收敛。固定 $0<\xi<1/8$。记 $Z_i^+=\mathbb E[1_{\{D_{x'}<1/8\}}(D_x)_+]$，记
$$
 U_i(\xi)=\Pr(D_{x'}<1/8,\ D_x-D_{x'}\ge\xi).
$$
有正号反例则
$$
 \boxed{\liminf_r(U_r(\xi)+U_s(\xi))>0,\qquad
 \liminf_r(Z_r^++Z_s^+)>0.}\tag{108}
$$
这是两尺度的充分性。相对于 (107)，此处不需要近似恢复全部真实标签。

**证明。** 取 [XVI 状态耦合](../16-Mixing/coupling.md)的正号版。成功时 $T^{j+p}X=T^pY$，$b_r-j=b_s+O_\eta(\sqrt r)$，匹配位置早于两个窗口起点。$X,Y$ 各在 $r,s$ 端，伴点 $X',Y'$ 独立均匀。大端配对为原律，小端配对受原律的 $C_\eta$ 倍支配。称两端中窗长较短者为 $I$，另一端为 $J'$，等长任选，源记作 $x_I,x_{J'}$。

若存在反例，按 [J 的固定目标构造](../12-Diagnostics/inputs.md) 分别对 1 和某个固定的、不被 3 整除的反例奇数取前驱。于是两个伴点同时满足
$$
 K(x'_I)\le b_I+O(\sqrt r),\qquad K(x'_{J'})=\infty
$$
的概率至少为固定 $\alpha>0$。这项估计用未加成功条件的伴点联合律。按 (83) 及边缘支配，四点的起始对数高度都为 $O_\eta(\sqrt{r\ln r})$，除去概率 $o_\eta(1)$。前一伴点的 $D=o(1)$，后一伴点的 $D\ge g_*-o(1)>1/4$。

取 $\delta=(1/8+\xi)/2$。若 $D_{x_I}\ge\delta$，因 $D_{x'_I}=o(1)$，短端已触发 $U_I(\xi)$。否则由 [XIV (26)](../14-Variance/mod4.md)，短端窗口中在 $1,2$ 之外的步数至多
$$
 4 h_I D_{x_I}+B_+(Y_{b_I})\le(4\delta+o_\eta(1))h_I<h_I/2 .
$$
主环一旦进入便不离开，故短端已在窗口前半段入环。把短端窗口延长到 $h_{J'}$ 步，新增记分全为零。两窗口在共同状态之后起算，且起点只错开 $O_\eta(\sqrt r)$ 步。对两段等长度记分消去重叠部分，故
$$
 D_{x_{J'}}=(h_I/h_{J'})D_{x_I}+O_\eta(\sqrt r/h_{J'})\le\delta+o_\eta(1)<1/8 .
$$
这时用相反方向，长端的永久不到 1 的伴点得分至少 $g_*-o(1)>1/4$，所以两端差值大于 $1/8$。每端标准配对律可交换两点，故 $\alpha\le U_r(\xi)+C_\eta U_s(\xi)+\eta+o_\eta(1)$。固定 $\eta<\alpha/2$ 即得第一式。由 (26) 还得 $\mathbb E(D_x)_-=O(a_N/h)$，因此 $Z_i^+\ge\xi U_i(\xi)-O(a_N/h)$，有符号 $Z_i$ 同样具有此下界。这里没有证明任一固定单阈值两侧必分开。换成奇输入计数差时比例还要除以 2，所以这一条不能声称给出原 T36 的 $1/8$ 比例。

在两个 $h_i/i\to\infty$ 的窗口中，[F](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/) 的 $O(i)$ 步快点和 [P](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/) 的反例前驱可分别替代 J 的两次用途。此时全程只用第 VIII 轮的 S、F、P。临界短窗口不这样换。

**剩下的算术任务。** 一种具体的攻法是在 $D_{x'}<1/8$ 的固定伴点权重下压低本端的 $(D_x)_+$，或只压低 (108) 的低分与差值联合事件。单独估计 $q_c$ 的全局均值或对 $d_c$ 作中心化都不够。即使全区间的相位完全平衡，也允许 $q_c$ 与 $d_c$ 在同一批类中同时不小。[T55](control.md) 表明，只保留所有周期非负以及 (77) 的余数筛选无法排除这一情形。对照中的正分环仅有 $9/434$，不能把正号阈值 $1/8$ 用来识别它。
