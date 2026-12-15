# XXIV　T389　在首次到达以前指定任一段，奇步数的两侧都有指数界

[总览](README.md) · [单块上界](speed-pressure.md) · [速率入口](rate-gate.md) · [单一观测时刻](speed-sample.md)

沿用 (662) 的 $\mu=1/128,\ B_\mu,\tau=\tau_\mu,\psi=\psi_\mu$，记 $A_{[i,j)}$ 为第 $i$ 至第 $j-1$ 步的奇输入数，第一个输入在时刻 0。令
$$
 W_p([i,j))=(2p)^{A_{[i,j)}}(2-2p)^{j-i-A_{[i,j)}}.
$$
固定 $K$，按 $0=i_0\le i_1\le\cdots\le i_K=t$ 划时间段。每段各选一个固定参数 $|p_v-1/2|\le10^{-4}$。有
$$
 \boxed{\displaystyle
 \sup_{b\in B_\mu}
 b\sum_{\substack{\tau(x)=t\\\psi(x)=b}}
       \frac1x \prod_{v=1}^K W_{p_v}([i_{v-1},i_v))
       \le\exp(o_{K,\boldsymbol p}(t)).}\tag{1013}
$$
对分段位置一致。若只对整个 $[0,t)$ 加权，(1013) 对 (1011) 中的全部 $p$ 成立。

## 1　跨段的块必须保持完整

由 (662)，任何末段的斜率不超过 $2^{-\mu j}$，实际整数轨道给出 $\mathcal R_t^\mu$ 中的字。由 (667) 有 $b/x\le e^{C_\mu}3^{A_t}2^{-t}$。只剩对兼容字求带权斜率和。即使已放宽到全部 $\mathcal R_t^\mu$，仍须保留末点的整除条件。

按 (1012) 的完整块分解。若某一个块内部穿过一条或多条时间切线，则整块单独结算。其余同一段的连续完整块作一组。单列块至多 $K-1$ 个，所有组的两个端点只有 $(t+1)^{O(K)}$ 种安排。给定边界，一组一组从末端取上确界，前一组的正整数目标是后一组的实际逆像，故可乘各组上界。整段同权的组由 (1011) 花 $\exp(o(t))$，在 $0\le l\le t$ 上用单调上包络。单列块长 $l$ 时则按 $p=1/2$ 用 (1012)，再乘最多 $(1+2\cdot10^{-4})^l$。因为
$$
 \gamma=\mu J(\theta)>0.00025>\ln(1+2\cdot10^{-4}),
$$
故这组有常数上界。即使同一块横跨好几条切线也只付一次。得到 (1013)。单一整段时没有切线，无须此参数收缩。

## 2　从权重到尾概率

对容许的小倾斜令
$$
 p_\delta=\tfrac12+\min(\delta,10^{-4}),\qquad
 R(\delta)=L_{1/2+\delta}(p_\delta)>0
                      \quad(0<\delta\le1/2).
$$
$R(\delta)=J(1/2+\delta)$ 当 $\delta\le10^{-4}$，其后线性延续。若 $I=[i,j)\subset[0,t)$，则
$$
 \boxed{\displaystyle
 \sum_{\substack{\tau=t,\ \psi=b\\
       |A_I-|I|/2|\ge\delta |I|}}\frac1x
 \ \le\ b^{-1}\exp[-R(\delta)|I|+o_\delta(t)].}\tag{1014}
$$
绝对值内的量是 $A_I$ 减去段长的一半。对高侧在 $I$ 上取 $p_\delta$，对低侧取 $1-p_\delta$，其余段取 $1/2$，分别由 (1013) 取出权重下界即可。任一端点可重合。把至多 $(t+1)^2$ 个区间相加仍只花次指数代价。也可对固定个数互不相交的区间指定各自偏差及方向，把 $R(\delta)|I|$ 相加。重叠区间不能这样相加。

此外对任意固定 $0<u<d_0$，置 $\delta=(d_0-u)/\ln3$，有
$$
 \boxed{\displaystyle
 \sum_{\substack{x\le e^{un}\\\tau(x)\ge n}}\frac1x
 \ \le\ \exp[-R(\delta)n+o_u(n)].}\tag{1015}
$$
事实上 $t=\tau(x)\ge n$，$b=\psi(x)$ 时
$$
 \ln x=\ln b+d_0t-(A_t-t/2)\ln3-\Delta,\qquad
                 0\le\Delta\le C_\mu/b,
$$
故 $A_t-t/2\ge\delta t-C_\mu/\ln3$。按整段取 $p_\delta$，常数偏移只花常数因子。由 (663) 有 $\sum_{b\in B_\mu}1/b<\infty$，再按 $t\ge n$ 求几何尾即得。

这些都是上界，不要求 (665) 的有利下界。只有正单位入口才可用 (665) 把 (1014) 除以 $h_t(b)$ 得到相对上界。非单位入口的全部前驱都是连续偶步，相对奇步数分布根本不集中在一半。
