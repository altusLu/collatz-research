# XXIV　T321　用有上限的类内合流损失直接控制原平方和

[总览](README.md) · [合流份额](prefix-entropy.md) · [中心时刻](entropy-center.md) · [对照](entropy-control.md) · [未达上界](deficit-square.md)

本页构造完全有限的数 $A_{N,k}$。取 $1\le x\le2^N$ 等权，$0\le k\le(1-\epsilon)N$，$D=\lceil N^{3/5}\rceil$。可用比 (821) 更接近中心的时钟，例如
$$
 t=\left\lfloor\beta N+\sigma_0\sqrt{N\ln\ln(N+3)}\right\rfloor,\qquad
 T_0=\lceil\beta N+2D\rceil .
$$
一般可用 $t=t_N(u)$，$u\to\infty,\ u=O(\sqrt{\ln N})$。用 T315 的 $g_{t,D}$。另在每个类 $c$ 内，数在 $T_0$ 步内首次遇到不超过 85 的奇数恰为 53 和 85 的两个比例，记较小者为 $w_c$。二者是同一份轨道表的计数。令
$$
 A_{N,k}=2^{-N}\sum_{x\le2^N} a(x),\qquad
 a(x)=
 \begin{cases}
 \min\{1,(1-g_{t,D}(x))/w_{c(x)}\}& w_{c(x)}>0,\\
 1&w_{c(x)}=0 .
 \end{cases}
$$
这里特意保留没有足够代表的类。分母与 $g$ 都可用整数计算，$a(x)$ 为有理数。

## 1　每一类都给出一个上界

$53\to80\to40\to20\to10\to5$，$85\to128\to64\to32\to16$。5 与 16 合并于 8，之后三步到 1。在 $H(x)>t+3$ 时，$Y=T^t x$ 不能同时出现在任何一条经过 53 的路径和任何一条经过 85 的路径上。若出现，则这两条已合流的轨道只能共用从 8 开始的部分，否则 5 与 16 必有先后可达关系，而 $H(5)=H(16)=4$ 且两者不同。故 $1-g_{t,D}(x)\ge w_c$，得到
$$
 \boxed{\displaystyle
 1_{\{H(x)>t+3\}}\le a(x),\qquad
 s_{t+2}\le d_0(1+C\epsilon_X) A_{N,k}+C X^{-g},
 \quad X=2^N .}\tag{825}
$$
第二项用 (774) 的单侧比较。这一方向无需对坏类的占比作估计，也没用同前缀的乘积极限。若直接估计类平均 $1-g$，会在 $w_c$ 很小的类里失去这条统一上界。

## 2　两个具体样本规模

将 (825) 用于 (681)–(683)，前 $t+2$ 层用总质量，后面用 $s_i$ 单调，环项用 $z\le s_{t+2}$。取 $N=\lceil a\log_2(n+2)\rceil$，则
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le d_0^2(1+C\epsilon_X)A_{N,k}^2+
                   C n A_{N,k}^{21/10}+C n^{-\delta},\\
 (a,g,\delta)&=(9,0.0571,0.07919)\quad\text{或}\quad
                         (11,0.046,0.0626).
 \end{aligned}}\tag{826}
$$
这里 $s_i$ 与 $g$ 取同一组参数；(825) 中的两个见证与参数无关。$t=O(\ln n)$，$X\le2(n+2)^a$。在平方中交叉项用 $A_{N,k}\le1$，回访部分用 $(r+s)^{21/10}\ll r^{21/10}+s^{21/10}$。指数 $\delta=(21/10)ag-1$。无额外周期时整项 $C n A_{N,k}^{21/10}$ 可删，剩余误差可改为 $O(\ln(n+2)/n+X^{-g})$。这里的样本规模来自证明，不是为实际枚举效率优化的。

## 3　为何归一化不会引进永久的假阳性

存在 $c_0>0$ 使 $\Pr_c(w_c<c_0)\to0$。用 (555) 取 $R=85$。在参考样本 $Z_a$ 上尺度为 $h=N-k+(\log_2 3)a$，其中 $a$ 是前缀奇输入数。由 [T103](../23-Internal/blocks.md) 与 [首次小奇数的构造](../12-Diagnostics/inputs.md) 第 2 节，对 53、85 两个固定奇单位，每个都有固定正比例在 $\beta h+O(\sqrt h+1)$ 步以内首次落在该目标。加上前缀时间 $k$ 后，若 $|a-k/2|\le N^{0.55}$，则总时刻小于 $T_0$。这条前缀条件由完整字计数对几乎所有类成立。用 (555) 的平均总变差与马尔可夫不等式，即得断言。

若全部收敛，(541) 及 $u\to\infty$ 给 $\Pr(H>t)\to0$。若 $x,x'$ 都已在 $t$ 以前到过 1，则 $x'$ 在 $t$ 或 $t+1$ 必命中 $T^t x$。因此 $\mathbb E(1-g_{t,D})\le 2\Pr(H>t)\to0$。先删 $w_c<c_0$ 的类，再用 $1/c_0$ 控制余者，得 $A_{N,k}\to0$。反过来，只需 $A_{N,k}$ 沿一列趋零，(825) 就给 $z=0$。故
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]\quad\Longleftrightarrow\quad
                   \liminf_{N\to\infty}A_{N,k}=0 .}\tag{827}
$$
仍未证明右侧。由此推论对任何趋零子列有效，直接从 (826) 右边取极限则另需控制回访放大的速度。这个区别与 (778)、(780) 相同。
