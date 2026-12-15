# XXIV　T112–T113　保留符号直到推到末点，统一处理多次回访

[本轮总览](README.md) · [T90–T91](../22-Balance/transport.md) · [混合的库内推导](../23-Internal/mixing.md) · [上界降幂](descent.md) · [消失判据](overlap.md)

## T112　整段源的向量尾界

设 $U$ 为沿 $T$ 的推送，$(Ua)(y)=\sum_{Tx=y}a(x)$。令 $v(x)=1/x$，则 $P_n=U^nv$，$\kappa=Uv-v$，$K_n=\sum_{j=0}^{n-1}U^j$。故
$$
 P_n=v+K_n\kappa.
$$
$\kappa$ 不绝对可和。不能先对大源逐个取绝对值再估 $K_n$。

在长为 $n$ 的窗口内，定义
$$
 r_n(y)=1+\sum_{1\le j<n}1_{\{T^j y=y\}},\qquad
 \|a\|_{[n]}^2=\sum_{y\ge3}\frac{|a(y)|^2}{r_n(y)},\qquad
 V_k(x,y)=\sum_{j=0}^{k-1}1_{\{T^j x=y\}} .
 \tag{275}
$$
这是只在环外目标 $y\ge3$ 上取的范数，下文所称环外仅指排除主环 $\{1,2\}$。若 $y$ 非周期则 $r_n=1$，若其最小正周期为 $l$ 则 $r_n=\lceil n/l\rceil$。不需先判断周期，只查前 $n-1$ 步。用 $\|a\|_{2,F}$ 表示在任意 $F\subseteq\mathbb N$ 上的普通平方和开方，$L_F$ 为 $F$ 内周期点的最小周期，无则 $\infty$。$L_F=\infty$ 时令 $n/L_F=0$。

对 $1\le k\le n$，任一源在每个目标上的访问次数至多 $r_n(y)$，总访问次数不超过 $k$。因此对 $a\in\ell^1$，
$$
 \|K_k a\|_{[n]}\le\sqrt{k}\,\|a\|_1,\qquad
 \|K_k a\|_{2,F}\le\sqrt{k(1+n/L_F)}\,\|a\|_1 .
 \tag{276}
$$
这是先对 $K_k\delta_x=V_k(x,\cdot)$ 平方再用三角不等式。周期点的重复次数只在第二个界里出现。

记 $\eta(R)=\exp[-c\ln^2(2+\ln R)]$，以下 $c>0$ 可按有限次估计减小。若 $b$ 在每个倍增段上单调且 $0\le b\le1$，令 $a=\kappa b\,1_{\{x>R\}}$。则对 $R\ge3$，所有 $n\ge1$ 有
$$
 \boxed{\begin{aligned}
 \|U^n a\|_2&\ll\eta(R),\\
 \|K_n a\|_{[n]}&\ll\sqrt n\,\eta(R),\\
 \|K_n a\|_{2,F}&\ll\sqrt{n(1+n/L_F)}\,\eta(R).
 \end{aligned}}\tag{277}
$$
第一行用全体正整数的范数也成立。$F$ 不受大小限制。

**证明。** 对 $X=2^jR$，令 $a_X$ 为 $a$ 在 $(X,2X]$ 的部分，$l=\lceil(\log_2(2X))/4\rceil+1$。由 [式 (206)](../22-Balance/transport.md) 第一类，按 $\kappa(x)=(3\,1_{\{x\equiv2\pmod3\}}-1)/(2x)+O(x^{-2})$ 分部求和，对任意 $|f|\le1$ 有
$$
 \left|\sum_x a_X(x)f(T^l x)\right|\ll \eta(X).
$$
这里在所有 $X\le Z\le2X$ 上减去两端累积和时，所用 $l$ 足够长。误差速率来自把 [式 (241)](../23-Internal/mixing.md) 代入 [式 (167)–(168)](../21-Clock/renewal.md)，细节同 [式 (258) 的首段](../23-Internal/descent.md)。保留位数与 $\ln X$ 同阶，求和至多损失 $O(\ln X)$，可减小 $c$ 吸收。小尺度扩大常数。

可在每个末点选 $f(y)=\operatorname{sgn}(U^l a_X)(y)$，故 $\|U^l a_X\|_1\ll\eta(X)$。这一步在同一层的所有末点一起消项。$U$ 是 $\ell^1$ 压缩，因此 $n\ge l$ 时给出第一行的分段界。对 $j<l$，每点至多有两个一步原像，故
$$
 \sum_{0\le j<l}\|U^ja_X\|_2
 \le \sum_{0\le j<l}2^{j/2}\|a_X\|_2\ll X^{-3/8}.
$$
这也覆盖 $n<l$ 的第一行。对 $K_n$ 中余下的 $j\ge l$ 一起用 (276)，得到后两行的分段界。最后 $\sum_{j\ge0}\eta(2^jR)\ll\exp[-c'\ln^2(2+\ln R)]$，可用一半指数保留首项量级、另一半求和。逐点只有有限个原像，所以范数收敛的分段和给出所写的 $K_n a$。证毕。

## T113　正权有限近似

沿用 [式 (199)–(200)](../22-Balance/kernel.md) 的 $b_R,w_R$，设
$$
 v_R(x)=b_R(x)/x,\quad \lambda_R(x)=w_R(x)/x,\quad
 e_R=\sum_{x\ {\rm 奇}}\frac{b_R(x)-b_R(x+1/3)}{x}\delta_{Tx}.
$$
$\lambda_R$ 非负，支集在 $(R/2,3R/2]$，总质量 $d_0+O(R^{-1})$，$d_0=\ln(4/3)/2$。$e_R$ 非负且 $\|e_R\|_1\ll R^{-1}$。将 (200) 写成向量再望远镜相加，精确得到
$$
 \begin{aligned}
 P_n={}&K_n\lambda_R+(v-v_R)+U^n v_R-K_n e_R\\
       &+K_n\{\kappa(x)[1-b_R(2x/3)]\}.
 \end{aligned}\tag{278}
$$
最后一项的源在 $3R/2$ 以下为零，乘子单调。结合 $\|v-v_R\|_2\ll R^{-1/2}$、$\|v_R\|_1\ll\ln(2R)$、(276) 与 (277) 得
$$
 \boxed{\begin{aligned}
 \frac{\|P_n-K_n\lambda_R\|_{[n]}}{\sqrt n}
      &\ll\frac{\ln(2R)}{\sqrt n}+\eta(R),\\
 \frac{\|P_n-K_n\lambda_R\|_{2,F}}{\sqrt n}
      &\ll\frac{\ln(2R)}{\sqrt n}+\sqrt{1+n/L_F}\,\eta(R).
 \end{aligned}}\tag{279}
$$
无须截断末点，也无须给出轨道增长率。由于 $\|K_n\lambda_R\|_{[n]}\ll\sqrt n$，固定 $R=3$ 即得 $\|P_n\|_{[n]}\ll\sqrt n$。在第一行两边改成两个平方范数之差的绝对值并除以 $n$ 时，误差仍是同阶。普通平方和的估计要保留第二行的周期损失。
