# XXIV　T323　用类内已经进主环的全部起点代替两个固定见证

[总览](README.md) · [最初的见证上界](entropy-bound.md) · [临界时间](anchor-center.md) · [整数数据](entropy-data.md)

在 (825) 的同一前缀类里，$w_c$ 在实际有限尺度上可能为零。改用
$$
 h_c=\Pr(T^t x\in\{1,2\}\mid c),\qquad
 B_{N,k}(t,D)=\Pr\big(g_{t,D}(x)\le1-h_c\big).
$$
仍用 (810) 前面的 $g$。只比较整数命中次数的和是否超过类大小，包含等号。正号下检测 $T^t x\in\{1,2\}$ 也可用 $T^{t+2}x=T^t x$。确实四种两位字 $00,01,10,11$ 的正整数不动解分别为空、2、1、空。这个两步检验专门利用主环的结构。在其他偏移上不能直接作为主分量检验。

## 1　有限层上界

对所有 $t,D\ge0$ 有
$$
 \boxed{\begin{aligned}
 1_{\{H(x)>t+D+1\}}&\le1_{\{g_{t,D}(x)\le1-h_c\}},\\
 s_{t+D}&\le d_0(1+C\epsilon_X)B_{N,k}(t,D)+CX^{-g}
                              \qquad(X=2^N).
 \end{aligned}}\tag{830}
$$
若 $g>1-h_c$，必有一条已经在时刻 $t$ 位于主环的同类路径，从某个 $i\ge0,\ |i-t|\le D$ 到达 $Y_t=T^t x$。因 $i+D\ge t$，所以 $T^{t+D}x=T^{i+D}u$ 已在主环。反之若 $H(x)>t+D+1$，任何这样的相遇都不可能。第二行用 (774)。这里不要求 $h_c>0$，也不假设所有类都有典型的主环比例。

用 (826) 的两种 $N$ 及 $t+D=O(N)$，写 $B=B_{N,k}(t,D)$，完全相同的证明给
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}{n}\le \frac{\mathcal E_n}{n}
  \le d_0^2(1+C\epsilon_X)B^2+
                  Cn B^{21/10}+Cn^{-\delta}.}\tag{831}
$$
与 (825) 相比目标时刻从 $t+3$ 换成 $t+D+1$。不是在相同时刻逐点改进。两个上界可以在各自的时限之后取小。

## 2　右移不必达到对数均值的临界距离

取 $t=t_N(u)$，$u\to+\infty,\ u=O(\sqrt{\ln N})$。只要 $D\ge1$，若 $x$ 已在主环，所有同类已在主环的 $u'$ 都在时刻 $t$ 或 $t+1$ 与 $T^t x$ 相遇。因此 $g\ge h_c$。从而
$$
 \boxed{\begin{aligned}
 B_{N,k}(t,D)&\le \Pr(H>t+1)+\Pr_c(h_c\le1/2),\\
 \liminf_N B_{N,k}(t,D)&\ge1-p,\qquad
 p>1/2\ \Longrightarrow\ B_{N,k}(t,D)\to 1-p .
 \end{aligned}}\tag{832}
$$
由 (541) 以及 (530)，$h_c\to p$ 依概率，未入主环比例趋于 $1-p$。下界因任何非主起点的 $1-g\ge h_c$。特别地不必另假定 $p>1/2$ 就能断言，$B$ 沿一列趋零与式 (221) 消失等价。正向用 $p=1$，反向用下界。对任意 $D\to\infty$ 都没有要求两端在同一个确定时刻碰撞。

在 $t=\lfloor\beta N\rfloor$ 时，有限统计量中仍有未完成下降者。下一页确定这一批的极限贡献。
