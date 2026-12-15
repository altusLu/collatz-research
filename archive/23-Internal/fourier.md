# XXIII　T100　保留总指数的本原频率衰减

[本轮导航](README.md) · [从频率到 Q](mixing.md) · [有限复算](checks/audit.py)

取独立正整数 $e_i$，$\Pr(e_i=a)=2^{-a}$，写 $D_i=\sum_{v=1}^i e_v$，
$B_n=\sum_{i=1}^n3^{i-1}2^{-D_i}$。视需要以有理数或模 $3^n$ 的余数使用它。记 $e_M(x)=\exp(2\pi i (x\bmod M)/M)$，分母须与 $M$ 互素。以下所有常数均可取为绝对常数。

**来源与改动。** 配对和小相位区域来自 [Tao 第 7 节](https://arxiv.org/html/1909.03562)，保留任意总指数权重可参看[联合混合稿第 5 稿 v3](https://rstation.ai/problems/collatz/papers/5)。下面直接在每一对之前检查假设该对总和为 3 时的相位。长段结束后，在一小段模 2 幂的完整乘法轨道上作上界。下文给出全部估计，不调用外部更新过程、混合或局部极限定理。

## 1　每一对之前可以检查什么

对 $3\nmid \xi$ 和任意复函数 $|w|\le1$，有
$$
 \left|\mathbb E\,w(D_n)e_{3^n}(\xi B_n)\right|
 \le C\exp[-c\ln^2(n+1)].\tag{235}
$$

把头 $2\lfloor n/2\rfloor$ 个指数分成相邻的对。每对总和 $b$ 的概率为 $(b-1)2^{-b}$，$b\ge2$，均值 4，各对总和独立。先给定全部总和及末尾可能的单个指数，$w$ 已固定。各对内部的拆法独立，下一对的起始指数和不受当前拆法影响。

已用 $j$ 对，已除 2 的总次数为 $l$，余 $m=\lfloor n/2\rfloor-j$ 对。置
$$
 N_j=3^{n-2j},\qquad u(j,l)=\text{模 }N_j\text{ 的居中代表元 }[\xi 2^{-l-2}],\qquad
 \epsilon=2^{-10}.
$$
当 $b=3$ 时，两种拆法等可能，第二项相同，第一项之差给相位差 $u(j,l)/N_j$（以整周为单位）。称 $|u|>\epsilon N_j$ 为白点，否则称黑点。白点且 $b=3$ 时平均因子的绝对值至多 $\cos(\pi\epsilon)=1-\rho<1$。其他因子粗取 1。因此 (235) 左侧至多是从 $(0,0)$ 出发以下乘积的期望
$$
 \prod_{i=0}^{m-1}\left(1-\rho\,1_{\{(j+i,l+S_i)\ {\rm 白}\}}1_{\{b_{i+1}=3\}}\right),
 \qquad S_i=\sum_{v=1}^i b_v,\quad S_0=0 .\tag{236}
$$
这里以及下文，任意起点 $(j,l)$ 的未来 $b_v$ 都按原律抽取。白点可在抽取该步 $b$ **之前**判定。

## 2　黑点的越界时间

设起点黑，$u=u(j,l)=2^d a$，$a$ 为有符号奇数。因 $3\nmid \xi$，$u\ne0$。写 $\lambda_2=\log_2 9<3.2$，则
$$
 d\le\log_2(\epsilon N_j)\le\lambda_2 m,\qquad
 |a|/N_j\le\epsilon 2^{-d}.
$$
以 $H=l+d$ 为界，令 $\tau=\min\{t:S_t>d\}$，$y=S_\tau-d$。只要尚有可用对数，在越界后的第 $p$ 个位置，令 $t=\tau+p,\ s=S_t-d$，居中代表元记作 $u'$。有精确关系
$$
 2^s u'=a+kN_{j+t},\qquad
 k\equiv -aN_j^{-1}9^{t}\pmod{2^s} .\tag{237}
$$
这是把 $2^d$ 在奇模数中约掉，再在模 $2^s$ 中约掉 $N_{j+t}$。后续位置用同一个 $a$，不要求沿途全黑。

下列三个估计均只涉及辅助几何字。
* $\tau\le\lfloor d/2\rfloor+1$。将每个几何数实现为等概率独立位等到下一个 1 的长度，便有 $\tau=1+\lfloor Z_d/2\rfloor$，$Z_d\sim {\rm Bin}(d,1/2)$。故 $\sup_t\Pr(\tau=t)\ll(d+1)^{-1/2}$，且 $\Pr(|\tau-d/4|>\sqrt d\ln d)\ll e^{-c\ln^2d}$（大 $d$）。点质量界可由二项式中项与两侧 $\lfloor\sqrt d\rfloor$ 项比值有界得到。尾界由 $\cosh(v/2)^d\le e^{dv^2/8}$ 优化得到。
* 给定前 $d$ 个位，$y$ 还需等待一个或两个 1，故 $\Pr(y>Y)\le(1+Y)2^{-Y}$（整数 $Y\ge1$）。$\tau$ 是按对的停时。对每一可能的停时前缀求和可见，在 $(\tau,y)$ 之后的整对独立，仍服从原律。
* 存在 $c_0>0$，从任一黑点起，在有足够多可用对时，越界位置为白点的概率至少 $c_0$。具体地取 $\tau\le d/\lambda_2+1,\ y\le4$，由前两项及 $1/4<1/\lambda_2$，大 $d$ 时该事件有一致正概率。有限个较小 $d$ 可令所需各对均为 4。此时 $|a|/N_{j+\tau}\le9\epsilon$，(237) 的 $k$ 为奇数，故 $|u'|/N_{j+\tau}\ge(1-9\epsilon)/16>\epsilon$。在下一对独立取得 $b=3$ 的概率为 $1/4$。

因此 $d\le\sqrt m$ 且 $m$ 充分大时，只用头 $\lfloor\sqrt m\rfloor+2$ 对，(236) 这段的期望已至多 $1-c_0\rho/4$。白点起步只花一对即可得到同类结论。

## 3　长段后用模 2 幂计数

现在 $d>\sqrt m$，$m$ 大。令
$$
 K=\lfloor(\log_2 d)/4\rfloor,\quad P=\lfloor K/16\rfloor,\quad
 I=\{t\in\mathbb N: |t-d/4|\le\sqrt d\ln d\}.
$$
记 $W$ 为从位置 $\tau$ 开始的 $P$ 个因子之积，越出可用范围时暂取 1。我们证明
$$
 \Pr(\tau+P>0.9m)\le C e^{-c\ln^2 m},\qquad
 \mathbb E[1_{\{\tau\in I\}}W]\le C d^{-c_1}\quad(c_1>0).\tag{238}
$$
第一式由 $d\le\lambda_2 m$ 得到，$\tau\in I$ 时 $\tau+P\le0.9m$。可舍去 $y>K/4$ 及随后 $P$ 对的和超过 $3K/4$ 两个例外，概率为 $O(e^{-cK})$。后一项由 $\mathbb E e^{v b}=(e^v/(2-e^v))^2$ 在零附近的对数为 $4v+O(v^2)$，取小的固定 $v>0$ 得出。

固定 $1\le y\le K/4$ 和这 $P$ 对的合格未来值 $b'_1,\ldots,b'_P$，令
$s_p=y+\sum_{i\le p}b'_i$。对 $t\in I$ 作为候选越界时刻，设
$$
 \omega_t=-aN_j^{-1}9^t\bmod2^K.
$$
对 $0\le p<P$，$1\le s_p\le K$。一致地有 $|a|/N_{j+t+p}\le\epsilon 2^{-d}9^{t+p}=o(1)$，因为 $\lambda_2/4<1$。于是 (237) 表明
$$
 \left\|9^p\omega_t/2^{s_p}\right\|_{\mathbb R/\mathbb Z}\ge1/4
 \quad\Longrightarrow\quad (j+t+p,H+s_p)\ {\rm 白}.\tag{239}
$$
用 (239) 左边替换白点条件只会增大乘积，所得上界记为 $V(\omega_t)$。

**候选时刻的计数。** $v_2(9^{2^v}-1)=3+v$，从 9 开始反复平方、每步第二因子恰含一个 2 即得。因此在模 $2^K$ 下每个周期长度 $L=2^{K-3}$，$\omega_t$ 恰遍历一个奇数模 8 类。设 $\Omega$ 在该类上均匀。对固定 $y$ 和上述未来值，由非负性及点质量界，
$$
 \sum_{t\in I}\Pr(\tau=t,S_\tau=d+y)V(\omega_t)
 \le {C\over\sqrt d}(|I|+L)\,\mathbb E_\Omega V(\Omega)
 \le C\ln d\,\mathbb E_\Omega V(\Omega).\tag{240}
$$
没有把真实越界时刻的余数宣称为均匀。即使越界高度与时刻相关，此不等式仍成立。

**逐位揭示。** 在这个用于比较的完整模 8 类内，头三位固定。第 $p\ge2$ 个检验前已知至多低 $s_{p-1}$ 位，且 $s_{p-1}\ge3$。再揭示到 $s_p$ 位，因 $s_p-s_{p-1}\ge2$ 且 $9^p$ 为奇数，新值除以 $2^{s_p}$ 模 1 是至少四个等距点的均匀平移，至少一半满足 (239)。按条件期望逐次迭代，
$$
 \mathbb E_\Omega V(\Omega)
 \le(1-\rho/2)^{\#\{2\le p<P:b'_{p+1}=3\}}.
$$
再对未来值求期望，去掉和的上限只增大右边，得 $(1-\rho/8)^{P-2}$。对 $y$ 至多求和 $K$ 次，(240) 损失的 $O(K\ln d)$ 可被指数衰减吸收。这证明 (238) 的第二式。此处独立性只用于越界后未读的几何字。辅助均匀类的作用是计数。

## 4　对剩余对数归纳

对任意可用起点证明 (236) 的期望至多 $C_* f(m)$，其中 $f(m)=\exp[-\gamma\ln^2(m+1)]$。先定足够小的 $\gamma>0$，再令 $C_*\ge1$ 覆盖所有小 $m$。

白点和 $d\le\sqrt m$ 的情形用第 2 节。至多花 $h=\lfloor\sqrt m\rfloor+2$ 对，$f(m-h)/f(m)\to1$，固定收缩足以封闭归纳。若 $d>\sqrt m$，在 $\tau\in I$ 上到 $\tau+P$ 停，余下至少 $0.1m$ 对。之前不在 $W$ 内的因子全用 1 作界。由 (238) 及 $\Pr(\tau\notin I)$ 的界，期望至多
$$
 C e^{-c'\ln^2 m}+C_* C m^{-c_1/2} f(\lfloor m/10\rfloor).
$$
选 $\gamma<c'$ 且 $2\gamma\ln 10<c_1/2$，两项之和对充分大 $m$ 至多 $C_* f(m)$。用的是按对停时后的独立性，$\{\tau\in I\}$ 在停时处可知。取 $j=l=0$ 并调整常数得 (235)。
