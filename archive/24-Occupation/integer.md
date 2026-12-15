# XXIV　T147　把原平方和逐层夹在两个有限整数和之间

[总览](README.md) · [纯余数递推](loss.md) · [支集间隙](primary.md) · [切比雪夫多项式](moments.md) · [式 (221)](../22-Balance/limits.md)

此处给出不取逆深度极限的上界，适用于包括可能的额外短周期在内的每个 $n$。在本页 $y\ge3$，固定 $n$ 时只要算到 $y\le2^n$。先用余数递推
$$
 J_0(y)=1,\qquad J_{n+1}(y)=J_n(2y)
          +3\,1_{\{y\equiv2\ (3)\}}J_n((2y-1)/3).
$$
即 $J_n=2^n\mathscr H_n$。不合法的分支不求值。$J_n$ 是模 $3^n$ 的整数函数，每项斜率分子为 $3^a$，无需逐个求原像倒数。

## 1　回返只需一个修正项

在 $1\le l\le n$ 中若有 $T^l y=y$，取最小的 $l$，令 $b=3^{A_l(y)}<2^l$。定义
$$
 I_n(y)=J_n(y)+(2^l-b)
   \sum_{j=1}^{\lfloor n/l\rfloor}2^{(j-1)l}J_{n-jl}(y).
 \tag{385}
$$
没有这样的 $l$ 时取 $I_n=J_n$。检查 $l$ 也可只用有限仿射字。对长度 $l$ 的字 $T^l x=(3^a x+B)/2^l$，查 $(2^l-3^a)y=B$ 且 $y$ 同余于此字的起点模 $2^l$。不要求预先识别任何分量。

对所有 $n\ge1$ 有
$$
 \boxed{\displaystyle
 K_n:=\frac{1}{n4^n}\sum_{y=3}^{2^n}\frac{I_n(y)^2}{y^2}
 \ \le\ \frac{\mathcal E_n(2^n)}{n}
 \ \le\ (81/49)^2 K_n .}\tag{386}
$$
取整分母的最小公倍数后可完全在整数中比较。$K_n$ 在本页是一个数，与 [向量估计](vector.md) 中的求和算子无关。特别地，(221) 等价于 $\liminf_n K_n=0$。再用 [T111](interval.md)，把 (386) 中间量换成 $\mathcal E_n/n$ 只需在上界加 $O(n^2(3/4)^n)$。

**证明。** 令 $F_s(y)$ 为首次到 $y$ 恰用 $s$ 步的斜率和，包含 $F_0=1$，负下标取零。若有回返，提前到的字恰好由任一 $s-l$ 步到达字接上一圈得到，斜率乘以 $r=b/2^l$，故
$$
 F_s(y)=\mathscr H_s(y)-r\mathscr H_{s-l}(y),\qquad
 \sum_{j=0}^{\lfloor n/l\rfloor}F_{n-jl}(y)=2^{-n}I_n(y).
$$
无回返时只有 $s=n$ 一层。对于首次到达字 $x\to y$，由 [T144](primary.md) 有
$$
 \frac{A_{s,x}}{y}\le\frac1x
      =\frac{A_{s,x}/y}{1-R_{s,x}/y}
      \le\frac{81}{49}\,\frac{A_{s,x}}{y}.
$$
已走过 1 的路径不会再去 $y\ge3$。在 $n$ 步到达 $y$ 的源中，首次到达时刻 $s=n-jl$ 的各层不交。把上式相加，平方即得 (386)。若不补 (385) 的第二项，斜率每圈衰减，真实倒数不衰减，统一上界将丢掉可能的二次项。

## 2　任意给定精度的版本

取 [式 (381)](moments.md) 的 $P^{[N]},\epsilon_N$。把 [T143](fibre-limit.md) 的 $\mu_{s,y}$ 的位置除以 $y$，所得测度记为 $\theta_{s,y}$。有回返时置 $Q_r(t)=1-r+rt$，再令
$$
 \theta_{s,y}^*=\theta_{s,y}-r(Q_r)_*\theta_{s-l,y},
 \qquad
 W_{n,N}(y)=\frac1y\sum_{0\le j\le n/l}
              \theta^*_{n-jl,y}(P^{[N]}).
$$
无回返时去掉减项和 $j>0$ 项。$Q_r$ 来自一圈的仿射式在 $y$ 不动，不能只对原矩乘 $r$。所有 $\theta^*$ 都是支撑于 $[0,32/81]$ 的正测度。即使 $\theta$ 在区间外有原子，也必须先扣掉回返再用一致误差。由首次到达分层得
$$
 \boxed{\displaystyle
 \frac{\sum_{y=3}^{2^n} W_{n,N}(y)^2}{n(1+\epsilon_N)^2}
 \le\frac{\mathcal E_n(2^n)}{n}
 \le\frac{\sum_{y=3}^{2^n} W_{n,N}(y)^2}{n(1-\epsilon_N)^2}.}\tag{387}
$$
$N=1$ 恰为 (386)。若只想要绝对 $o(1)$ 误差，可取 $N=\lceil2\log_8(n+1)\rceil$，因 [式 (220)](../22-Balance/limits.md) 已给 $\mathcal E_n(2^n)/n=O(n)$。所有次数有限的矩均是仿射字有理数和。

**独立性边界。** (386) 只依赖有限整数核验和不重复段的倒数界。它不要求两时钟极限、外部混合估计或后续奇偶位的随机模型。现在需要压低的是正整数上的低代表 $I_n(y)/y$。完整周期上的 $J_n$ 均值无法控制这些低代表，尤其不能在有回返时直接用 $J_n$ 替代 $I_n$。
