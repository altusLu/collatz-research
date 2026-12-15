# XXIV　T324　原单尺度的三种贡献与一个固定常数判据

[总览](README.md) · [全部已到起点](anchor.md) · [两只时钟](clock-law.md) · [类内计数](entropy-delay.md) · [整数核对](entropy-data.md)

取 $k/N\to\theta<1$，$D=\lceil N^{3/5}\rceil$，$t=t_N(u)$，$u$ 是固定实数。令 $r=\theta/\beta$，$G$ 为标准正态变量，置
$$
 V=\Phi\left(\frac{u-\sqrt r\,G}{\sqrt{1-r}}\right).
$$
$V$ 描述类间的差别，$\mathbb E V=\Phi(u)$。由 (540)，$h_c$ 在均匀类中依分布趋于 $pV$（$H\le t+1$ 与 $H\le t$ 的平均差趋零）。则
$$
 \boxed{\begin{aligned}
 1-\mathbb E[pV\,1_{\{p+pV\ge1\}}]
      &\le\liminf_N B_{N,k}(t,D)\\
      &\le\limsup_N B_{N,k}(t,D)
            \le1-\mathbb E[pV\,1_{\{p+pV>1\}}] .
 \end{aligned}}\tag{833}
$$
当 $\theta>0$ 两端相等。$\theta=0$ 时只在 $p(1+\Phi(u))=1$ 的边界保留区别。

## 1　尚未在主环上的起点

非主分量的 $x$ 一定有 $g\le1-h_c$。对 $\tau>t$ 的点，$g_{t,D}(x)\to0$ 在这一事件上依概率成立。具体地，(814) 以及辅助二项的最大单点概率给
$\Pr(0<\tau-t\le N^{2/5})=o(1)$。其余迟到者由 (815) 可取 $\log_2 Z_t\gg N^{2/5}$，再用 (817) 后的同类上界 $g\le N^{C'}2^{-\min(M,\lfloor\log_2 Z_t\rfloor)}$，只删 $o(1)$ 总质量。因为 $p V<1$ 几乎处处，先用 $h_c\le1-\epsilon'$，再令 $\epsilon'\downarrow0$，故这批几乎全给出 $g\le1-h_c$。

对 $\tau\le t$ 却尚未进主环的主分量起点，其总体比例趋零。由 (824) 取 $C=C_1$，与 (541) 在 $t+1$ 比较。若 $H\le t+1$，则 $\tau\le H$，只可能在 $\tau=t+1$ 的窄窗内没有 $\tau\le t$。故两种累计概率的极限相同足够。综上，未进主环者除 $o(1)$ 质量外都被 $B$ 计入。

## 2　已经在主环上的起点

在这部分中有
$$
 \Pr(H(x')\le t+D-1\mid c)\le g_{t,D}(x)\le \pi_c(C_1).
$$
左端是因为在 $t+D-1,t+D$ 两个时刻能覆盖主环两个点。两个界在类的均值中都趋于 $p$，而右端由 (530) 依概率趋于 $p$，故这部分上的 $g$ 与 $p$ 之差依概率趋零。对于 $p+h_c$ 离 1 有固定距离的类，未被 $B$ 计入的已到份额于是由 $h_c 1_{\{p+h_c>1\}}$ 给出，平均误差趋零。夹住距离趋零的边界即得 (833)。注意此处不能把类内平均 $h_c$ 直接替成它的全体均值。

## 3　回到式 (221)

由 (833)，中心附近的每一个固定 $u$ 都有
$$
 \boxed{\begin{gathered}
 \liminf_N B_{N,k}(t_N(u),D)\ge1-\Phi(u)+\Phi(u)(1-p),\\
 [\text{式 (221) 消失}]
 \ \Longleftrightarrow\ 
 \liminf_N B_{N,k}(\lfloor\beta N\rfloor,D)\le1/2 .
 \end{gathered}}\tag{834}
$$
上行用 $\mathbb E V=\Phi(u)$。若 $p=1$，$V>0$ 几乎处处，(833) 两界相等且为 $1-\Phi(u)$。反之 $u=0$ 下只要下极限不超过 $1/2$ 就有 $p=1$。这个二值检验在中心有固定的 $1/2$ 迟到基线，与 (821) 对数检验的移动时间不同。**有限层已经小于 $1/2$ 不能代替下极限。**
