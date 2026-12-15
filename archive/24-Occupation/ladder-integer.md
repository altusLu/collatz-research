# XXIV　T272　正整数上的严格下降和系数停止时钟

[总览](README.md) · [首次越线算子](ladder.md) · [逆斜率极限](loss.md) · [逃逸分量](ladder-escape.md) · [带斜率的门槛](tilted.md)

下文的 $K$ 在**正整数序列**上由 (699) 以前的显式求和定义。绝不对三进制 $L^p$ 等价类在单个点直接求值。令 $a_j^+(x)$ 为正向 $j$ 步的奇输入数，记
$$
 L_j(x)=3^{a_j^+(x)}2^{-j},\qquad
 \sigma(x)=\inf\{j\ge1:L_j(x)<1\},\qquad
 w_j(x)=\frac{L_j(x)x}{T^j x}.
$$
空集的下确界为无穷，$L_0=w_0=1$。$\sigma$ 是按乘法系数定义的停止时间，可对照 [Terras 系数时钟的定义](https://mathworld.wolfram.com/CollatzStoppingTime.html)。下文不用它等于实际首次下降时间的猜想。

## 1　每行支撑有限，但移动的行可以放大

出现于 $Kf(y)$ 的源 $x=(y-B_j)/A_j$ 满足 $x<y$。固定 $x<y$ 若有两次到达 $y$，则 $y$ 在周期上。每绕该环一圈乘子严格小于 1，因为一圈回到同一个正整数，平移项严格为正。故对同一个 $x$ 也只有有限多个到达长度可满足 $L_j(x)>1$。这样每一行皆为有限和，并有
$$
 \boxed{\displaystyle K^v f(y)=0\quad(v\ge y),\qquad
              K^v 1(3^{v+1}-1)\ge(3/2)^v .}\tag{701}
$$
第二项取 $x=3\cdot 2^v-1$，前 $v$ 步依次到 $3^{i+1}2^{v-i}-1$，全为奇输入。这个例子同时有 $3\nmid x$。固定行的消失不能换成对目标一致的消失。

## 2　把全部逆字在严格新高处切开

记 $F_{0,n}$ 为 [式 (357)](loss.md) 的 $\mathscr H_n$ 中只保留 $A_i<1$ 对 $1\le i\le n$ 全成立的部分，$F_{0,0}=1$。按第一次越线长度分解
$$
 \mathscr H_n=F_{0,n}+\sum_{j=1}^nK_{1,j}\mathscr H_{n-j}.
$$
每个正整数行的后项只有固定有限个可能的 $j$。故 (358) 给出 $F_0(y)=\lim_n F_{0,n}(y)=\mathscr H(y)-K\mathscr H(y)\ge0$。令 $f=F_0/y,\ G=\mathscr H/y$，则
$$
 \boxed{\begin{aligned}
 \mathscr H(y)&=\sum_{0\le v<y} (K^v F_0)(y),\\
 G(y)&=\sum_{\substack{j\ge0,\ T^j x=y\\\sigma(x)>j}} w_j(x) f(x),\\
 c\,1_{\{3\nmid y\}}/y&\le f(y)\le G(y),\qquad f(3y)=0 .
 \end{aligned}}\tag{702}
$$
首行由 (701) 逐次代回。非空逆字末端为严格新高当且仅当反向每个非空前缀的乘子都严格大于 1，因为 $L_i(x)=A_j/A_{j-i}$。计数包括 $j=0$，且每个字由新高记录唯一切开。乘 $1/y$ 即得第二行。第三行下界直接取 (672) 的 $\mu=1/128$ 子族，再用 (673)。非单位只可能连续取偶前驱。

## 3　由单位步得到一次完整的系数停止

令 $Sx=T^{\sigma(x)}x$，只在有限停止时间时定义。则
$$
 \boxed{\displaystyle f(y)=
  \sum_{\substack{\sigma(x)<\infty\\Sx=y}}
                       w_{\sigma(x)}(x) f(x).}\tag{703}
$$
对 (702) 第二行用 $VG=G$，其中 $Vh=U((1-g)h)$，$g(x)=1_{\{x\ {\rm 奇}\}}/(3x+1)$。向前加的一步把原有的第 $j$ 项送到第 $j+1$ 步。若 $\sigma(x)>j+1$，它恰与 $G$ 的正时间项相同。剩下的恰为 $\sigma(x)=j+1$，应等于零时间项 $f(y)$。二者在每个目标的和都有限。

这给出了系数停止映射的一条带损失不变式。这里没有证明每个 $x$ 都能停止，也没有把 $f$ 当成总质量有限的概率分布。
