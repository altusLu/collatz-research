# XXIV　T530　只用一个三进制周期的整数重数，读出逃逸损失后的总质量

[总览](README.md) · [完整有符号和](middle-flow.md) · [余数重数](fibres.md) · [不减损失](loss-limit.md) · [极限辨认](middle-loss.md) · [余数对照](middle-carry.md)

写 $N=2n^2,\ k=n^2,\ X=2^N/3^k,\ q=3^k$。从 $1$ 到 $q$ 只取**一列** $m_{N,k}(y)$。定义
$$
 \boxed{\begin{aligned}
 W_n^0&=\frac1X\sum_{y=1}^{q} m_{N,k}(y)\frac{\omega(y)}y\\
 &=\sum_{\substack{1\le x\le2^N\\s_N(x)=0}}
                  \frac{\omega(T^N x)}x e^{-\Delta_N(x)}\\
 &=\sum_{\substack{x\ge1\\s_N(x)=0}}
                  \frac{\omega(T^N x)}x e^{-\Delta_N(x)}
       +O(n^{-1}).
 \end{aligned}}\tag{1424}
$$
对任意合格字，设实际截距 $\beta=C/2^N$。其模 $q$ 余数在 $[1,q]$ 的代表 $y$ 满足 $x=X(y-\beta)$ 为正整数，因为从正点逐步取合法前驱保持为正。又 $\beta\ge0$，故 $x\le2^N$，即本字的首个正代表。这给第二行，实际计算第一行时不必求 $\beta$。其余提升沿 $y+ql$ 求和，绝对误差每字至多 $1/(Xq)=2^{-N}$，理由同 (1409)。无穷和按起点递增。

## 1　未入门部分的斜率扣除也只有倒数阶

有
$$
 \boxed{\displaystyle
 \sum_{\substack{\tau'(x)\ge N\\s_N(x)=0}}
       \frac{1-e^{-\Delta_N(x)}}x\ll\frac1n.}\tag{1425}
$$
用 $1-e^{-\Delta_N}\le\sum_{i<N}1/(3T^i x)$。固定 $i=N-r$ 和 $y=T^i x$，由 (1109) 的速率，$y\ge2^{r/65536}$。前段必须在唯一的一格 $s_i=-s_r(y)$，因后段是 $y$ 的实际前向轨道。用 (922) 得
$$
 \sum_{r=1}^N\frac C{\sqrt{1+N-r}}\sum_{y\ge2^{r/65536}}\frac{M'(y)}y
     \ll\sum_{r=1}^N\frac{2^{-r/131072}}{\sqrt{1+N-r}}\ll n^{-1}.
$$
这里用 $M'\in\ell^2$。故 (1411) 仍适用，乘斜率后的未入门符号也只贡献 $O(1/n)$。

## 2　真入口及其后每一笔扣除

用 (1419) 的逆头部记号，取
$$
 \boxed{\begin{aligned}
 d_-(b)&=\lim_{l\to\infty}\sum_{|w|=l}\nu'_{b,w}e^{-\delta_l(w)}
           \asymp \nu'(b),\qquad u_j(b)=e^{-\Delta_j(b)},\\
 W_n^0&=\frac1n\sum_{b\in B'}d_-(b)
          \sum_{j\ge1}u_j(b)g(s_j(b)/n)\,\omega(T^j b)+O(n^{-1}).
 \end{aligned}}\tag{1426}
$$
对这里的 $d_-$ 也允许 $b$ 通向主环。极限的存在由相容性和有界单调性，双侧界用 (667)。更精确地，$\delta_l$ 只含首次到 $b$ 以前的修正，故由 (399) 有 $e^{-0.379}\nu'(b)\le d_-(b)\le\nu'(b)$，在无主环的分量上还可用 $e^{-0.147}$。

第二行按照 (1419) 对 $e^{-\delta_l}$ 展开逐位增量，在固定的 $b,j$ 上再乘 $u_j(b)\le1$。初值为 1，增量的绝对值同样至多 $C2^{-l/65536}/b$。小于 3 的末点因 $\omega=0$ 无贡献，其余格仍有 (1405) 的高斯界。(1425) 处理剩余部分，证毕。

(1424) 的斜率权会使每个固定周期反复损失质量。下一页给出它究竟丢掉什么，以及怎样和 (1421) 放在一起使用。
