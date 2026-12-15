# XXIV　T318　进入低区前的对数代价与二项尾的精确系数

[总览](README.md) · [到达时刻](entropy-descent.md) · [剩余高度](entropy-delay.md) · [准确窗口](entropy-limit.md)

沿用 (813)–(817) 的参数。定义标准正态密度 $\phi(v)=e^{-v^2/2}/\sqrt{2\pi}$，$\overline\Phi(v)=\int_v^\infty\phi$，$G(v)=\int_v^\infty(w-v)\phi(w)\,dw$。取
$$
 0\le u\le C\sqrt{\ln N},\qquad
 t=\lfloor\beta N+\sigma_0\sqrt N\,u\rfloor .
$$
则对 $h=\Pr(\tau>t)$ 有
$$
 \boxed{\begin{aligned}
 h&=(1+o(1))\overline\Phi(u),\\
 \mathbb E(\tau-t)_+&=(1+o(1))\sigma_0\sqrt N\,G(u),\\
 L^{\rm late}&=(1+o(1))d_0\sigma_0\sqrt N\,G(u)
          \qquad(N-k\ge\epsilon N,\ 0\le D\le N^C).
 \end{aligned}}\tag{818}
$$
误差一致于所给范围。这里的 $\sigma_0$ 约为 $8.38306788$，时钟计快捷步，$d_0=\ln2/\beta$。

## 1　辅助二项实验在移动门槛下的相对精度

写 $Z=(2B_t-t)/\sqrt t$。由 (814)，在除去 $O_A(N^{-A})$ 的事件后，
$$
 |\tau-t-\sigma_0\sqrt N(Z-u)|\le C_A N^{3/10}.
$$
这里同时取 $|Z|\le C_A\sqrt{\ln N}$，故把 $\sqrt t$ 换成 $\sqrt{\beta N}$ 只花 $O_A(\ln N)$。总概率尾与期望尾均可通过门槛 $u\pm C'_A N^{-1/5}$ 夹逼。真实 $\tau\le128N$，二项量也至多线性增长，故例外在未标准化期望中只花 $O_A(N^{1-A})$。

对 $Z$ 的格点 $z$，$|z|\le K\sqrt{\ln N}$，普通阶乘估计给
$$
 \Pr(Z=z)=\frac{2}{\sqrt t}\phi(z)
                \left(1+O_K((1+z^4)/t)\right).
$$
具体地将 $k=t/2+z\sqrt t/2$ 代入 $2^{-t}\binom tk$，对数的熵项为 $-z^2/2+O(z^4/t)$，平方根前因子相对误差为 $O((1+z^2)/t)$。在区间之外用二项指数尾，$K$ 可先依 $A,C$ 任取足够大。对格点和与正态积分的比较，将门槛再移动 $2/\sqrt t$ 即可，格内密度的相对变化为 $O_K(\sqrt{\ln N/t})$。对 $(Z-u)_+$ 同样用左右端点夹逼。

对 $v\ge0$，$\overline\Phi(v)\asymp\phi(v)/(1+v)$，$G(v)\asymp\phi(v)/(1+v)^2$。令 $w=v+r$ 后直接积分 $e^{-vr-r^2/2}$ 及 $r e^{-vr-r^2/2}$ 即可。故上述所有门槛移动的相对代价为 $o(1)$，因为两个对数导数均为 $O(1+v)$，且 $N^{-1/5}(1+u)=o(1)$。选择 $A$ 大于 $C^2+10$，所有绝对尾均可吸收，得前两行。没有用中心极限定理的固定门槛误差去除一个正趋于零的尾概率。

## 2　回到同一条真实前缀

在 (816) 中，$M\ge\epsilon N$ 时截断损失由 (813) 小于任意负幂。误差 $N^{3/10}h$ 除以 $\sqrt N\,G(u)$ 至多 $O(N^{-1/5}(1+u))=o(1)$，故得末行。只用到了 (817) 的类内计数和普通样本的时间分布，未要求两个不同商的到达时间服从乘积分布。

当 $u\to\infty$ 时，代换 $r=s/u$ 还给出
$$
 \boxed{\displaystyle
 G(u)=\phi(u)-u\overline\Phi(u)
       =\frac{\phi(u)}{u^2}\left(1+O(u^{-2})\right).}\tag{819}
$$
确实 $\int_0^\infty s e^{-s}\,ds=1$，以 $1-e^{-s^2/(2u^2)}\le s^2/(2u^2)$ 控制余项。
