# XXIV　T531　中心三进制符号和的极限正好是总损失的缺口

[总览](README.md) · [斜率中心行](middle-trits.md) · [正项损失](loss-limit.md) · [双符号上界](middle-bound.md) · [两种截距的比较](middle-compare.md)

令 $u_\infty(x)=\lim_{j\to\infty}e^{-\Delta_j(x)}$，取 (361) 的 $\mathcal L$。对每个入口 $b$，设 $l_i(b)=u_{i-1}(b)-u_i(b)\ge0$。沿 (1426) 的记号有
$$
 \boxed{\begin{aligned}
 W_n^0&=D_n^-+O(1/n),\\
 D_n^-&=\sum_b d_-(b)
   \left[u_\infty(b)+\sum_{i\ge1}l_i(b)
                    G\left(\frac{(s_i(b))_+}n\right)\right]
        \downarrow\sum_b d_-(b)u_\infty(b).
 \end{aligned}}\tag{1427}
$$
把 $u_j$ 写成 $u_\infty+\sum_{i>j}l_i$，代进 (1426)。非零的 $u_\infty$ 只能来自无重复的路，此时 (1413) 终端为 1。对固定 $i$，其余和只到 $j=i-1$，用 (1413) 的两步差，末端为 $G(s_i/n),G(s_{i+1}/n)$ 的平均。到 1 后所有 $s_j$ 只在 $s_H,s_H+1$ 间交替，之前用 (1397) 的线性界。所以 $s_i\ge -C\ln(2b)$ 对所有 $i$ 成立。换成正部并略去起端，总代价 $O((1+\ln(2b))/n)$ 对所有 $i$ 一致，包括空和。用 $\sum_i l_i\le1$ 及 (1355) 求和即得 (1427)。

## 1　把没有扣完的入口质量换回通常密度

对任意 $|f|\le1$ 和整数 $t\ge1$，有
$$
 \boxed{\displaystyle
 \left|\sum_{\tau'(x)\le t}\frac{f(x)}x
      -\sum_{x\le e^{d_0t}}\frac{f(x)}x\right|
           \ll \sqrt{1+t}.}\tag{1428}
$$
先证固定 $j$ 上 $\sum_{\tau'=j}(\ln x-d_0j)^2/x\ll1+j$。写
$\ln x=d_0j+\ln b-a s_j(x)-\Delta_j(x)$。入口档权 $h'_j(b)\ll1/b$，(667) 控制修正，(1355) 允许 $\ln^2 b$。至于 $s_j^2$，按 (899) 证明中入口行的卷积展开，初值及第 $i$ 层误差的绝对总量分别至多 $1/b$ 及 $C\eta(i)/b$，误差只在 $|s|\le i$，剩余二项核的二阶矩为 $j-i$。因此总计至多 $C(1+j)/b$，再对 $b$ 求和。这里用的是卷积以前的误差估计，直接在每一格的近似式上乘 $s^2$ 会多付费用。

两集合的对称差只涉及 $0\le j\le C t$，由 $\tau'(x)\le65536\log_2 x$。在 $|j-t|\le\sqrt t$ 上每层付常数。外面每个源都有 $|\ln x-d_0j|\ge d_0|t-j|$，每层代价至多 $C(1+j)/(j-t)^2$，求和得 (1428)。

取 $f=u_\infty$。由 $u_\infty(x)=e^{-\Delta_j(x)}u_\infty(b)$ 对 $\tau'=j,\psi'=b$ 成立，第 $j$ 个入口层的加权和趋于 $\sum_b d_-(b)u_\infty(b)$。确实先固定逆头部，取极限后把头部加长，用 (667) 的尾和 $C/b$ 支配即可。另一方面 $u_\infty=1-F_{\mathbb N}$，由 (362) 的通常均值及分部求和，(1428) 右边的截断和除 $t$ 趋于 $d_0-\mathcal L$。左边用层平均。于是
$$
 \boxed{\begin{aligned}
 \lim_n W_n^0&=d_0-\mathcal L
          =d_0\!\!\sum_{C\ {\rm 逃逸}}m_{C,-},\\
 e^{-0.147}z_{\rm esc}&\le d_0-\mathcal L\le z_{\rm esc},\\
 \liminf_n\mathcal E_n(2^n)/n=0
 &\quad\Longleftrightarrow\quad
      \liminf_n W_n^0\le0\quad\text{且}\quad\liminf_n R_n^0\le0 .
 \end{aligned}}\tag{1429}
$$
第二行直接用 (363)、(576)。第三行用 (1418)。这把先对每个整数目标取三进制极限、再在所有奇数目标上求正项和的缺口，变成单个周期上一列整数重数的模 4 符号和。若只证明首个下极限不正，仍允许额外环存在。

这里的极限权 $d_-(b)$ 不等于一般的 $1/b$。即使只看固定的低入口，撤掉前段修正也会改变 (1429) 的常数。
