# XXI　T84–T85　校准两尺度边缘，给出第三档的反向界

[本轮摘要](README.md) · [第三档上界](third.md) · [末点混合](renewal.md) · [此前的支配型耦合](../16-Mixing/coupling.md)

这里采用 [S 的标准平移界](https://arxiv.org/html/2611.39424v1) 和 [Q 的联合混合](https://rstation.ai/problems/collatz/papers/5)。目标是用同一个不变标签同时预测两端，再用两个独立前缀的方差之和限制预测能力。此前小端只有常数倍支配，对确定下界的系数还不够。

## T84　按候选时刻计数，不取首个命中

记 $s=\lfloor0.89r\rfloor$，$n=r-1,m=s-1,\Delta=n-m$。写 $\mu_l$ 为 $[1,2^l]$ 的均匀律。存在正整数对 $X,Y$，满足
$$
 \begin{aligned}
 &d_{\rm TV}(\mathcal L(X),\mu_n)+d_{\rm TV}(\mathcal L(Y),\mu_m)=o(1),\\
 &X\bmod2^{k_r}\ \text{与}\ Y\bmod2^{k_s}\ \text{独立，后者精确均匀},\\
 &\Pr(F(X)\ne F(Y))=o(1)\quad\text{对任一沿 }T\text{ 不变的标签 }F.
 \end{aligned}\tag{184}
$$
$Y$ 可稍越过原范围，始终以实际正整数测试标签。全变差只用于比较有界统计量。若需强制 $Y$ 回到区间，可保留其低 $k_s$ 位再重抽高位，仅改变 $o(1)$ 质量。

### 构造和大端分布

固定 $0<\epsilon<1$，令 $W=\lfloor n^{2/5}\rfloor$，$L=\lfloor n^{1/4}\rfloor$，
$$
 v_*=\Delta/g,\quad |v-v_*|\le n^{0.55},\qquad
 \theta_v=\lceil\lambda v\rceil-\lambda v<\epsilon,\quad
 j(v)=\Delta+\lceil\lambda v\rceil .
$$
在所有合格整数对 $(X,v)$ 上等权，其中 $1\le X\le2^n$，并要求
$$
 a=A_{j(v)}(X),\qquad 0\le d=v-a\le W .\tag{185}
$$
充分大 $n$ 时，$j/n\to0.11\beta=0.53007\ldots$，故 $k_r\le j$ 且 $k_s\le n-j$，两个不等式都有线性余量。

先在原均匀 $X$ 上计数。取 $v_0$ 为最靠近 $v_*$ 的整数（不要求角度条件），令 $D=A_{j(v_0)}(X)-j(v_0)/2$。通过完整字的二项计数和对整个候选窗用并集界，除去概率 $O_B(n^{-B})$ 的集合有
$$
 |D|\le n^{0.52},\qquad
 \max_v |A_{j(v)}(X)-j(v)/2-D|\le n^{0.34}.
$$
第二个界只需长度 $O(n^{0.55})$ 的确定区间。于是 $d=\alpha(v-v_*)-D+O(n^{0.34})$。不加角度条件的合格集包含一个长度 $(W-O(n^{0.34}))/\alpha$ 的区间，也包含于长度 $(W+O(n^{0.34}))/\alpha$ 的区间。两者都在候选窗内。

任意连续长整数段中，$\theta_v<\epsilon$ 的比例为 $\epsilon+o_\epsilon(1)$，对起点一致。可先用连续周期函数从两侧逼近区间指标，再用三角多项式一致逼近连续函数。每个固定非零频率的指数和由等比求和一致有界，因为 $\lambda$ 无理。故对好 $X$，可选数为 $(\epsilon/\alpha+o_\epsilon(1))W$。坏集每点至多 $O(n^{0.55})$ 个候选，贡献可忽略。合格对总数除以 $2^n$ 也有相同渐近。所以按合格对等权得到的大端与 $\mu_n$ 的距离为 $o_\epsilon(1)$。

### 低位独立和小端边缘

令 $Z=T^j X$。给定所选对，独立均匀抽取 $U\in\{0,\ldots,3^{d+L}-1\}$，设
$$
 Y=3^d Z+U.\tag{186}
$$
固定 $v$、前 $j$ 位字与 $U$ 时，(185) 已确定。$X=c+2^j q$，$1\le c\le2^j$，$q$ 仍均匀遍历 $0,\ldots,2^{n-j}-1$。$Z$ 的公差为 $3^a$，$Y$ 的公差为 $3^v$。大前缀已知，小前缀完全均匀，故二者独立。这里用的是**全部合格对等权**。若先均匀选 $X$ 再在候选中选 $v$，选中概率中的分母可能依赖尚未揭示的位。

估计小端的整个分布要换一种条件划分。对每个固定 $v$，在原均匀大端上用 [式 (168) 后的简化](renewal.md)，保留 $a$ 和低 $L$ 位三进制余数。条件 (185) 只筛 $a$。将**未归一化**的误差对 $O(n^{0.55})$ 个 $v$ 求和，再除以 $(\epsilon/\alpha+o_\epsilon(1))W$，损失仍为 $o_\epsilon(1)$。不能在固定整个前缀后调用 Q。

简化后 $Z$ 均匀遍历公差 $3^L$、上端 $2^{n-j}3^a$ 的一个剩余类。乘 $3^d$ 后加 $U$ 恰把每点扩成相邻的不重叠整块。所得区间与 $[1,2^{n-j}3^v]$ 两端各差 $O(3^{d+L})$。因 $d+L=o(n)$ 且 $2^{n-j}3^v=2^{m-\theta_v}$，其与 $\mu_m$ 的距离为 $O(\epsilon)+o(1)$，混合后仍成立。

### 匹配标签

回到固定 $v$、前 $j$ 位和 $U$ 的真实数列。取 $l=\lfloor n/10\rfloor$，所有涉及的奇公差数列都等频覆盖低 $l$ 位。按 [S 的位移形式](../11-Foundations/conditional.md) 采用[定理 13.19 的标准情形](https://arxiv.org/html/2611.39424v1)，对确定位移 $h\ge0$，标签失配率至多 $O(\sqrt{(1+\ln(2+h))/l})$。平衡合流足以使两个标签相同。

对奇数 $z$ 用 $Tz=T(3z+1)$，对偶数 $z$ 用 $T(z+1)=T(3z+4)$。先在整列上分别为 $z$ 与 $3z$ 的位移 1、4 付出代价，再按奇偶取子集。乘一次 3 成本 $O(l^{-1/2})$。共乘 $d$ 次，末次平移 $U$。由 $F(X)=F(Z)$，
$$
 \Pr(F(X)\ne F(Y))\ll W/\sqrt l+\sqrt{(1+W+L)/l}=o(1).
$$
先固定 $\epsilon$ 取极限，再令 $\epsilon$ 下降，或选对角序列，得 (184)。平移成本中保留了位移长度。没有把两个原始完整前缀相同的点直接按小位移处理。

## T85　两个独立预测的方差不能重复计入

取 $F=1_C$，记 $p_i,p_{i,c},V_i$ 如 [式 (181)](third.md)，$p$ 如 [式 (178)](constant.md)。在 (184) 的联合律上令
$$
 Z_r=p_{r,X\bmod2^{k_r}}-p_r,\qquad Z_s=p_{s,Y\bmod2^{k_s}}-p_s .
$$
小前缀精确均匀且与大前缀独立，$\mathbb E Z_rZ_s=0$。两个边缘各差 $o(1)$，故 $\mathbb E(Z_r+Z_s)^2=V_r+V_s+o(1)$。又因 $F(X),F(Y)$ 失配率为 $o(1)$，并在各自均匀律下按类取条件期望，
$$
 \mathbb E[(F(X)-p)(Z_r+Z_s)]=V_r+V_s+o(1).
$$
展开 $\mathbb E(F(X)-p-Z_r-Z_s)^2\ge0$，用 $p_r\to p$，即得
$$
 \boxed{V_r+V_s\le p(1-p)+o(1).}\tag{187}
$$
整个计算都在未按合流成功筛选的联合律上。再用 (182) 两次，
$$
 \boxed{\displaystyle
 p(1-p)-o(1)\ \le\ J_3(r)+J_3(\lfloor0.89r\rfloor)\
                 \le\ 2p(1-p)+o(1).}\tag{188}
$$

**这条界的两端都重要。** 如果 $0<p<1$，即使大端的主分量几乎被前缀完全预测，小端也必留下相应的类内混合。反之，证明上界消失仍需要排除中间密度。没有得出单尺度的正下界。

只用 S、Q，沿某一列两尺度和消失等价于 $p\in\{0,1\}$。另加 [P 的固定目标正下密度](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，目标 1 给 $p>0$。若有反例，沿其轨道先到奇数再走一完整奇步可得一个不被 3 整除的固定正奇目标，它的全部前驱均不在 $C$，故 $p<1$。综上，在 S、Q、P 下有
$$
 \begin{aligned}
 &\liminf_r\{J_3(r)+J_3(\lfloor0.89r\rfloor)\}=0\\
 &\quad\Longleftrightarrow\quad
 \lim_K\mathcal B_K/K=\ln(4/3)/2
 \quad\Longleftrightarrow\quad p=1
 \quad\Longleftrightarrow\quad \forall x\ge1,\ H(x)<\infty .
 \end{aligned}\tag{189}
$$
单用 Q、P 已足够得到后三者的等价。只用 S、J 的第三档充分性另见 [式 (183)](third.md)。这些等价关系没有判定其中任何一个开放断言的真值。
