# XXIV　T275　非主质量恰等于通过全部前缀的源的反向权重和

[总览](README.md) · [前缀条件](tilted.md) · [三进制系数](rate-profile.md) · [一致逆层误差](barrier-error.md) · [有限上界](tilted-bound.md)

取 $\mu=1/128$。以 [式 (672)](rate-profile.md) 的逆字记号
$A_i=3^{a_i}2^{-i},\ R_i=\sum_{j\le i,\ e_j=1}A_j/3$。逆字从目标向源读，与 [T274](tilted.md) 的前向字方向相反。对 $b>128$ 定义
$$
 \Phi_r(b)=\sum_{\substack{e\in\{0,1\}^r,\ b\equiv R_r\bmod3^{a_r}\\
                 A_i<2^{-i/128}\ (1\le i\le r)}}\frac{A_r}{b-R_r}
       =\sum_{\substack{T^r u=b\\ M_i(T^{r-i}u)<1\ (1\le i\le r)}}\frac1u .
$$
$\Phi_0(b)=1/b$。逆字的合法性只用一次三进制同余。最右侧每个实际正整数源只算一次。令 $D=1/[3(2^{1/128}-1)]<62$，则所有入选的 $R_i\le D$。写 $\varepsilon_r=\exp[-c\ln^2(r+2)]$，必要时减小正数 $c$。

## 1　分母的平移也能保留到极限

下列收敛对所有 $b>128$ 一致，不要求 $b\in B_\mu$ 或 $b\in J$。有
$$
 \boxed{\begin{aligned}
 \Phi(b)&=\lim_r\Phi_r(b),\qquad
 \sup_{b>128} b\big(|\Phi_{r+1}(b)-\Phi_r(b)|+
                         |\Phi_r(b)-\Phi(b)|\big)\ll\varepsilon_r,\\
 \frac{F_{\mu,r}(b)}b&\le\Phi_r(b)\le\frac{F_{\mu,r}(b)}{b-D},
 \qquad \frac{F_\mu(b)}b\le\Phi(b)\le\frac{F_\mu(b)}{b-D}.
 \end{aligned}}\tag{710}
$$
比较式逐字成立。收敛还需控制条件和，不能只用 $F_{\mu,r}$ 收敛夹出。下面给出 [式 (693)](barrier-error.md) 的乘子版本。

以 $n$ 为逆长度，$r=\lfloor\sqrt n\rfloor,\ i=n-r,\ k=\lfloor i/256\rfloor$。先固定近端 $i$ 位的奇输入数 $a$ 及斜率 $A=3^a2^{-i}$。全部允许的中间点 $z$ 满足
$$
 A<2^{-i/128},\qquad
 (b-D)/A\le z\le b/A,\qquad 1/z\le 2A/b.
$$
大 $n$ 时 $3^{r+1}<1/A$。暂时删去距离 $b$ 超过 $i$ 步的限制，长 $n+1,n$ 两层之差是这些 $z$ 上的 $(U^r\kappa)(z)$ 之和。对于 $T^r x=z$ 写 $z=\alpha x+R,\ 0\le R<3^r$，展开 $\kappa(x)=d(x)/(2x)+O(x^{-2})$ 如 (668)，可将该和换为 $\sum_z(\mathscr H_{r+1}(z)-\mathscr H_r(z))/z$，误差 $\ll2^{O(r)}A/b^2$。由 (666) 在包含全部 $z$ 的区间取绝对周期平均，该主和 $\ll b^{-1}\varepsilon_r$。

补回限制时，在逆向距 $b$ 为 $i+t$ 处**首次**违反的点记为 $u$，$1\le t\le r+1$。由于此处 $2^{(i+t)/128}A_{i+t}>1$ 且此前的乘子都小于 1（带同一倾斜），取比得 $u\in J_{i+t}$。尤其头 $k$ 位满足 (709) 的字数约束。按 $t$ 和从 $u$ 到 $z$ 的奇步数分组，$u$ 在单个长 $O(2^{O(r)}/A)$ 的区间内。每长 $2^k$ 的区间只有至多 $2^{0.954k}$ 个可用起点，故 $u$ 的个数至多 $O(2^{O(r)-0.046k}/A)$。每个 $u$ 至多有 $2^r$ 个待考虑的更早原像，每个原像的倒数至多 $2^{O(r)}A/b$。两层总误差可由 $b^{-1}2^{O(r)-0.046k}$ 控制。

按 $a$ 相加只付 $i+1$，可吸收到 $\varepsilon_n$，小时刻调常数，增量求尾再减小 $c$，即得 (710)。整个论证没有把允许的 $z$ 当作均匀余数。

## 2　截停分布的精确再分配

记 $\nu=w_{1/128}$ 为 (664) 的速率截停权。对每个 $b\in J$ 及每个非主不变集 $G\subset C_1^c$，有
$$
 \boxed{\begin{aligned}
 \Phi(b)&=\sum_{\substack{x\in B_\mu,\ \tau_J(x)<\infty\\
                          T^{\tau_J(x)}x=b}}\nu(x),\\
 d_0 d(G)&=\sum_{b\in J\cap G}\Phi(b),\qquad
 z=d_0(1-p)=\sum_{b\in J}\Phi(b).
 \end{aligned}}\tag{711}
$$
此处不变指 $T^{-1}G=G$。由 (708)，$\Phi_N(b)$ 恰是第 $N$ 步首次到 $J$ 并落在 $b$ 的源倒数和。因为 $J\subset B_\mu$，沿每条这样的路径，在不晚于第 $N$ 步有唯一的首次 $B_\mu$ 落点 $x$。余下的 $t=\tau_J(x)$ 步已由 $x$ 决定。反过来在这个 $x$ 前接任一第 $N-t$ 步首次到 $B_\mu$ 的路径，先前不可能经过 $J$。故上式第一行右端若限制 $t\le N$ 并换成 $h_{\mu,N-t}(x)$，就精确等于 $\Phi_N(b)$。由 (663)、(665)，可用 $C1_{B_\mu}(x)/x$ 控制求和，送 $N\to\infty$ 得第一行。再用 (708) 及 $\nu(G)=d_0d(G)$ 得第二行。没有给从不抵达 $J$ 的主分量分配正权。

## 3　三进制周期函数的相对误差

由 (673)、(710) 得 $\Phi(b)\asymp1/b$ 对所有单位 $b>128$ 一致成立，$3\mid b$ 时 $\Phi(b)=0$。由于 $J$ 中的实际点均大于 $2^{48}$，令 $Z_F=\sum_{b\in J} F_\mu(b)/b$，则
$$
 \boxed{\displaystyle
 Z_F\le z\le\frac{Z_F}{1-62\cdot 2^{-48}},\qquad
 0\le z-Z_F\le 62\cdot 2^{-48} z.}\tag{712}
$$
相对损失系数小于 $2.21\cdot10^{-13}$，这里用的是已核验的低区，而非对 $z$ 本身的数值估计。若只使用 128 的小核验，(711) 不变，(712) 可把 $2^{-48}$ 换成 $1/128$。对式 (221) 的严格归一化上界保留 $\Phi_r$，以免引入固定相对误差。
