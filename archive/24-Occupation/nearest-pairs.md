# XXIV　T554　在同一入口以后，每 40 份可能的偶末点至少有 41 份更早的奇末点

[总览](README.md) · [有符号和](nearest-row.md) · [实际倒数权](nearest-weight.md) · [高处一圈](history-gap.md) · [速率入口](rate-gate.md)

只处理 (1493) 的 $E_k,O_k$。先固定一个通向额外环的 $b\in B_{1/128}$。所有这样的 $b$ 及其正向轨道都大于 $2^{53}$。本页配对的是**入口以后的时间位置**，并未将经过 $b$ 的整数样本配成等重的对。

记 $u=\ln(3/2),\ v=\ln2,\ h=\ln(5/2),\ \epsilon=10^{-6}$。令 $b_j=T^j b,\ L_j=\ln(b\,3^{a_j(b)}2^{-j})$。由 (667) 及 $2^{1/128}-1>(\ln 2)/128$，从首次入口在 $b$ 的任意前段得到的实修正 $r$ 满足 $0\le r<\epsilon$。当整字 $a_{2k}=k$ 且前段长 $2k-j$ 时，
$$
 \boxed{\begin{aligned}
 \ln(x/X)&=L_j-r,\qquad L_j=\ln b_j-\Delta_j(b),\\
 L_{j+1}-L_j&=
 \begin{cases}u & b_j\text{ 奇},\\-v & b_j\text{ 偶},\end{cases}\\
 \mathcal P_b&=\{j:b_j\text{ 偶},\ u\le L_j<h+\epsilon\},\\
 \mathcal Q_b&=\{i:b_i\text{ 奇},\ h-u\le L_i<h\}.
 \end{aligned}}\tag{1496}
$$
每个实际的非主偶末点都必须落在 $\mathcal P_b$。反过来，$\mathcal Q_b$ 中每个位置只要总奇步数合格，**所有**相应的首入前段都在 (1493) 的负项中，因为 $h-u-\epsilon>u$。两种包含方向不同。

## 1　把每个偶末点沿同一环相位提前

设环长 $\ell$，一圈有 $a$ 个奇输入，$\delta=\ell\ln2-a\ln3$。由 (1490)，$0<\delta<0.055703$。进入最小周期以后 $L_{j+\ell}=L_j-\delta$。每个环点的首次到达时 $L_j>\ln(2^{53})-0.055703$，远大于 $h+v$。到达环以前也如此。因此下面两段中的所有时间都在环上，且至少可以退一整圈。

对每个固定的偶环点，所有 $\mathcal P_b$ 位置按相距 $\ell$ 的时间计数。再收集该点上所有满足 $h+\epsilon\le L_t<h+v-\delta$ 的时间 $t$，记为 $\mathcal D_b$ 中属于该点的位置。这些时间均比该点的任何 $\mathcal P_b$ 位置**早**。对每个偶环点分别有
$$
 \boxed{\begin{aligned}
 \#\mathcal P_b(\text{该点})&\le (h-u+\epsilon)/\delta+1,\\
 \#\mathcal D_b(\text{该点})&\ge (v-\epsilon)/\delta-2,\\
 40\,\#\mathcal D_b(\text{该点})&\ge41\,\#\mathcal P_b(\text{该点}).
 \end{aligned}}\tag{1497}
$$
前两式只在步长 $\delta$ 的一列上计数，开闭端点也已覆盖。末式由 $40(v-\epsilon-2\delta)>41(h-u+\epsilon+\delta)$，可用 $\ln2>0.69314,\ \ln(5/3)<0.51083$ 检验。最大一圈修正的数值界在这里有用。仅用旧的 $0.147$ 无法支持这一比较。

## 2　每次下降以前都有一次不同的上升

对 $t\in\mathcal D_b$ 有 $L_t>h$，而 $L_{t+1}=L_t-v<h-\delta$，故 $L_{t+1-\ell}=L_{t+1}+\delta<h$。从这个较早位置到 $t$ 之间有一次 $L_i<h\le L_{i+1}$，取最后一次。由 (1496) 该位为奇且 $i\in\mathcal Q_b$。任意两次这样的下降之间必须另有上升，所以这些 $i$ 在**全部**偶环点之间也不重复。

于是存在一个匹配，
$$
 \boxed{\displaystyle
 \mathcal P_b\times\{1,\ldots,41\}
 \ \hookrightarrow\ \mathcal Q_b\times\{1,\ldots,40\},
 \qquad (j,l)\mapsto(i,l'),\quad i<j.}\tag{1498}
$$
在每个偶环点先用 (1497) 分配至 $\mathcal D_b$ 的 40 份位置，再用刚才的上升位置。若只计 $j\le2k$，相应 $i$ 仍全部在时限内。这里 $i,j$ 的奇步数和剩余前段长度不同，[下一页](nearest-weight.md) 将比较相应的整格权重。
