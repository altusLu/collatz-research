# XXIV　T317　同前缀下迟到者的对数损失，由实际最低高度截在商的位数处

[总览](README.md) · [有限合流](prefix-entropy.md) · [到达时间](entropy-descent.md) · [二项尾](entropy-binomial.md) · [极限](entropy-limit.md)

取 $|t-\beta N|\le C\sqrt{N\ln N}$，$0\le D\le N^C$。仍用 T315 的 $g_{t,D}$。本页允许 $0\le k\le N$，$M=N-k$。记
$$
 E=\{\tau>t\},\qquad h=\Pr(E),\qquad
 L^{\rm late}=\mathbb E\big[1_E\ln(1/g_{t,D}(x))\big].
$$
则对任意固定 $A$ 有
$$
 \boxed{\begin{aligned}
 L^{\rm late}
 &= (\ln2)\mathbb E\big[1_E\min\{M,\log_2 Z_t\}\big]
          +O_{A,C}\big(h\ln N+N^{-A}\big),\\
 &= (\ln2)\mathbb E\min\{M,(\tau-t)_+/\beta\}
          +O_{A,C}\big(hN^{3/10}+N^{-A}\big).
 \end{aligned}}\tag{816}
$$
因此时钟超过观察时刻的概率本身不是全部代价。每个迟到的起点还可能损失与其剩余高度同阶的对数。

## 1　按等差列直接计数给下界

固定任意一个 $c$，不作好坏分类。对固定 $y,l$ 考察 $T^t x=y,\ Z_t\ge2^l$。固定总奇输入数 $a$ 后，(274) 的实乘积界把 $x$ 限制在乘法宽度 $\exp(t/(3\cdot2^l))$ 的区间里。与 $[1,2^N]$ 相交后，实际长度至多 $2^N\min(1,t/(3\cdot2^l))$，因为可用交集的最右端乘相对宽度 $1-e^{-t/(3\cdot2^l)}$。按步长 $2^k$ 计数再对 $a$ 求和，得到
$$
 \boxed{\displaystyle
 \Pr(T^t x=y,\ Z_t\ge2^l\mid c)
 \le (t+1)\left(t/(3\cdot2^l)+2^{-M}\right).
 }\tag{817}
$$
固定 $c$ 后，$g_{t,D}$ 只依赖 $y$，记该函数为 $g_c(y)$。每个商至多提供 $2D+1$ 个不同位置，故 $\sum_y g_c(y)\le2D+1$。给定 $0\le l\le N$，满足
$g_c(y)>N^{C'}2^{-\min(l,M)}$ 的 $y$ 至多 $(2D+1)N^{-C'}2^{\min(l,M)}$ 个。乘 (817) 再对 $l$ 相加，$C'$ 足够大时，除 $O(N^{-A-2})$ 的概率外，取 $l=\lfloor\log_2 Z_t\rfloor$ 就有
$$
 \ln(1/g_c(Y_t))\ge(\ln2)\min(l,M)-C'\ln N.
$$
乘 $1_E$ 求平均即可。这一步不需要在同一完整前缀内重新启用独立奇偶字模型。

## 2　同一时刻相遇给上界

去掉 (815) 的例外集，代价至多 $O(N^{-A})$，因为任何对数损失不超过 $N\ln2$。将余下迟到样本按 $l=\lfloor\log_2 Z_t\rfloor$ 分组。由 (815) 每组可能的 $Y_t$ 只有 $O(2^l N^{C_A})$ 个，在给定 $c$ 时还至多有 $2^M$ 个。对本组中固定 $Y_t=y$ 的样本，$g_c(y)$ 至少为该格在**整个类里**的份额，因为可以用 $i=t$。本组的份额若为 $p_{c,l}$，则其最坏平均贡献由凹性至多为
$$
 p_{c,l}\big((\ln2)\min(l,M)+C'_A\ln N-\ln p_{c,l}\big).
$$
对 $c$ 取均值再加各组，最后的熵代价至多 $h\ln((N+1)/h)$，小于 $C_A(h\ln N+N^{-A})$。得首行上界。次行用 (815) 第二式和截断函数的 Lipschitz 常数 1。

(817) 单独允许指定前缀。上界和最后的时钟比较用的是对全体 $x$ 求平均后成立的 (815)，未断言每一条前缀都具有同样的时间分布。
