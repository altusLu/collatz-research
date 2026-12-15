# XXIV　T319　同前缀合流对数在临界时间右侧的准确常数

[总览](README.md) · [有限量定义](prefix-entropy.md) · [迟到代价](entropy-binomial.md) · [中心时刻的筛选](entropy-center.md) · [常数的另一种算法](entropy-constant.md)

取 $0\le k\le(1-\epsilon)N$，$\epsilon>0$ 固定，$D=\lceil N^{3/5}\rceil$，令
$$
 t=t_N(u)=\lfloor\beta N+\sigma_0\sqrt N\,u\rfloor,\qquad
 1\ll u=u_N\to\infty,\quad u\le C\sqrt{\ln N}.
$$
在同一完整前缀内按 (810) 前的定义算 $L_{N,k}(t,D)$，即每个 $x$ 的可相遇份额先取负对数再平均。则
$$
 \boxed{\displaystyle
 L_{N,k}(t,D)=\mathbf H+o(1)
      +(1+o(1))\,\frac{d_0\sigma_0}{\sqrt{2\pi}}\,
                          \frac{\sqrt N e^{-u^2/2}}{u^2}.}\tag{820}
$$
由 (813) 可在 (812) 取 $l_N=\beta N$，由 (818) 对任意固定 $h$ 有 $\Pr(\tau>t-h)\to0$。因此早到部分趋于 $\mathbf H$。迟到部分由 (818)–(819) 给出。两种误差要分写，迟到主项发散时这里只给相对估计。时间差窗口也可取足够大的 $C'\sqrt{N\ln N}$，使 (813) 的窗外概率为 $o(1/N)$ 即可。若取 $u=0$，(818) 说明仅迟到部分就有 $\sqrt N$ 级的损失；整段对数此时并不趋于分量熵。

## 1　三种可区分的情形

令 $v_N=u^2-\ln N+2\ln\ln N$，$K=d_0\sigma_0/\sqrt{2\pi}=\ln(3)\sqrt\beta/(2\sqrt{2\pi})$，约为 $0.4810562392$。有
$$
 \boxed{\displaystyle
 \lim_{N\to\infty} L_{N,k}(t,D)
   =\begin{cases}
       \mathbf H &v_N\to+\infty,\\
       \mathbf H+K e^{-v/2}&v_N\to v\in\mathbb R,\\
       +\infty &v_N\to-\infty .
     \end{cases}}\tag{821}
$$
当 $v_N$ 有限时 $u^2/\ln N\to1$。两侧用 $\sqrt N e^{-u^2/2}/u^2=(\ln N/u^2)e^{-v_N/2}$ 即得。此处的 $\ln\ln N$ 修正不能省去。

## 2　只用整数迭代的判据

取 $u=\sqrt{\ln N}$，或取 $u=\sqrt{\ln N-2\ln\ln N}$。两种选择分别给
$$
 \boxed{\begin{aligned}
 [\text{式 (221) 消失}]
 &\ \Longleftrightarrow\
     \liminf_N L_{N,k}(t_N(\sqrt{\ln N}),D)=0\\
 &\ \Longleftrightarrow\
     \liminf_N L_{N,k}(t_N(\sqrt{\ln N-2\ln\ln N}),D)\le K .
 \end{aligned}}\tag{822}
$$
这是因为所有实际存在的分量都有正密度，$\mathbf H=0$ 等价于只存在 $C_1$。在第二种窗口中，即使所有正整数都到 1，仍会有正的常数 $K$。它来自未降到低区的样本，不是额外周期的证据。相反，若有固定小分量 $C\ne C_1$，两种极限都至少再增加 $q_C\ln(1/q_C)$。由 (803) 还可把第二种极限写成
$$
 K+\frac{K_*-\lim_{Y\to\infty}(\mathcal H(Y)-d_0\ln Y)}{d_0}.
$$
因而高区首次到达权重的算术常数，与单个真实完整前缀实验中可观察的偏差直接相连。尚未证明该偏差消失。
