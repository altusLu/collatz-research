# XXIV　T283　对门槛斜率匹配的偏置几何字保留本原频率消项

[总览](README.md) · [原本原频率证明](../23-Internal/fourier.md) · [保留前缀约束](ballot-wall.md) · [实际代表](ballot-residue.md)

本页把 [T100](../23-Internal/fourier.md) 中的配对估计放到另一组**枚举权**下。设 $\lambda=\log_2 3$，固定 $1/2<\rho<1/\lambda$，$\epsilon_0=1-\rho\lambda>0$。应用时取 $\rho=127/(128\lambda)$，正好对应 (716) 的正向直线。以下常数可依赖这个固定余量，不允许直接取端点 $\rho=1/\lambda$。

## 1　允许多读一些三进制位，也允许提早结束消项

令 $e_i$ 为独立几何字母，$\Pr(e_i=d)=\rho(1-\rho)^{d-1}$，$D_j=\sum_{i\le j}e_i$，$R=\sum_{i=1}^a3^{i-1}2^{-D_i}$。对 $3\nmid\xi$ 先考虑模 $3^{a+h}$，$h\ge0$。把相邻两字母配对。记
$$
 m_0=\lfloor a/2\rfloor,\quad b_i=e_{2i-1}+e_{2i},\quad
 S_i=\sum_{j\le i}b_j,\quad N_i=3^{a+h-2i},\qquad
 u_i=[\xi 2^{-S_i-2}]_{N_i}
$$
其中方括号取居中代表。置 $\epsilon=2^{-10},\ \delta=1-\cos(\pi\epsilon)>0$。若 $h,r\le a^{2/3}$，则
$$
 \boxed{\displaystyle
 \mathbb E\prod_{i=0}^{m_0-r-1}
  (1-\delta\,1_{\{|u_i|>\epsilon N_i\}}1_{\{b_{i+1}=3\}})
 \ll_\rho e^{-c_\rho\ln^2(a+2)} .}\tag{731}
$$
给定全部 $b_i$，对内拆法等权且分对独立。$b_{i+1}=3$ 的两种拆法对 $\exp(2\pi i(\xi R\bmod3^{a+h})/3^{a+h})$ 的相位差为 $u_i/N_i$ 整周。故 (731) 可以在条件化固定总时间、固定最后 $r$ 对及末尾单个字母时作为**未归一化**上界使用。下一页会检查全程前缀限制具体删掉了哪些拆法。

## 2　为什么要留正余量

在任意位置，剩余 $m$ 对，现有 $N=3^{2m+\sigma+h}$，$\sigma=a\bmod2$。若当前位置 $|u|\le\epsilon N$，令 $u=2^d v$，$v$ 为有符号奇数。则
$$
 d\le 2\lambda m+\lambda(h+1),\qquad |v|/N\le \epsilon 2^{-d}.
$$
从当前位置重新编号，取 $\tau=\min\{t:S_t>d\}$，$y=S_\tau-d$。有 $\tau=1+\lfloor{\rm Bin}(d,\rho)/2\rfloor$ 的分布，因为在 $d$ 位内读到的 1 决定已完成的对数。故
$$
 \sup_t\Pr(\tau=t)\ll_\rho (d+1)^{-1/2},\qquad
 \Pr(|\tau-\rho d/2|>\sqrt d\ln d)\ll_\rho e^{-c\ln^2 d}
$$
对大 $d$ 成立。点质量可按 (242) 比较二项式峰值附近 $\sqrt d$ 项，尾界由单个中心化位的矩母函数在零处为 $1+O(v^2)$ 后取 $v$ 为小常数乘 $\ln d/\sqrt d$ 得到。$y$ 只需再等一或两个 1，具有指数尾。$\tau$ 之后整对仍按原权枚举。

取 $m>C_\rho(1+h+r)$，常数充分大。若 $d>\sqrt m$，令 $K=\lfloor(\log_2 d)/4\rfloor,\ P=\lfloor K/16\rfloor$。在 $|\tau-\rho d/2|\le\sqrt d\ln d$ 上，对 $t=\tau+j,\ 0\le j\le P$，有
$$
 \boxed{\displaystyle t\le(1-\epsilon_0/2)m,\qquad
 |v|/(N/9^t)\le\epsilon 2^{-\epsilon_0 d+O(\sqrt d\ln d)}.}\tag{732}
$$
这由 $\lambda\rho=1-\epsilon_0$ 直接代入得到。令 $C_\rho$ 再大一些保证剩余对数至少 $r$。这两处就是改变几何权后需要重新证明的地方。

## 3　越界后的一小段与统一截断

以当前位置为起点，$s=S_t-d$。由 $N/9^t$ 为奇数，新的居中代表 $u'$ 满足
$$
 2^s u'=v+k N/9^t,\qquad
 k\equiv -v N^{-1}9^t\pmod{2^s}.
$$
这与 (237) 完全同形。对 $d>\sqrt m$，舍去 $y>K/4$ 或随后 $P$ 对总和超过 $3K/4$ 的情形，概率 $O(e^{-cK})$，因为一对的期望 $2/\rho<4$ 且有指数矩。固定其余合格的 $y$ 和未来 $P$ 对，$s_j=y+\sum_{i\le j} b'_i\le K$。由 (732)，若
$\|9^j\omega_\tau/2^{s_j}\|_{\mathbb R/\mathbb Z}\ge1/4$，其中 $\omega_t=-vN^{-1}9^t\bmod2^K$，则在 $\tau+j$ 处有 $|u'|>\epsilon N/9^{\tau+j}$。

按 (240)，在长度 $O(\sqrt d\ln d)$ 的候选 $\tau$ 窗口上，任何非负乘积的期望可由 $\omega$ 在一个完整奇数模 8 类上的平均乘 $O_\rho(\ln d)$ 控制。这里用 $9$ 的周期 $2^{K-3}$ 及 $\sup_t\Pr(\tau=t,y=y_0)\ll_\rho1/\sqrt d$。固定 $y$ 后，逐次从 $s_{j-1}$ 位揭示到 $s_j$ 位，$j\ge2$，每次增加至少两位。条件于旧位，至少一半满足上述距离检验。故再对未来字枚举后，乘积平均至多
$(1-\delta\Pr(b=3)/2)^{P-2}$，其中 $\Pr(b=3)=2\rho^2(1-\rho)>0$。在求未来平均时先把已得的非负上界放宽到全部未来，$y$ 的选择至多 $K$ 个。综上这一小段连同尾部的上界为 $O_\rho(d^{-c_1})$，另有超出时间窗口的 $O_\rho(e^{-c\ln^2 d})$。

若 $d\le\sqrt m$，取 $\tau\le d/(2\lambda)+1,\ y\le4$，该事件有一致正概率，因 $\rho/2<1/(2\lambda)$，小 $d$ 可指定连续各对均为 4。此时 $|v|/(N/9^\tau)\le9\epsilon$ 且 $k$ 为奇数，下一位置达到距离检验。再取独立的下一对总和为 3 即得固定收缩。若本来就有 $|u|>\epsilon N$，只需一对。

最后按剩余对数归纳，令 $M=C_\rho(1+h+r)$，使用上界
$$
 \exp\{-\gamma[\ln^2(m+1)-\ln^2(M+1)]\}.
$$
$m\le M$ 时该数至少 1。短段至多花 $\sqrt m+2$ 对，前后上界之比趋 1，故固定收缩足够。长段按 $\tau+P$ 停，正常分支的归纳代价至多 $O_\rho(m^{2\gamma\ln(2/\epsilon_0)})$，可由 $d^{-c_1}\le m^{-c_1/2}$ 吸收。异常时间窗口不继续归纳，直接付 $O_\rho(e^{-c'\ln^2 m})$。先选充分小的 $\gamma$，再增加 $C_\rho$ 覆盖小例外。起始 $M=O_\rho(1+a^{2/3})$，故得 (731)。
