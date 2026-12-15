# XXIV　T266　只读一个经过筛选的首达层，误差对到达时钟一致

[总览](README.md) · [固定入口](entrance-law.md) · [未达尾](square-tail.md) · [逐层缺额](deficit-layer.md) · [原量](deficit-square.md)

用 T242 的 $B,\tau,Q_M,h_i(b),w$ 或 T257 的速率版本。记 $h_k^{(1)}=\sum_{H(x)=k}1/x$，将它和入口向量 $h_i(b)$ 区分。对 $N\ge1,M\ge0$ 定义有限量
$$
 F_N(M)=\sum_{\substack{H(x)=N+M\\\tau(x)\ge M}}\frac1x
       =\sum_{H(y)=N}Q_M(y),\qquad
 W_N=\sum_{H(b)\le N} w(b).
$$
第一式只在一次首达层内做筛选。$\tau=M$ 的点保留，测试的是时刻 $0,\ldots,M-1$ 没有截停。$N>0$ 保证在前 $M$ 步没有经过 1，得到第二种求和。

## 1　允许任意长的未筛后段

有 $c,C>0$ 使
$$
 \boxed{\begin{aligned}
 F_N(M)&=\sum_{H(b)\le N} h_{M+N-H(b)}(b),\\
 \sum_{N\ge1}\sup_{L\ge M}|F_N(L)-W_N|&\le C e^{-c\ln^2(M+2)},\\
 \sum_{H(y)=N}Q(y)&=W_N=d_0-s_{N-1}.
 \end{aligned}}\tag{687}
$$
这里 $s_0=\sum_{H(b)>1}w(b)$，$W_N\uparrow d_0p$。第一行按第一个截停点分类。由于 $1\in B$，首次截停必不晚于首次到 1。从 $b$ 开始剩下恰 $H(b)$ 步，故入口时刻唯一。置 $r_i(b)=h_i(b)-w(b)$，第二行由
$$
 \sum_{N\ge1}\sup_{L\ge M}|F_N(L)-W_N|
 \le\sum_{b:H(b)<\infty}\sum_{t\ge0}\sum_{i\ge M+t}|r_i(b)|
 \le\sum_{i\ge M}(i-M+1)\|r_i\|_1
$$
及 (623) 直接成立。固定 $b$ 后，$t=N-H(b)$ 对每个 $N$ 只出现一次。若不取上确界而只取 $L=M$，则最后的 $i-M+1$ 也可去掉。最后对固定 $N$，$H(y)=N$ 只含 $y\le2^N$，逐点取极限即得第三行。这里没有假定所有轨道都能到 1。

## 2　同一个时钟两端都可给有限估计

若只在 $B^\times$（或 $B_\mu^\times$）截停，添加上标 $\times$。此时 (687) 仍成立，$W_N$ 保持不变。对**速率规则**和 $N>M\ge0$ 还有双侧比较
$$
 \boxed{\displaystyle
 c\,(W_N-W_{N-M})\le h_N^{(1)}-F^\times_{N-M}(M)
 \le C\,(W_N-W_{N-M}).
 }\tag{688}
$$
**证明。** 先限于速率规则。一个非单位源写作 $2^d u$，$u$ 是 3 的奇倍数。经 $d+1$ 步必到单位 $z=(3u+1)/2$，此前未遇单位。从此不再离开单位。故 $\tau^\times$ 仍然有限，且在第 $m$ 档上为 $O_\mu(m+1)$，按档规则则为 $O((m+1)^2)$。取单位截停集合重用 (622)–(624)，获得同样的一次范数收敛和时间尾。两份极限一致，因为从非单位截停点 $c$ 出发到单位截停点的延迟固定，且第 $i$ 层在 $c$ 上恰有质量 $2^{-i}/c$。把延迟前的负下标置零，由 $\sum_{c\in B}1/c<\infty$ 取极限即可。

对于单位入口 $b$，$h^\times_i(b)$ 的单位源部分不超过 $h_i(b)$。全部非单位源按上述 $d$ 拆分，固定 $d$ 时 $x\mapsto z$ 单射，$1/x\le 2^{1-d}/z$，可用 $h_{i-d-1}(b)$ 控制。故由 (665)，速率规则下 $c w(b)\le h_i^\times(b)\le C w(b)$，其中下界用 $h_i^\times(b)\ge h_i(b)$。按档规则由 (636) 也有上界，但 (635) 只给 $c/b$，故该规则下 (688) 只主张右侧和左侧的非负性。

最后由首次截停分类，
$$
 h_N^{(1)}-F^\times_{N-M}(M)=
 \sum_{\substack{b\in B^\times\\N-M<H(b)\le N}}h^\times_{N-H(b)}(b).
$$
这里按所用规则把 $B^\times$ 换为 $B_\mu^\times$。由上段得所述比较。若仍在非单位处截停，$w(c)=0$ 却有 $h_i(c)>0$，右侧比较不能从该论证直接得到。

## 3　把单层检验直接代回原平方和

任选非负整数列 $M_N$，包括恒为零。若需逐点速率，可取 $M_N=\lceil N^\delta\rceil$，任意 $\delta>0$。也可取
$M_N=2^{\lceil(\log_2(N+2))^{2/3}\rceil}=N^{o(1)}$。令 $b_N=d_0-F_N(M_N)$。由 (687)，$b_N=s_{N-1}+O_A((1+N)^{-A})$ 对上述两个增长例子和任意 $A>0$ 成立。对所有选择都有
$$
 \boxed{\begin{aligned}
 \mathcal E_n&\le C+\sum_{N=2}^{n+1}b_N^2
       +\frac{\big(C+(\sum_{N=2}^{n+1} b_N)_+\big)^2}{102225496},\\
 [\text{式 (221) 消失}]&\iff\limsup_N F_N(M_N)=d_0 .
 \end{aligned}}\tag{689}
$$
第一行只需误差可和，按 (681)–(682) 对 $s_j$ 的证明。第二行用 (687)、(633)。固定 $M$ 时误差随 $N$ 可和，未给定关于 $N$ 的逐项速率。有限量 $F_N(M)$ 的筛选减少了时间误差，尚未证明其极限能取到总质量 $d_0$。
