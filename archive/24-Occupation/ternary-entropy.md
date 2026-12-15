# XXIV　T303　固定快捷步数下三进制斜率和的矩与熵

[总览](README.md) · [首次新高](ladder.md) · [速率表](rate-profile.md) · [实际整数区间](stopped-shell.md) · [小门槛截断](excess.md)

沿用 (666)、(672) 的逆字和全周期均值。对固定快捷步数 $n$ 令
$$
 \mathscr H_n(z)=\sum_{e\in\{0,1\}^n}
      A_n(e)1_{\{z\equiv R_n(e)\bmod3^{a_n(e)}\}},\qquad
 I_n=\langle\mathscr H_n\ln\mathscr H_n\rangle,\qquad 0\ln0=0 .
$$
在三进制 Haar 概率下 $\langle\mathscr H_n\rangle=1$。这里的 $n$ 是二进制字的长度，与先固定模 $3^n$ 再取无限字投影的做法不同。关于后一种临界矩和尾部，可参看[公开第 9 稿](https://rstation.ai/problems/collatz/papers/9)与[第 146 稿](https://rstation.ai/problems/collatz/papers/146)。以下不使用其结论。

## 1　最大带斜率乘子处切开

有
$$
 \boxed{\begin{gathered}
 \sup_n\langle\mathscr H_n^{3/2}\rangle<\infty,\qquad
 \sup_{n\ge r}\langle|\mathscr H_n-\mathscr H_r|\rangle
                       \ll e^{-c\ln^2(2+r)},\\
 0\le I_n\le C,\qquad |I_n-I_\infty|\ll e^{-c\ln^2(2+n)} .
 \end{gathered}}\tag{784}
$$
取 $\mu=1/128$，在 $0\le i\le n$ 中唯一的 $2^{\mu i}A_i$ 最大位置 $i$ 切开每个逆字。前 $i$ 位必须在最后时刻刷新纪录，余下的 $n-i$ 位从新的目标开始，须满足 (672) 的全部不等式。因此后段总斜率按 (673) 一致有界。记前段的兼容斜率总和为 $D_i(z)$，$D_0=1$。于是 $\mathscr H_n(z)\le C\sum_{i\le n}D_i(z)$。

在刷新纪录的前段中，$A_s/A_i\le 2^{\mu(i-s)}$，故 $R_i/A_i\le i2^{\mu i}/3$。固定 $z\bmod3^i$ 的正整数代表，再固定 $a_i$。兼容的正整数源都在 $[z/A_i-i2^{\mu i}/3,z/A_i]$ 中，各自确定一个字。与 (700) 同理，逐点项数至多 $(i+1)^2 2^{\mu i}$。对 $p=3/2$ 用幂平均，再取三进制均值，
$$
 \boxed{\begin{aligned}
 \langle D_i^p\rangle
 &\le (i+1)^{2(p-1)}2^{\mu i(p-1)}
                 \sum_{e\in\{0,1\}^i} A_i(e)^p 3^{-a_i(e)}\\
 &=(i+1)^{2(p-1)}
           \left[2^{\mu(p-1)}(1+3^{p-1})2^{-p}\right]^i .
 \end{aligned}}\tag{785}
$$
方括号小于 $0.97$，故 $\sum_i\|D_i\|_p<\infty$。这是固定时间的完整斜率和，不要求目标本身命中一次新高。这里只需一个大于 1 的矩，没有从这个计算推出二次矩有界。

## 2　熵误差

(666) 对 $r$ 以后逐项求和给 (784) 第一行的余式。$\mathscr H_n$ 在 $L^1$ 中有极限 $h$，取几乎处处收敛的子列给 $\langle h^{3/2}\rangle\le C$。在 $[0,M]$ 上，
$$
 |u\ln u-v\ln v|\le C(1+\ln M)(|u-v|^{1/2}+|u-v|)\qquad(M\ge2).
$$
由积分界或在差值处切开验证。先将两函数截在 $M$，截去的熵绝对均值为 $O(M^{-1/4})$。取 $M=\exp(c_1\ln^2(n+2))$，用第一行及柯西不等式即得 $I_\infty=\langle h\ln h\rangle$ 和误差。非负性用均值 1 与凸性。

(784) 仅控制余数的完整平均。要在实际整数系统中使用它，还需解释靠近给定高度时能读多少完整三进制位。下一页只在到达速率入口**以前**恢复这个平均。
