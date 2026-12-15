# XXIV　T466　共用一段首达总量时，靠左的分子可以用更长的分母

[总览](README.md) · [单个窗口](arrival-budget.md) · [反馈](arrival-feedback.md) · [末段修正](suffix.md)

保持 $d=19$ 及 (1220) 的参数。固定 $64\le k\le640$，取 $h\ge2$，对 $2\le j\le h$ 允许分别选
$$
 64\le K_j\le\min(640,k+h-j).
$$
$K_j$ 都要有对应的周期均值上界。把 (1223) 中的 $K$ 换成 $K_j$，记 $B_{0,j}$ 和 $\gamma_j$ 为所得量。用
$T'=N+\max(H_*,h+k)$，并要求 $A_0>H_*+d,\ T'<F,\ M(T')\ln2>\max_j K_j\ln3$。那么有
$$
 \boxed{\displaystyle
 \sum_{n=A_0}^N D_n(h)\le(1+10^{-9})
   \sqrt{(h+k-2)S(T')\sum_{j=2}^h\big[B_{0,j}(T')+\gamma_j S(T')\big]}.}\tag{1232}
$$
这比所有分子只用最短窗口多利用了已经计入同一总量的若干层。它不需要新的逆路统计。

## 1　矩形改为一系列包含于同一窗口的区间

令 $b_s(K)$ 如 (1194)。固定 $n$，写
$$
 Z_n=\sum_{r=2-d}^{h-d+k-1} h_{n+r}.
$$
在 (1194) 对分子 $h_{n+j}$ 用 $s=n+j-d$。分母那一因子在时间上从 $n+j-d$ 到 $n+j-d+K_j-1$，整个包含在 $Z_n$ 的求和范围内，故
$$
 \boxed{\begin{aligned}
 D_n(h)^2&\le (1+10^{-9})^2 Z_n\sum_{j=2}^h b_{n+j-d}(K_j),\\
 \sum_{n=A_0}^N Z_n&\le(h+k-2) S(T').
 \end{aligned}}\tag{1233}
$$
按 $n$ 用柯西。对每个固定 $j$，只需在 $H_*<s\le N+h-d$ 估计 $\sum b_s(K_j)$。按 (1225) 的证明，第一项和尾项用 $M(T')$，正一次项用 $S(N+h)$，负一次项仍从 $H_*+K_j<H(x)\le N+h$ 取下界。故得到 $B_{0,j}(T')+\gamma_j S(T')$。这一步没有用 $N+h+K_j\le T'$，因为 (1194) 中跨时间的总权已经由 $Z_n$ 单独计入。相加即得 (1232)。

## 2　怎样用于整数判定

可取 $K_j$ 为不超过上界的最大 64 的倍数。以 $m_i$ 记选择各个长度 $64i$ 的次数，只需十组常数。将 (1227) 中的根号替换为
$$
 \boxed{\displaystyle
 \sqrt{(h+k-2)s\left(\sum_i m_i B_{0,64i}(T')
                         +s\sum_i m_i\gamma_{64i}\right)} ,}\tag{1234}
$$
其中下标 $64i$ 在本式表示窗口长度。系数 $1+10^{-9}$ 照留。所有 $j$ 仍用同一 $S(T')$。把每个 $j$ 的 $\sqrt{b_s}$ 先单独相加会失去平方根上的节省。
