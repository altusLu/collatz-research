# XXIII　T101　从本原频率到总指数与偏移的联合混合

[导航](README.md) · [本原频率](fourier.md) · [下界 J](blocks.md) · [原 Q 的口径](../13-Branching/transfer.md)

沿用 T100 的 $D_n,B_n$，$\mu_n=\mathcal L(D_n,B_n\bmod3^n)$。$\mathcal S_m$ 保留第一坐标与第二坐标低 $m$ 位，把其余三进制位均匀补齐。以总质量绝对值之和为范数，最大距离为 2。结论为
$$
 \boxed{\|\mu_n-\mathcal S_m\mu_n\|_1\le C e^{-c\ln^2(m+1)}}
 \qquad(1\le m\le n).\tag{241}
$$
这包含 Q 的每个固定负幂版本。沿用 [Tao 第 6 节](https://arxiv.org/html/1909.03562)的停时与平方和思路和[联合混合稿](https://rstation.ai/problems/collatz/papers/5)的双坐标。这里只平滑最高一位再逐位相加。越过停线时允许同余碰撞，直接给出重数。

## 1　两个初等计数事实

几何和分布写作 $\pi_k(d)=2^{-d}\binom{d-1}{k-1}$，$d\ge k\ge1$，范围外为零，$\pi_0$ 为 0 处点质量。则
$$
 \sup_d\pi_k(d)\ll k^{-1/2},\qquad
 \inf_{|d-2k|\le C_0\sqrt k}\pi_k(d)\gg_{C_0} k^{-1/2}\quad(k\text{ 充分大}).\tag{242}
$$
前者由前 $d-1$ 次投币中恰有 $k-1$ 个 1 的概率乘 $1/2$ 得出。中间二项系数两侧 $O_{C_0}(\sqrt d)$ 格内的系数与中间项之比介于正常数和 1 之间，把相邻比相乘，用 $\sum_{j\le A\sqrt d}O((j+1)/d)=O_A(1)$ 即得。中间项归一化后上界由这些项求和得到，下界由方差 $d/4$ 和切比雪夫不等式得到。

固定长度 $k$ 和总和 $l$，各字的整数
$$
 U=2^l B_k=\sum_{v=1}^k3^{v-1}2^{l-D_v}
$$
两两不同。末项为 $3^{k-1}$。减去后其余和的 2 进赋值恰为 $e_k$，除去 $2^{e_k}$ 即得前段的同型整数。递归到长度 1，用剩余总和确定首字母。故在 $0\le B_k\le H$ 内，每个模 $3^v$ 类至多容纳 $1+H2^l/3^v$ 个字。这里不要求 $v=k$。

## 2　只比较相邻层

写 $\lambda=\log_2 3$。用前缀停时 $k=\min\{i:D_i\ge\lambda n\}$，以 $L=\eta\ln^2(n+1)$ 作余量，$\eta>0$ 稍后取小。保留
$$
 k\le0.9n,\qquad l=D_k\le\lambda n+L,\qquad B_k\le n2^L .\tag{243}
$$
这三项在停下时都能检查，故不约束余字。所删概率为 $O(e^{-c_\eta\ln^2(n+1)})$。确实，几何数的矩母函数为 $e^t/(2-e^t)$，其对数为 $2t+O(t^2)$，故 $D_{\lfloor0.9n\rfloor}<\lambda n$ 概率指数小。越界太多要求前 $n$ 个指数中有一个超过 $L$。若 $D_i\ge\lambda i-L$ 对 $1\le i\le k$ 都成立，则 $B_k\le n2^L$。反例概率至多 $\sum_{i\ge1} e^{-tL}(\mathbb E e^{t(\lambda-e_1)})^i=O(e^{-tL})$，取小的固定 $t>0$。这里没有把整个无限序列的好事件加入所保留的前缀。

按 $(k,l)$ 分组，令 $h$ 为组内 $B_k\bmod 3^n$ 的未归一化质量，每个字权重 $2^{-l}$。由重数界
$$
 3^n\sum_x h(x)^2\le3^n\max h\le 3^n2^{-l}+n2^L\le1+n2^L.\tag{244}
$$
在本组内再固定总指数 $s$，最终余数质量记为 $g_s$。由
$B_n=B_k+3^k2^{-l}B'_{n-k}$ 和后段独立性，对每个 $3\nmid\xi$，
$$
 |\widehat g_s(\xi)|
 =|\widehat h(\xi)|\,
 \left|\mathbb E\,1_{\{D'_{n-k}=s-l\}} e_{3^{n-k}}(\xi2^{-l}B'_{n-k})\right|
 \le C |\widehat h(\xi)| e^{-c_2\ln^2(n+1)} .\tag{245}
$$
最后一步用 [T100](fourier.md) 和 $n-k\ge n/10$，$c_2$ 与 $\eta$ 无关。频率乘以模 3 幂的单位仍为本原频率。

变换取未归一化和 $\widehat f(\xi)=\sum_x f(x)e_{3^n}(\xi x)$。按等比级数求和，$\sum_\xi |\widehat f(\xi)|^2=3^n\sum_x |f(x)|^2$，$\mathcal S_{n-1}$ 恰删去本原频率。由柯西不等式，$\|g_s-\mathcal S_{n-1}g_s\|_1$ 至多是 (245) 左侧平方和的平方根，因而至多
$C(1+n2^L)^{1/2} e^{-c_2\ln^2(n+1)}$。取 $\eta\ln 2<c_2$。$D_n>4n$ 的质量指数小，其余 $(k,l,s)$ 至多 $O(n^3)$ 组。所有删去的质量至多按两倍计入误差。得
$$
 \|\mu_n-\mathcal S_{n-1}\mu_n\|_1\le C e^{-c_3\ln^2(n+1)}.
$$
$n$ 有界时调常数。直接把 (235) 对全部频率求和会付出指数损失，(244) 消除了这笔损失。

## 3　恢复全部尺度

$\mu_n$ 投影到模 $3^r$ 是 $\mu_r$ 第一坐标加独立 $D'_{n-r}$ 的分布。独立卷积不增 $\ell^1$，再均匀提升到模 $3^n$ 保持范数。因此
$$
 \|\mu_n-\mathcal S_m\mu_n\|_1
 \le\sum_{r=m+1}^n\|\mu_r-\mathcal S_{r-1}\mu_r\|_1
 \le C'e^{-c_4\ln^2(m+1)} .
$$
最后留一半指数作可求和因子。这就证明 (241)。它控制按总指数质量加权的偏差，并未声称对任意罕见条件切片都有小误差。

**回接。** [T20](../13-Branching/transfer.md) 使用 $O(\sqrt k)$ 的重加权，(242) 的二项式论证也给该处中心系数下界。[T78 式 (168)](../21-Clock/renewal.md) 每个奇步数的乘子至多 1。两处均能直接应用 (241)，均保留 $D_s$ 小于可用位数的字。
