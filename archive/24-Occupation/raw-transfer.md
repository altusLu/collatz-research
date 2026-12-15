# XXIV　T220　同刻的前缀误差小于临界碰撞尺度

[本轮总览](README.md) · [单段估计](local-transfer.md) · [单点上界](lag-average.md) · [未平滑极限](raw-prefix.md)

设 $x$ 在 $1,\ldots,2^N$ 上均匀，$0\le k\le(1-\epsilon)N$，$c$ 为 $x\bmod 2^k$ 的正代表，$a=A_k(c)$，$M=N-k$，$Z_a$ 均匀取自 $1,\ldots,2^M3^a$。设
$$
 n\ge\beta k+\epsilon N,\qquad L=n-k,\qquad
 R\asymp\sqrt N,\quad r_R(y)=\#\{0\le j<R:T^j y=y\}.
$$
可取任意整数 $R$ 满足给定比例上下界。记
$$
 p_c(y)=\Pr(T^n x=y\mid c),\quad
 p_a^*(y)=\Pr(T^L Z_a=y),\quad
 \|q\|_{[R]}^2=\sum_{y\ge3}|q(y)|^2/r_R(y).
$$
存在 $\gamma>0$，有
$$
 \boxed{\displaystyle
 \mathbb E_c\|p_c-p_a^*\|_{[R]}^2
       \ll_\epsilon N^{-1/2-\gamma}.}\tag{567}
$$
隐常数也依赖 $R/\sqrt N$ 的界。一样可以把 $y=1,2$ 加入求和，或把每个 $y$ 进一步按累计奇步数分开，参考端使用 $a+A_L(Z_a)$。本页不加入任何随机时差。

## 1　任一节点的总体范数

用 [T219](local-transfer.md)，取 $v(b,y)$ 为坐标 $(b,y)$ 或只取 $y$ 的单位向量乘 $r_R(y)^{-1/2}$，需要时将主环置零。以下给 $P=3^s2^{-d}\ge1,\ s,d\le C M$，当前剩余时钟 $D\ge\beta\log_2 P+\epsilon_1 M$，$0<\epsilon_1\le1$。$b$ 可任意。所有节点上 $R\asymp\sqrt M$。令 $g$ 为相应列均值，$\bar g=\int_0^1g(r)dr$。由 $P(t+r)$ 在 $[P,P(J+1)]$ 连续均匀，$\bar g$ 与 $[1,\lfloor PJ\rfloor]$ 上的整体均值相差 $O(1/J)$。

普通区间对数高度 $\ln(PJ)\asymp M$，剩余时间 $\gg M$。由 [式 (543) 第一行](lag-average.md)，各末点质量除以 $r_R$ 一致为 $O(M^{-1/2})$。具体可在其时间参数取固定小比例的 $M$，余下全部时间放进非负的 $j$。将质量再分到计数坐标不增加平方和，故
$$
 \|\bar g\|\ll M^{-1/4}.\tag{568}
$$
该上界与是否有非主分量无关。

## 2　误差递归

在 $q=\log_2 P\le M^{1/4}$ 时，两个固定 $r,r'$ 的起点差只有两个候选，绝对值至多 $P+1$。用 $v_0=\lfloor c_1 M\rfloor$，$c_1$ 充分小，按 (515)、(246) 平衡合流，得
$\|g-\bar g\|_{2,r}\ll M^{-3/8}$。在 $q>M^{1/4}$ 时用 (564)，令 $l=\lfloor\min(q/8,M/1024)\rfloor$。每个后继有
$$
 q'=q-\alpha l+O(\sqrt l\ln l),\qquad D'=D-l.
$$
如 (523)，因 $q\le C'M$，$l\gg_{C'} q$，$q$ 按固定比例下降。沿途 $s,d$ 的总增加均为 $O_C(M)$，因为每一段 $q-q'\ge\alpha l/2$。所以可先固定足够大的 $C'$ 约束全树。至多 $O_C(\ln M)$ 段，$\sum \sqrt l\ln l=O_C(\sqrt M\ln M)$。因此每个节点都剩下 $\beta q_{\rm 当前}+\epsilon_1 M/2$ 以上的时钟，足以使用 (564)、终段合流及 (568)。

写 $E=\|g-\bar g\|_{2,r}$，$E_m$ 表示后继对应量。在 $L^2$ 中中心化为正交投影，故由 (564)、(568) 及权重和不超过 1，
$$
 E\le (1+C_2 l^{-c})\max_m E_m+
             C_2 M^{-3/8}+C_2 l^{-c}M^{-1/4} .
$$
沿任一路径 $\sum l^{-c}\ll_C M^{-c/4}\ln M$，故所有乘积一致有界。迭代至终段得到
$$
 \boxed{\displaystyle
 \|g-\bar g\|_{2,r}\ll_{C,\epsilon_1} M^{-1/4-c_2}}
 \qquad(c_2>0).\tag{569}
$$
没有按后继的个数求和。对整数 $P=3^a$，分割 $r$ 的单位区间并按 (524) 校正首尾，得到对所有正余数 $u=1,\ldots,3^a$ 等权的同一结论，中心为普通整数均值。

## 3　换回实际前缀

前缀后 $T^k x=u+3^a t$，$u=T^k c\in[1,3^a]$。先看 $k\le N^{1/4}$，直接在任意两余数间用 $v_0=\lfloor c_3M\rfloor$ 步作 (526) 的合流。误差范数至多 $C_\epsilon N^{-3/8}$。以下 $k>N^{1/4}$。除任意负幂的前缀外，
$$
 a\ge k/4,\qquad |a-k/2|\le\sqrt N\ln N,\qquad
 L\ge\beta\lambda a+\epsilon N/2 .
$$
故 (569) 可用于 $P=3^a$。用 [T203 第 2 节](prefix-limit.md) 补齐 $u$ 的高三进制位，这次只保留 $h=\lfloor k^{1/4}\rfloor$ 位。总变差 $O(k\exp(-c_4\ln^2(h+1)))$ 小于任意负幂，用有界的平方范数即可吸收。

在长 $3^h$ 的小段中将所选余数配到普通均匀余数，用 $v_0$ 步的合流使列向量差的范数至多 $C_\epsilon\sqrt{(1+h)/M}=O_\epsilon(N^{-3/8})$。在**开方后的二次平均**中用三角不等式，把这个误差加到 (569) 上，再平方，得到 (567)。不能在平方范数的差上只用一次粗略的 Lipschitz 界，否则 $N^{-3/8}$ 大于所要控制的 $N^{-1/2}$。
