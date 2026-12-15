# XXIV　T348　让相邻两个时间格的权重恰好相加为 1

[总览](README.md) · [单个高度](critical-ballot.md) · [临界入口](critical-gate.md) · [主环有限正和](critical-main.md) · [压缩后的平方和](critical-energy.md)

这次取一个**有理数**高度和有理分段线性权
$$
 X_n=(4/3)^{n^2},\qquad
 w(t)=\begin{cases}
 3(t-1)&1\le t\le4/3,\\
 4-9t/4&4/3<t\le16/9,\\
 0&\text{其他}.
 \end{cases}
$$
则 $w(t)+w(4t/3)=1$ 对 $1\le t\le4/3$ 成立，因而
$$
 \boxed{\displaystyle
 \sum_{j\in\mathbb Z}w((4/3)^j t)=1\quad(t>0),\qquad
 \int_0^\infty w(t)\frac{dt}t=\ln(4/3)=2d_0.}\tag{892}
$$
只在重合端点可能有三个候选，其中两个为零。取 $B^*,\tau^*,\psi^*,\nu^*,r^*$ 如 (886)–(887)。对 $l=0,1,\ldots$ 记
$$
 A_{n,l}(b)=n^2\!
     \sum_{\substack{x\in\mathcal P,\ \psi^*(x)=b\\r^*(x)=l}}
       \frac{w(x/X_n)}x,\qquad
 f(v)=\frac{v}{2\sqrt\pi}e^{-v^2/4}\quad(v\ge0).
$$
每个和只用 $X_n<x<16X_n/9$。对任一固定 $K<\infty$，有
$$
 \boxed{\begin{aligned}
 |A_{n,l}(b)-\nu^*(b) f(l/n)|&\le C_K/(bn)
                   &&(0\le l\le Kn,\ b\le e^n),\\
 \sup_{0\le l\le Kn}\sum_{b\in B^*}
             |A_{n,l}(b)-\nu^*(b) f(l/n)|&\le C_K/n .
 \end{aligned}}\tag{893}
$$
这里不需要 (527) 的两对数间距。改用单个硬区间，固定一个 $l$ 时会留下随时间格变动的相位。

## 1　固定入口与压缩步数时只有常数个时间格

先设 $b\le e^n$、$1\le l\le Kn$。若 $t=\tau^*(x)$，则 $r^*(x)=S_t(x)=l$，必有 $t\equiv l\bmod2$。令 $a=(\ln3)/2$。沿逆字读 $i$ 步并记其偏移为 $R_i$，令
$$
 u_t=d_0(t-2n^2)-a l+\ln b,\qquad
 \delta_i=\ln(b/(b-R_i)),\qquad \ln(x/X_n)=u_t-\delta_t .
$$
$\delta_0=0$。由 (886) 与 (667) 的证明，$A_i\le2^{-i/128}$ 且 $0\le\delta_i\le C/b$，$\delta_i-\delta_{i-1}\ll 2^{-i/128}/b$。这里 $A_i$ 表示单字斜率。对任意前缀都有 $w(e^{u_t-\delta_i})=0$ 除非 $0\le u_t\le 4d_0+C$。所以只须考虑 $O(1)$ 个 $t$，它们都在 $2n^2+O_K(n)$ 内。

把 (877) 应用于该 $t$ 和 $l$。由于 $g(b)=0$，核对中心项及相邻比可得
$$
 \boxed{\displaystyle
 n^2\,\frac{l}{t}p_t(l)
       =f(l/n)+O_K(1/n),\qquad t\equiv l\bmod2 .}\tag{894}
$$
确实 $p_t(l)=2(2\pi t)^{-1/2}\exp(-l^2/(2t))(1+O_K(t^{-1/2}))$，代入 $t=2n^2+O_K(n)$ 即得。这里的系数 2 来自奇偶格限制。$l=0$ 时若 $x\in\mathcal P$ 必须 $t=0$ 才会贡献，$b\le e^n$ 时对大 $n$ 不可能，且 $f(0)=0$。

## 2　不丢实偏移，按出现的每一位求差

对给定 $t$ 令 $W_i=w(e^{u_t-\delta_i})$。不把 $\delta_t$ 当成与计数无关的常数。取 $k=\lfloor n\rfloor$，有
$$
 W_t=W_0+\sum_{i=1}^k(W_i-W_{i-1})+O(2^{-k/128}/b),\qquad
 |W_i-W_{i-1}|\ll2^{-i/128}/b .
$$
因为 $v\mapsto w(e^v)$ 全局 Lipschitz。用 (877) 无头部版本有 $n^2 C_{t,l}(b)\ll_K1/b$，故末余项可忽略。应用 (877) 至每个 $i$ 位头部，计入 $n^2$ 及 (894)，把实际和替换为 $f(l/n)$ 乘对应 $\nu^*_{b,w}$ 的和。对 $W_0$ 付 $O_K(1/(bn))$。对各差项的总误差至多
$$
 \frac{C_K}{bn}\sum_{i\ge1}(1+i)2^{-i/128}.
$$
在 (877) 中对所有 $i$ 位头部取了绝对和，故这里没有 $2^i$ 的支出。直接固定一个长头部会多损失它的长度因子。

最后对 $t\equiv l\bmod2$ 求和。每个头部下确定的 $\delta_i$ 不依赖 $t$，将 $t$ 加 2 等于把正实变量乘 $4/3$。由 (892)，$W_0$ 的总系数恰为 1，每个 $W_i-W_{i-1}$ 的总系数都恰为零。无质量的头部可以不计。这样得到 (893) 第一行。消去的是**展开后的主系数**，不能把实际短字频数在不同 $t$ 上直接等同。

## 3　全部入口之和

对 $b>e^n$ 用 (887) 以及每个有贡献的 $t\le128\log_2(16X_n/9)=O(n^2)$。全部这样的 $A_{n,l}$ 合计至多 $C n^4\sum_{b>e^n,\ b\in B^*}1/b$，由 (663) 指数小。主项也同样可忽略。对 $b\le e^n$ 求和即得 (893)。该式让 $O(n)$ 个不同的压缩步数合计只付常数误差。
