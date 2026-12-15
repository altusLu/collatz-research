# XXIV　T315　同一完整前缀内的异时合流比例与分量熵

[总览](README.md) · [类内分量](prefix-labels.md) · [相对对数](entropy-clock.md) · [下降时钟](entropy-descent.md) · [准确窗口](entropy-limit.md)

取 $x$ 在 $1,\ldots,2^N$ 中等权，$0\le k\le(1-\epsilon)N$，$\epsilon>0$ 固定。令 $c=c(x)\in[1,2^k]$ 为低位代表，$M=N-k$，$J=2^M$。同一 $c$ 恰为同一完整 $k$ 位奇偶前缀。对整数 $t,D\ge0$ 定义
$$
 g_{t,D}(x)=\frac1J\#\{1\le u\le2^N:\ c(u)=c(x),\
   T^i u=T^t x\ \text{对某个 }i\ge0,\ |i-t|\le D\},\qquad
 L_{N,k}(t,D)=2^{-N}\sum_x\ln\frac1{g_{t,D}(x)} .
$$
有相遇就算这个 $u$ 一次，包括 $u=x$。因而 $1/J\le g_{t,D}(x)\le1$。$t,D$ 分别增大时 $g$ 都不减，对 $t$ 使用相遇后同步前移。$L$ 只用有限正向轨道，允许不同起点的时差，保留了各个 $x$ 在本类中能合流的份额。取负对数后求均值，这和先合并全体有向对再取负对数不同。

## 1　无限时限的计数和有限时限的下界

用 $\pi_c(C)$ 表示类内分量比例，$\mathbf H(\pi)=-\sum_C\pi(C)\ln\pi(C)$。有
$$
 \boxed{\begin{aligned}
 L_{N,k}(t,D)&\ge\mathbb E_c\mathbf H(\pi_c)
                   =\mathbf H+O_\epsilon(N^{-\gamma}),\\
 \lim_{\min(t,D)\to\infty} L_{N,k}(t,D)
                  &=\mathbb E_c\mathbf H(\pi_c)\qquad(N,k\ \text{固定}).
 \end{aligned}}\tag{810}
$$
第一项用 $g\le\pi_c(C(x))$，第二行因固定有限批同分量路径最终异时相遇。这里 $\gamma>0$ 可取小。

补充说明从 (530) 到熵的步骤。用 (771) 对 $X=2^N$，得普通样本的入口分布 $\sigma(b)=\Pr(\psi_\mu(x)=b)\le C/b$，极限为 $\nu(b)/d_0$。任取 $0<s<0.046$，由 (663) 有
$$
 \boxed{\displaystyle
 \sup_N\sum_b\sigma(b)^{1-s}
       +\sum_b(\nu(b)/d_0)^{1-s}<\infty,\qquad
 \mathbb E_c\sum_C\pi_c(C)^{1-s}+\sum_Cq_C^{1-s}\ll_s1.}\tag{811}
$$
分量是入口的函数，合并原子只减小这个幂和；再对条件分布用凹性。故 $\pi_c(C(x))<h$ 的对数损失的平均至多 $C_s h^{s/2}$。对 $q_C$ 同理。把 $-v\ln v$ 在 $[0,h]$ 上用 $-v\ln h$ 替换，所得 Lipschitz 常数 $\ll 1+|\ln h|$。用 (530) 及 $h=N^{-1}$ 即得 (810)。同样，对任意概率趋零的起点子事件，$-\ln\pi_c(C(x))$ 在其上的积分趋零。

## 2　入口时钟足够早时的上界

记 $\tau=\tau_\mu(x)$，$\psi=\psi_\mu(x)$。以下先给一个便于应用的充分条件。若有确定的 $l_N$ 满足
$$
 \Pr(|\tau-l_N|>D/4)=o(1/N),\quad D\to\infty,\qquad
             \Pr(\tau>t-h)\longrightarrow0\quad(h\ge0\text{ 固定}),
$$
则
$$
 \boxed{\displaystyle
 \mathbb E\big[1_{\{\tau\le t\}}\ln(1/g_{t,D}(x))\big]\to\mathbf H .}\tag{812}
$$
下界由 (810) 与 (811)。上界先固定 $R$，把不超过 $R$ 的入口按实际同分量合并，其他入口仍分别保留。这个分组只是用于证明，不是计算 $g$ 的输入。对有限批同分量入口 $b,b'$，选一次 $T^i b=T^{i'}b'$。有统一有限的 $h$ 包住所有 $i,i'$ 及其差的绝对值。

只看 $|\tau-l_N|\le D/4$ 的好样本。把 $\tau\le t-h$ 的按上面的分组，$t-h<\tau\le t$ 的按实际入口单列成另一批。前一批同组同前缀的任意 $x,u$ 都在 $g$ 中计到，因为 $T^t x$ 已过选定的相遇点，所需时差至多 $D/2+h\le D$。后一批同组也成立，直接在同一入口同步。将未分组的样本给一个特殊标签。好样本的早到部分对 $L$ 的贡献至多这个标签分布给定 $c$ 后的熵，再由凹性至多不分 $c$ 的熵。坏样本的贡献 $\le N\ln2\cdot o(1/N)$。

由 (771)、(811) 的入口尾，这个有限合并后的熵收敛到对 $\nu/d_0$ 做同样合并的熵。具体地先限制在一个有限入口集，用 $\Pr(\tau>t-h)\to0$ 处理单列与特殊标签，再用 $\sum_{b>R'}(C/b)^{1-s}\to0$ 去掉限制。最后令 $R\to\infty$，得到 $\mathbf H$。证明没有把条件于某个前缀后的入口分布单独当作均匀分布。

例如取 $\mu=1/128,\ t=D=512 N,\ l_N=64N$ 就覆盖全部入口。对更短的 $t$，(812) 只管早到部分，剩下的对数损失不能仅凭晚到的概率趋零就抛弃。
