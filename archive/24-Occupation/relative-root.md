# XXIV　T432　按两个起点的比值给相遇时限，最小代表的总权仍与自身倒数同阶

[总览](README.md) · [旧的时限差](root-screen.md) · [局部计数](adjusted-sieve.md) · [正向筛](tilt-push.md) · [代表的算术](relative-clock.md)

只在正的模 3 单位之间比较。$T$ 保持单位性，故这里包括所有环，每个分量也都含单位。固定
$$
 g=313/5000,\qquad c=65536,\qquad
 B=7\cdot2^{19},\qquad D(u)=B(u^{1/32}-1)\quad (u\ge1).
$$
常数选得使 $D(u)\ge(B\ln2/32)\log_2u\ge (7c/6)\log_2u$。对 $y\le x$ 定义
$$
 \boxed{\begin{aligned}
 y\trianglelefteq x\quad&\Longleftrightarrow\quad
    T^i x=T^j y \text{ 对某 } 0\le i,j\le D(x/y),\\
 b(x)&=\min\{y:y\trianglelefteq x\},\qquad
 \mathcal M=\{x:b(x)=x\}.
 \end{aligned}}\tag{1135}
$$
时限的纯整数检验为 $y(B+\max(i,j))^{32}\le xB^{32}$。它允许不同时间的相遇，包括直接下降和反向找到一个较小前驱。与 (645) 的时限不同，这里两条路的总长度都受起点比值约束。

## 1　合并次数不出现在权重中

$D(uv)\ge D(u)+D(v)$。若 $T^i x=T^j y$ 和 $T^a y=T^d z$，则 $T^{i+a}x=T^{j+d}z$，故关系传递，$b(x)\in\mathcal M$。给定 $b=b(x)$，取任意见证 $i,j$。**两条路径上的每个点都至少是 $b$**。否则若第一条在位置 $u$ 到了 $w<b$，对 $x,w$ 用时刻 $u,0$。若第二条在位置 $v$ 到了 $w<b$，对 $x,w$ 用时刻 $i,j-v$。两次都因 $D(x/w)\ge D(x/b)$ 得到矛盾。这是下节把两条路径的加法修正放进一个短区间所需的条件。

若 $b\in\mathcal M$，则 $T^i b>b2^{-6i/(7c)}$ 对一切 $i\ge1$，否则可用 $i,0$ 删除 $b$。特别有 $\mathcal M\subset B''$，其中 $B''$ 是 (1124) 的入口。取该入口的固定正权 $\nu$，记 $\omega=b_*\nu$ 为把每一份质量全部加在其最小代表上的权。则
$$
 \boxed{\begin{aligned}
 \operatorname{supp}\omega&=\mathcal M,\qquad
 \omega(b)\asymp1/b\quad(b\in\mathcal M),\qquad
 \omega(G)=d_0 d(G)\quad(G\text{ 不变}),\\
 \left\|P_n-\sum_{j=1}^n U^j\omega\right\|_2&\ll1,\qquad
 \sum_{b>R}\omega(b)\ll R^{-g}.
 \end{aligned}}\tag{1136}
$$
下界直接用 $\nu(b)\gg1/b$。不变集上的等式来自实际相遇。尾界用 $b(x)\le x$。对两张从 1 到 $n$ 的访问表，删去到相遇前的项，再截齐同一公共尾，两表之差的一次范数至多 $2(i+j)$。$i+j\le2B x^{1/32}$，由 $\nu$ 的尾界及 $1/32<g$，加权误差可和。按 (1124) 之前的入口比较得二范数结论。任何绕圈都保留在公共尾中。

## 2　单个代表接收的全部倒数权

更强地，令 $F=2^h,\ h\ge0$，则
$$
 \boxed{\displaystyle
 \sum_{\substack{x\in B'',\,3\nmid x,\ b(x)=b\\Fb\le x<2Fb}}\frac1x
     \ll \frac{F^{-\sigma}}b,\qquad
 \sigma=g-\frac{2-g}{32}=\frac{329}{160000}>0 .}\tag{1137}
$$
先设 $b<F^{1/32}$。直接用 $B''$ 上的倒数尾，得
$(Fb)^{-g}\le b^{-1}F^{-g+(1-g)/32}$，已经足够。以下设 $b\ge F^{1/32}$。两条路径各长 $O(F^{1/32})$。写 $a=A_i(x)-A_j(b)$，$d=i-j$。按实际乘积式和第 1 节的高度下界，
$$
 \left|\ln(x/b)-d\ln2+a\ln3\right|\ll F^{1/32}/b .
$$
$d$ 只有 $O(F^{1/32})$ 种。给定 $d$，因 $\ln(x/b)$ 在宽 $\ln2$ 的区间内，误差有界，故 $a$ 只有 $O(1)$ 种。固定 $(d,a)$ 后，$x$ 在长 $O(F^{1+1/32})$ 的单个区间内，与 $b$ 无关。按 (1122) 推出的局部计数，该区间至多含 $O(F^{(1+1/32)(1-g)})$ 个旧入口。乘上整数对的种数并除以 $Fb$，正得 (1137)。对 $h$ 求和给出 (1136) 中尚缺的上界。没有把合并进来的质量当成一份 $1/b$ 直接舍去。

一般用 $D(u)=B(u^\alpha-1)$，只要 $B\alpha\ln 2\ge 7c/6$ 且 $0<\alpha<g/(2-g)$，同证得到 $\sigma=g-(2-g)\alpha$。本页选 $1/32$ 以方便用整数比较。指数损失的两部分分别来自可能的时间差和每个短区间内的局部计数。
