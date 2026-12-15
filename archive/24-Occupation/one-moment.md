# XXIV　T207　式 (49) 的两个均方差可以换成任一单尺度

[本轮总览](README.md) · [原式 (49)](../15-Tails/transfer.md) · [同分量比较](../15-Tails/components.md) · [分量乘积](prefix-labels.md) · [原式 (33)](../14-Variance/bit.md)

沿用 $b_i=\lfloor\beta i\rfloor,\ h=5i-b_i$ 和原同前缀下半区配对。取任意 $r=r(i)\to\infty,\ r=o(i)$，**从第零步走原长度 $h$**。写
$$
 \begin{aligned}
 L_i(x)&=A_h(T^{b_i}x),\qquad a_C(h)=A_h(\min C)/h,\\
 W_{r,h}&=\mathbb E_r[(A_h(y)-A_h(y'))^2/h^2],\\
 V_i^{\rm end}&=\mathbb E_i[(L_i(x)-L_i(x'))^2/h^2].
 \end{aligned}
$$
令 $\nu(C)=q_C$，$G_i^+=\Pr_i(|L_i(x)-L_i(x')|\ge\lceil h/8\rceil)$。则
$$
 \boxed{\begin{aligned}
 W_{r,h}&=2\,\operatorname{Var}_{C\sim\nu} a_C(h)+o(1),\\
 V_i^{\rm end}&=2\,\operatorname{Var}_{C\sim\nu} a_C(h)+o(1),\\
 2p q-o(1)&\le G_i^+\le64\,W_{r,h}+o(1).
 \end{aligned}}\tag{535}
$$
这个均方差上界对每列单独的 $r$ 都成立，无 $\Psi$ 损失。原 T43 的 $r,s$ 任选一个即可。没有给出当 $r$ 极慢增长时可用的误差速率。

**证明。** 大端 [式 (37)](../15-Tails/components.md) 给 $\mathbb E_i|L_i(x)/h-a_{C(x)}(h)|=o(1)$。对小端先从 $b_r$ 起用同一式子，因为 $h/r\to\infty$。再将起点移回第零步，归一化计数改变至多 $b_r/h=o(1)$。也可对两端分别限制在有限批分量，比较首次到某个固定低点的时间，再按 (529) 去掉其余分量。每一对中两个边缘都保持原均匀律。平方差对两个 $[0,1]$ 自变量各为 2-Lipschitz，故误差可在求期望前直接相加。

用 [式 (530)](prefix-labels.md) 分别把两对的分量联合律换成 $\nu\otimes\nu$。检验函数 $(a_C(h)-a_D(h))^2$ 虽随 $h$ 改变，始终在 $[0,1]$ 内。两次独立抽分量后的平方差均值恰为两倍方差，得到前两行。对 $G_i^+$ 的上界用门槛 $1/8$ 的平方和 Markov 不等式。对下界用 [式 (33)](../14-Variance/bit.md) 和 (533)。上界处没有忽略恰好等于门槛的分量对，也未断言所有非主分量之间的差都小于门槛。

## 单个均方差的偏离代价

令 $\lambda_0=\log_2(3+2^{-48})$，$\eta_0=1/\lambda_0-1/2>1/8$。有
$$
 \boxed{\begin{aligned}
 2\eta_0^2 p q-o(1)
 &\le W_{r,h}\le (1-p^2)/4+o(1),\\
 [\text{式 (221) 消失}]
 &\Longleftrightarrow \liminf_i W_{r,h}=0
 \Longleftrightarrow \liminf_i G_i^+=0 .
 \end{aligned}}\tag{536}
$$
第一行也适用于 $V_i^{\rm end}$。下界可只用验证到 32 的较小常数。由 [有限验证](cycles.md)，任意固定非主分量的轨道全程高于 $2^{48}$。按奇输入逐步相乘，
$$
 a_C(h)\ge (1-h^{-1}\log_2\min C)/\lambda_0,\qquad
 a_{C_1}(h)=1/2+O(1/h).
$$
故对一个主分量、一个固定非主分量，差的绝对值下极限至少是 $\eta_0$。对任意固定有限批分量同时成立，再令余者总质量趋零，得到第一行下界。所有固定分量的计数比最终都在 $[1/2-o(1),1]$ 内，所以除主主配对之外至多付 $1/4+o(1)$，同样先取有限批，得上界。因 $p>0$，用 (535) 和 T110 即得等价。

**后果。** 若 $W_{r,h}$ 有收敛到 0 的子列，就已排除正号反例。反过来若式 (221) 成立，所有这些均方差与尾率都趋零。对非主分量的计数比可能随 $h$ 振荡，(535) 没有无条件给出 $W_{r,h}$ 的极限常数。将原来两个小尺度改为一个，仍未证明其消失。
