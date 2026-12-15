# XXIV　T253　归一化原量的累计下行幅度与每步增量

[本轮总览](README.md) · [共同区间](downward.md) · [额外环增长率](mergers.md) · [扣除环主项](cycle-delay.md)

取 $E_n=\mathcal E_n^{\rm off}$，$a_n=\mathcal E_n/n$，$n\ge1$。设
$$
 A=d_0^2\sum_{C\in\mathcal C}\frac{q_C^2}{\ell_C},
 \qquad E=d_0^2\sum_{C\in\mathcal X}q_C^2 ,
$$
$\mathcal C$ 只含额外周期分量，$\mathcal X$ 为逃逸分量。则
$$
 \boxed{\begin{aligned}
 \sum_{n\ge1}\left|\frac{E_{n+1}}{n+1}-\frac{E_n}{n}\right|&<\infty,\\
 a_{n+1}-a_n&\longrightarrow A,\qquad
 \sum_{n\ge1}(a_n-a_{n+1})_+<\infty .
 \end{aligned}}\tag{655}
$$
第二行可原样把 $a_n$ 换成 $\mathcal E_n(2^n)/n$。因而若有额外环，归一化原量最终严格递增。若无额外环，它的总变差有限，极限为 $E$，仍可能严格为正。

**证明。** 由 (654)，每一对正源贡献一个整数区间 $I$，归一化以后是
$$
 n\longmapsto \frac{\#(I\cap[1,n])}{n}.
$$
此函数先不减、后不增，最大值至多 1，总变差至多 2。对 $w(b)w(c)$ 求和至多 $2d_0^2$。余下的是一个有界、总变差有限的量除以 $n$，仍有界且总变差有限。证得第一行。

[式 (464)](mergers.md) 对全和给 $(\mathcal E_{n+1}-\mathcal E_n)/n\to2A$，而 (220) 给 $\mathcal E_n/n^2\to A$。相减时
$$
 a_{n+1}-a_n=
 \frac{\mathcal E_{n+1}-\mathcal E_n}{n+1}-
 \frac{\mathcal E_n}{n(n+1)}\longrightarrow A .
$$
若 $A>0$，下降仅有有限多次。若 $A=0$，由 T110 排除全部额外环，便可用第一行。再用 T111 的指数尾处理截断。证毕。

## 共同时间的可和性检验

沿用 (654) 的区间。非空时写 $I(b,c)=[l,l+h)$，$l\ge1$，$h$ 可为无穷。则
$$
 \boxed{\begin{aligned}
 \sup_n E_n<\infty
  &\iff \sum_{I\ne\varnothing}w(b)w(c)h<\infty,\\
 \sum_{n\ge1}\frac{E_n}{n^2}<\infty
  &\iff \sum_{I\ne\varnothing}w(b)w(c)
                      \ln(1+h/l)<\infty .
 \end{aligned}}\tag{656}
$$
第一行直接把 (654) 加起来后用单调收敛。第二行同理，先去掉有界余量，非负项换序，$\sum_{n\ge j}n^{-2}\asymp j^{-1}$ 及 $\sum_{j=l}^{l+h-1}j^{-1}\asymp\ln(1+h/l)$。这里的 $h$ 是两条轨道已经合并以后、还未进入任何环的共同长度，$l$ 为进入这段所需的较大时间。

以上两种可和性中任一成立都排除逃逸，因为任一固定的逃逸截停点与自己的区间就有 $h=\infty$。若仍允许额外环，不能仅从非周期点的检验推出式 (221)。即使两类反例都不存在，(655) 也不足以直接推出 (656) 中任一种可和性。
