# XXIII　T105–T108　下降、首次奇落点与剩余的指数差

[本轮导航](README.md) · [T78–T80](../21-Clock/renewal.md) · [T40–T41](../15-Tails/landing.md) · [T16](../12-Diagnostics/escape.md)

本页只论正号。沿用 $\lambda=\log_2 3,\ \alpha_0=1-\lambda/2>0,\ \beta=1/\alpha_0$。$X_u$ 均匀取 $1$ 至 $\lfloor2^u\rfloor$，$u$ 可非整数。$Y_R$ 表示首次遇到的 $\le R$ 的奇数，$\tau_R$ 是相应快捷时刻，包括初始时刻。未到时两者都是 $\infty$。此处 $R$ 表示数值门槛，引用 XV 时用 $R=2^j$。不把门槛以下的偶数当成奇落点。

## 1　T105　保留首次到达及其时间

取 $u\ge L$，$L$ 足够大且 $L\ge 2\log_2 R+10$。用辅助独立公平位 $\epsilon_i$ 定义
$U_t=u-t+\lambda\sum_{i=1}^t\epsilon_i$，$\sigma=\min\{t:U_t\le L\}$。到达时 $U_\sigma\in[L-1,L]$。有
$$
 d_{\rm TV}\left(
 \mathcal L(\tau_R(X_u),Y_R(X_u)),
 \mathcal L(\sigma+\tau_R(X_{U_\sigma}),Y_R(X_{U_\sigma}))
 \right)\le C e^{-c\ln^2 L}.\tag{258}
$$
右端在辅助路径停下后按终端高度重抽一次整数，两个坐标使用同一个整数。总变差取半个 $\ell^1$。门槛以下任意指定的目标子集也适用。

**证明。** [式 (167)–(168)](../21-Clock/renewal.md) 的整段比较中代入 [式 (241)](mixing.md)，$t=\lfloor u/4\rfloor$，保留 $\lfloor t/8\rfloor$ 个三进制位。对各奇步数的联合重加权因子都至多 1，故混合总损失至多 $C u e^{-c\ln^2 u}$，其余是不完整区间及二项尾的指数损失。减小 $c$ 可吸收 $u$。当 $v>L$ 时，在高度 $v$ 使用该比较，原侧前 $t+1$ 步、替代侧前 $t$ 步提前命中的概率均至多 $C R2^{t+1-v}$，因为每步至多折半，替代尺度至少 $v-1$。此量也指数小。故可在整段末点上接回后续的首次时刻与奇数值，得到以概率各半改用 $v-1$ 或 $v+\lambda-1$ 并把时钟加 1 的递推，误差 $C e^{-c\ln^2 v}$。不需要知道真实轨道第一位与末点的联合分布。

按该递推迭代到 $\sigma\wedge n$。每个单位高度带在第一次访问以后再过 $k$ 步仍在该带的概率，至多为 $\Pr(\lambda\sum_{i=1}^k\epsilon_i-k\ge-1)$，由二项指数矩随 $k$ 指数衰减。各带期望访问次数一致有界。把误差在高度带上求和得 $C'e^{-c'\ln^2 L}$，同一尾界也给 $\Pr(\sigma>n)\to0$。这证明 (258)。此处没有把小概率的特定落点拿来作条件。

**推出 A。** 给定任意 $f(n)\to\infty$，先固定大 $L$，把目标定在停止高度以下，以便同时估计提前命中和终端未达。

对 $v\in[L-1,L]$ 的 $X_v$，用 [XVI 式 (55)](../16-Mixing/passage.md) 的纯二项计数，$N=\lceil L\rceil,\ m=\lfloor L/2-5\rfloor$，固定 $0<\gamma<1-H_2(1/\lambda)$。扩大源区间损失至多常数倍。除 $O_\gamma(L^2 2^{-\gamma m})$ 外，至多 $C_\gamma N$ 步见到 $\le2^m$ 的整数，再至多 $m$ 步即见奇数。故在 (258) 取 $R=2^m$，先固定 $L$ 让 $u\to\infty$，因 $\Pr(\sigma>6u)\ll e^{-cu}$，除 $C e^{-c\ln^2 L}+O_\gamma(L^2 2^{-\gamma m})+o(1)$ 外，在 $7u$ 快捷步内到达。$X_u\ge2^{u/2}$ 的例外概率至多 $2^{-u/2}$，故所需普通步数至多 $14u\le(28/\ln 2)\ln X_u<436\ln X_u$，且最终 $f(X_u)\ge R$。再令 $L\to\infty$，得到 [A 所用的自然密度一结论](https://www.proofatlas.ai/formalizations/natural-density-log-time-collatz/)。不要求 $f$ 单调，也未先验假定终端小整数都会到 1。

## 2　T106　只靠二项尾的首次落点集合界

令
$$
 \theta=H_2(1/\lambda),\quad g_0=1-\theta,\qquad
 g=g_0+1/351.
$$
这里 $H_2(t)=-t\log_2t-(1-t)\log_2(1-t)$。对 $R\ge2$、$2^u\ge R$，$E$ 为 $[1,R]$ 中任意奇数集。下面证明
$$
 \boxed{\Pr(Y_R(X_u)\in E\ \text{或}\ Y_R(X_u)=\infty)
 \le C e^{C\sqrt{\ln R}}\left(|E|/R+R^{-g_0}\right).}\tag{259}
$$
与[第 102 稿式 (2)](https://rstation.ai/problems/collatz/papers/102) 相比，指数少 $1/351$。下文只在明确注明的位置用其式 (6) 恢复这段差。

**第一步，切去过高的源。** 记 $j=\lfloor\log_2 R\rfloor$，$L=\lceil\exp(K\sqrt j)\rceil$。取固定 $K$ 足够大，使 (258) 误差小于 $2^{-j}$，且对大 $j$ 满足门槛条件。若 $u>L$，只需控制 $v\in[L-1,L]$ 的起点。若 $u\le L$，直接用 $v=u$。区间上端可再扩大到 $2^N$，$N=\lceil v\rceil\ge j$，概率至多多一个常数因子。$N\le L$。小 $j$ 由调常数处理。这一步要用 (241) 的具体速率，仅知道所有负幂衰减不能直接这样取 $L$。

**第二步，单层的坏点数。** 在 $(2^{s-1},2^s]$ 内标记 $s$ 步内未进入 $[1,2^{s-1}]$ 的整数。它们的数目至多
$$
 C\,2^{\theta s}.\tag{260}
$$
确实若 $a$ 为前 $s$ 步奇数次数，则
$2^{s-1}<T^s x\le 3^a\exp(s/(3\cdot2^{s-1}))$，故 $a\ge s/\lambda-O(1)$。在完整 $[1,2^s]$ 上每个 $s$ 位奇偶字恰出现一次，求二项尾时用 $t=(1/\lambda)/(1-1/\lambda)>1$，由 $t^{-s/\lambda+O(1)}(1+t)^s$ 得 (260)。这是一次整区间计数。

**第三步，回到原区间。** 从 $N$ 依次降到 $j$，允许提前进入更低层。设 $t_*=2(N+1)^2$。若在预算内未到 $[1,2^j]$，至少有一层 $s>j$，首次到 $[1,2^s]$ 已在预算内而且落在该层坏集中。因为各层若成功总用时不超过 $\sum_{s\le N}2s$。每层只从同一个原始均匀源拉回一次。对大 $j$ 有 $2^j\ge4t_*$。用 [XVI 式 (53)](../16-Mixing/passage.md) 取完整源、公差 1，所有坏层的总概率至多
$$
 C(t_*+1)^2\sum_{s=j+1}^N 2^{-g_0 s}\ll (N+1)^4 2^{-g_0j}.
$$
这也控制未在预算内进入 $[1,R]$。在预算内首次进入 $[1,R]$ 的状态允许为偶数，除尽 2 后恰为 $Y_R$。若 $Y_R\in E$，该状态必在 $\{2^v a:a\in E,\ 2^v a\le R\}$，大小至多 $(j+1)|E|$。对实际门槛 $R$ 使用 (53)，其中证明只用先前值大于实门槛，故同样成立。必要时取 $N\ge\lceil\log_2 R\rceil$，由 $2^v\ge R$ 已保证。于是再加至多 $C(N+1)^4(j+1)|E|/R$。代入 $N\le L$ 得 (259)。

若原源为 $(X/4,X]$ 的均匀奇数，$X\ge4R$，在 $[1,\lfloor X\rfloor]$ 上限制到这个固定正比例子集即可。对奇源，快捷时钟观察到的奇数序列正是奇数映射的轨道。因此集合和失败两项的上界均成立。

## 3　T107　把完整 B 缩减为一个坏点计数

本节条件 **D** 就是 [第 102 稿式 (6) 的第一项](https://rstation.ai/problems/collatz/papers/102)。令 $r_0=999999/1000000$，在 $[2^m,2^{m+1})$ 中，前 $m+\lfloor m/14\rfloor$ 步未到 $\le 2^{\lfloor r_0m\rfloor}$ 的点数满足
$$
 \#\mathrm{Bad}_m\le C m\,2^{(1-g)m} .\tag{D}
$$
D 是原 B 的一个子命题。外部参数的来源还可查[第 93 稿第 8 节](https://rstation.ai/problems/collatz/papers/93)。本文没有复证其中的算术分离。

**在 D 下**，把第 2 节单层预算改成 $2s$。对 $s\ge2$，层 $(2^{s-1},2^s]$ 除端点外属于秩 $m=s-1$，未能降一层者必属 $\mathrm{Bad}_{s-1}$，端点本身一步即降。故 (260) 的右侧可换成 $Cs2^{(1-g)s}$。其余证明不变，$\sum_{s>j}s2^{-gs}\ll(j+1)2^{-gj}$，得到
$$
 \Pr(Y_R(X_u)\in E\ \text{或}\ Y_R(X_u)=\infty)
 \le C e^{C\sqrt{\ln R}}\left(|E|/R+R^{-g}\right).\tag{261}
$$
于是 B 在库内使用的两个式子都可由 D 供给。没有额外调用光滑首次落点定理。

## 4　哪些旧命题需要那段指数

* [T40–T41](../15-Tails/landing.md) 的 (45) 求并只需把 (43) 的 $g$ 换成 $g_0>0$。因 $j\ge r$，$e^{C\sqrt j}2^{-g_0j}\le C'e^{-c(j+r)}$，其余项不变，原 (44)、(46) 成立。(47) 中 $Ce^{C\sqrt r}2^{-g_0r}$ 可整个吸收到已有的 $Ce^{-cr}$ 中，缩小 $c$ 即可，集合项仍是 $Ce^{C\sqrt r}2^{-r}|\mathcal E_{r,h}|$。故原三条结论不需要 D。此处没有声称 (43) 的更强指数已无条件成立。
* [T53 的 (91)](../18-Front/tail.md) 只需 $\sum_{l>l_0}Ce^{C\sqrt l}(e^{-l/200}+2^{-g_0 l})\to0$。[T57](../18-Front/pairs.md)、[T62](../19-Alternation/gates.md)、[T63](../19-Alternation/landing.md) 沿用这些有限迟到与逐层时钟论证。特别是 $6m$ 的时限仍从首次奇落点起算。没有改变原前缀内的抽样。在只用来去掉有限迟到的其他位置也可用 [T80](../21-Clock/renewal.md)。
* [T45](../16-Mixing/passage.md) 的原 (59) 要保留 $g$，可用 D 和 (261)。不加 D 时，若分量最小元超过 $Y$，其起点必无门槛 $Y$ 下的首次奇落点，按两端求并直接得 $Ce^{C\sqrt{\ln Y}}Y^{-g_0}$。
* [T16](../12-Diagnostics/escape.md)、[T24](../13-Branching/inverse.md) 的原指数也保留 D。下面给出不加 D 的版本。不能把 $g_0$ 的结果标成 $g$。

## 5　T108　不引入 D 的逃逸幂和

对任意固定 $q>\theta$，不重复轨道的主干奇数 $x_i$、分支最小奇数 $b_i$、分支上密度 $p_i$ 满足
$$
 \sum_i(x_i^{-q}+b_i^{-q}+p_i^q)<\infty.\tag{262}
$$
取 $v<1/\lambda$ 充分接近 $1/\lambda$，使 $v>1/2,\ \theta'=H_2(v)<\min(q,1)$。再取 $\lambda v<r'<1$。在 $[2^s,2^{s+1})$，若 $s$ 步内未降到 $2^{\lfloor r's\rfloor}$，由 (260) 的乘积估计，末值不超过 $2\cdot3^a\exp(s/(3\cdot2^{\lfloor r's\rfloor}))$，故 $a>vs$。整区间有完整的 $2^s$ 个字，坏点数 $\ll2^{\theta's}$。

于是 [XII 第 2 节](../12-Diagnostics/escape.md) 的计数中以 $\theta',r'$ 代替 $u,r$。具体地，快捷轨道中低于 $2^{s+1}$ 的点数 $N_s$ 满足 $N_s\le N_{s-1}+C2^{\theta's}+CsN_{\lfloor r's\rfloor}$，因为固定步数的前移在不重复轨道上单射。归纳得 $N_s\ll2^{\theta's}$。非坏的最小奇数 $b_i$ 首次降到严格低于 $2^s$ 的时刻至多 $s$，末点在 $[2^{s-1},2^s)$，其奇部必已在主干上，否则仍属同一分支而更小。每个主干奇部在这档至多对应一个末点。给定末点、时间和奇步数，按 (54) 的乘积估计，起点落在长度 $O(s)$ 的区间。故该档的 $b_i$ 有 $O((1+s)^3 2^{\theta's})$ 个。前两和收敛。

若 $b_i>2^s$，该分支的首次奇落点要么不存在，要么已在主干上。由 (259) 对全体此类分支的并取上界，得上密度 $\ll e^{C\sqrt s}2^{-(1-\theta')s}$。由 [XII 第 3 节](../12-Diagnostics/escape.md) 和已推的 J，先对有限分支逐个比较上下密度再取上确界，同一上界乘常数控制 $\sum_{b_i>2^s}p_i$。对 $q<1$ 在每档用计数的 $1-q$ 次幂乘总质量的 $q$ 次幂，得 $O((1+s)^3 e^{C\sqrt s}2^{(\theta'-q)s})$，可求和。$q\ge1$ 由较小的指数推出。此法没有覆盖原 $q=592/625$，也没有得到临界发散。
