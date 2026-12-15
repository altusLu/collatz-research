# XXIV　T282　模 4 检验的一层上界和主环的时间修正

[总览](README.md) · [极限质量](mod4-mass.md) · [原时钟](tilted-time.md) · [原平方和](tilted-bound.md)

取 $T=T_1$。令 $d=\tfrac12\log_2(4/3)$，$\alpha^\#=1-1/(64d)$。本页证明 (717)、(718) 可以把 $\beta_m$ 换成 $\beta_m^\#$，但必须同时换掉取样下标中的时间比例，且要另选一份固定截停权。

## 1　先立一个包含全部有限候选的截停集合

置 $\theta(x)=\inf\{j\ge0:T^jx\le128\}$，$m(x)=\lceil\log_2 x\rceil$，定义
$$
 B^\#=[1,128]\ \cup\
 \{x>128:M_i^\#(x)>1\quad(1\le i\le\min(m(x),\theta(x)))\}.
$$
特别地 $J_m^\#\cap[1,2^m]\subset B^\#$。有
$$
 \boxed{\begin{aligned}
 \#(B^\#\cap[1,X])&\ll X^{1-1/14000},\\
 t=\tau_{B^\#}(x)&\le128\log_2 x,\qquad
 M_i^\#(T^{t-i}x)<1,\quad
 T^{t-i}x\ge 2^{i/128}T^t x\quad(1\le i\le t).
 \end{aligned}}\tag{728}
$$
在第 $s$ 档距首次到低区至少有 $s-7$ 步，因为单步至多折半。用 (722) 读这些步，区间长度只比所用周期大固定倍数，求和给出首式。若 $x\notin B^\#$，取第一个乘子失败的 $j\le\min(m(x),\theta(x))$。对中间点 $T^i x$，$0<i<j$，有 $m(T^i x)\ge m(x)-i$，$\theta(T^i x)\ge j-i$，而 $M^\#_{j-i}(T^i x)=M_j^\#(x)/M_i^\#(x)<1$。故途中没有截停。直到这一段的末步，所有输入都高于 128，故 (721) 证明中的实乘积界给 $T^j x\le 2^{-j/128}x$。重复并在每个中间点重用即可。

用 $B^\#$ 定义 (622) 的截停层 $h_i^\#$，由 (728) 和 [T242](stopped.md)–[T243](entrance-law.md) 得 $\nu^\#=\lim_i h_i^\#$，$\nu^\#(G)=d_0d(G)$。具体地，在 (624) 中将提前命中的幂次取为 $1/14000$，且第 $s$ 档只有 $128s+1$ 个可能的时间。其余的 $\kappa$ 消项不变。由 (623) 的稀疏集收敛及 (274) 的逐层上界，$\sup_i h_i^\#(x)\ll_\epsilon 1_{B^\#}(x)x^{-1+\epsilon}$，取 $0<\epsilon<1/28000$ 即有幂次尾，乘任意固定次 $\log(2x)$ 也可和。因全体周期点的稀疏性与截停选择无关，(627)、(629)、(679)、(681) 的证明可同时换用 $\nu^\#$。这里不需要 $\nu^\#$ 在低区的逐点下界。

## 2　保持严格记录，重新核对主环

必须先修正时钟。入环前已经累积的模 4 分数可能远大于 $H(x)/64$，不能对所有前缀只把 (714) 的统一 $\mu$ 换成 $1/64$。令
$$
 H^\#(x)=H(x)+\frac{W_{H(x)}(x)-2H(x)}{128d}
 \qquad(H(x)<\infty),\qquad H^\#=\infty\quad(H=\infty).
$$
记 $\widetilde S(u)=\nu^\#\{x:H^\#(x)>u\}$，$S_0^\#(u)=\nu^\#\{x:H(x)>u\}$。由于 $H\le H^\#\le4H$，有 $S_0^\#\le\widetilde S$，并且
$$
 \boxed{\begin{aligned}
 \sum_{m\ge1}|\beta_m^\#-\widetilde S(\alpha^\# m)|&<\infty,\\
 \widetilde S(\alpha^\# m+a)&\le\beta_m^\#+C e^{-c\ln^2(m+2)}+C2^{-c a}
                               \quad(a\ge0).
 \end{aligned}}\tag{729}
$$
核对 (715) 的所有变化如下。对目标 $b\in B^\#,\ b>128$，用 (728) 切开 $\Phi_N^\#(b)$，即得 (713) 的带分版本。所有记录时刻 $t$ 仍满足 $t\le256\log_2(2x),\ b\le2x$，因 $M_t^\#\ge M_t$。所以换序的可和控制由上一节给出。每个通过的 $b\le 2^m$ 都已在 $B^\#$ 中，无需先缩短高度。两次记录同样必须相隔超过 $m$。

对 $h=H(x)<\infty$，主环上每步都只取基本分 2，精确公式为
$$
 M^\#_{h+k}(x)=\frac{w_h(x)}x\,
 2^{d(H^\#(x)-\alpha^\#(h+k))}(\sqrt3)^{k\bmod2}.
$$
因此 $b>128,\ b\in J^\#_m$ 蕴涵 $H^\#(b)>\alpha^\#m$，任何记录源也满足 $H^\#(x)\ge H^\#(b)$。反向令 $l=\log_2(2x)$，设 $m\ge512l,\ H^\#(x)>\alpha^\# m+2048l$，则 $H(x)>512l$。仿照 (715) 取到 1 为止或无穷时间的最小位置 $t$。由损失界有 $t\le256l$，故 $b=T^t x>128$ 且 $b\le2x\le2^m$。即使 $t+m>h$，这时直到第 $t+m$ 步，主环部分所有乘子也大于 1，因为 $d(2048-256)>1$。这就给出一次贡献。重计的部分由 $512l>m$ 控制，剩下的时钟短窗每个源至多 $O(l)$ 项。将 $\Phi^\#$ 换成 $\Phi^\#_m$ 用 (723)–(724)，即得 (729)。

## 3　传回原量只取需要的方向

因为 $H^\#$ 一般不是整数，取 $m_j=\lfloor(j+1)/\alpha^\#\rfloor$，故 $\alpha^\# m_j\le j+1$，$m_j$ 严格递增。于是
$$
 \boxed{\begin{aligned}
 \sum_{j\ge1}\big(S_0^\#(j+1)-\beta^\#_{m_j}\big)_+&<\infty,\\
 \mathcal E_n&\le C+\sum_{j=1}^n(\beta^\#_{m_j})^2+
            \frac{(\sum_{j=1}^n\beta^\#_{m_j}+C)^2}{102225496},\\
 \frac{\mathcal E_n(2^n)}n&\le(\beta^\#_m)^2+\frac{C(1+m)}n+
              \min\left\{\frac{(n\beta^\#_m+C)^2}{102225496n},
                                   Cn(\beta^\#_m)^{21/10}\right\},
 \quad m=\left\lceil 2^{(\log_2(n+2))^{2/3}}\right\rceil .
 \end{aligned}}\tag{730}
$$
第一行由 $S_0^\#(j+1)\le\widetilde S(\alpha^\# m_j)$ 及 (729)。按 (717) 证明，只付正部误差就足够，列均有界。最后一行按 (718) 用 (729) 的上界及 (727)，无额外环时同样可删去整个回访项。这里没有得到真实时钟和修正时钟的两侧可和比较，也未从分数表推出 $\beta_m^\#\to0$。
