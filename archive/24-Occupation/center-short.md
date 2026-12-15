# XXIV　T355　用长度为原时钟次幂以下的中心行控制原平方和

[总览](README.md) · [消掉低次项](center-cancel.md) · [单行界](center-energy.md) · [环回访](deficit-square.md)

取 $M,k$ 如 (914)，记
$$
 D=(d_0-A_{M,k})_+,\qquad
 \varepsilon=M^{-k/4}+e^{-c\ln^2(2+M)},\qquad
 U=D+C\varepsilon,\quad \ell_*=102225496.
$$
这里 $c$ 可以缩小。对任意 $n$ 和充分大 $M$ 有
$$
 \boxed{\begin{aligned}
 z&\le d_0-A_{M,k}+C\varepsilon,\qquad
 s_j\le(1+CM^{-1/10})U\qquad(j\ge\sqrt M\ln M),\\
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le (1+CM^{-1/10})U^2+\frac{C(1+\sqrt M\ln M)}n+
     \min\left\{\frac{(nU+C)^2}{\ell_* n},\, CnU^{21/10}\right\}.
 \end{aligned}}\tag{917}
$$
只要 $F=F_{M,k}$，由 (915) 得
$$
 z+(1-CM^{-1/10})(F-z)\le d_0-A_{M,k}+C\varepsilon .
$$
因此首行中 $z$ 的系数可以保留 1。对 $H>j+1$，若 $j\ge\sqrt M\ln M$，则
$(1-e^{-a_0 H^2/M})^k\ge1-ke^{-a_0\ln^2 M}$。故 $s_j\le F/(1-ke^{-a_0\ln^2 M})$。由 $s_j\le d_0$ 处理先前各项，(681)–(683) 给出次行。没有额外周期时删去最小值，只用第一种周期界时也可把 $\ell_*$ 换成 1。

## 1　完全给定的一列短行

给定充分大 $n$，置
$$
 L=\left\lceil2^{(\log_2(n+2))^{2/3}}\right\rceil,\qquad
 k=\lfloor(\ln L)/256\rfloor,\qquad
 Q=\operatorname{lcm}(1,\ldots,k),\qquad M=Q\lceil L/Q\rceil .
$$
$Q\le8^k$。事实上，$Q_k/Q_{\lceil k/2\rceil}$ 中每个素数至多出现一次。若出现，则相应素数幂在 $(\lceil k/2\rceil,k]$ 内，故该素数整除 $\binom k{\lfloor k/2\rfloor}$，按阶乘中的各素数幂计数即可。因此 $Q_k\le2^k Q_{\lceil k/2\rceil}$，从 $k=1,2$ 归纳得界。于是 $M\sim L,\ k\le(\ln M)/128$，$M=n^{o(1)}$，并且对任意固定 $A$ 有 $n^A\varepsilon\to0$。由 (917) 得
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
 &\le (1+CM^{-1/10})D^2+\frac{C(1+\sqrt M\ln M)}n
      +\min\left\{\frac{(nD+C)^2}{\ell_* n},\, CnD^{21/10}\right\},\\
 [\text{式 (221) 消失}]&\quad\Longleftrightarrow\quad
                  \limsup_{n\to\infty}A_{M,k}\ge d_0 .
 \end{aligned}}\tag{918}
$$
第二种周期估计中由 $\varepsilon$ 产生的 $O(n\varepsilon^{21/10})$ 已并入 $O(1/n)$。若 $D=o(n^{-1/2})$，即使用 $\ell_*=1$ 也得到消失。但这并非次行所需。对固定 $H<\infty$，(914) 中的缺额核趋零。总质量有限，故 $F_{M,k}\to z$，(915) 给 $A_{M,k}\to d_0-z$。据此由 T110 得次行，也可在 $z=0$ 后删掉周期项再用首行。

## 2　使用限制

“短”指检验轨道的步数。每个中心行最多读 $2M-2$ 步，所需起点最大为 $(4/3)^M$，枚举量依然很大。这里取的 $k$ 增长极慢，具体有限层另测固定 $k$，不假称已进入这一渐近范围。对 $k=1,2,\ldots$ 固定时也可直接用 (915)，但不能把 $M^{-k/4}$ 写成快过任意负幂。全部的 $D$ 仍含未知质量 $z$。新界把过冲及其被 $n$ 放大的代价控制住了，尚不能证明所需的下极限为零。
