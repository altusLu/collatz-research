# XXIV　T543　任取一段四分之三到一倍的起点，只查一次奇步总数

[总览](README.md) · [实修正的区间界](offset-law.md) · [累计区间](middle-count.md) · [固定目标 4](center-mass.md) · [上界](terminal-bound.md)

取正号，$\lambda=4/3,\ X_k=\lambda^k$，$k\ge4$，$1\le\theta\le\lambda$ 可以随 $k$ 变化。令 $I_{k,\theta}=[\theta X_k,\theta X_{k+1})$。分子没有末点条件，分母用比实际计数时间短的二项核。
$$
 \boxed{\begin{aligned}
 Z_k(\theta)&=\frac1{2p_{2k}(0)}
       \sum_{\substack{x\in I_{k,\theta}\\a_{4k}(x)=2k}}\frac1x,\\
 F_k^*&=\sum_{b\in B}\nu(b)
          \big(1-e^{-H(b)^2/(4\kappa^2 k)}\big)\downarrow z,\\
 \sup_{1\le\theta\le\lambda}
     |d_0-Z_k(\theta)-F_k^*|
      &\ll \frac1k+\sqrt{\frac{F_k^*-z}{k}} .
 \end{aligned}}\tag{1463}
$$
这里用 (903) 的 $\mu=1/128$ 入口。$X_k$ 是这批起点的尺度，实际迭代只为检验前 $4k$ 个输入中奇输入是否恰占一半。

## 1　实际检查一次，额外周期不会冒充主环

如果 $s_{4k}(x)=0$ 且 $T^{4k}x\ge3$，前面所有状态都至少为 3，每个奇步的修正至多 $\ln(10/9)$。于是
$x\ge 3(6/5)^{2k}>X_{k+2}$，不可能。故 $x$ 已经到 1 或 2，按完全交替的后续奇偶性，有
$$
 \boxed{\begin{aligned}
 x\in I_{k,\theta}:\quad a_{4k}(x)=2k
 &\quad\Longleftrightarrow\quad
 H(x)=2(k+l)+e,\quad s_{H(x)}(x)=-e\\
 &\hspace{28mm}\text{某个 }e\in\{0,1\},\quad -2\le l\le3,\\
 x&= 2^e X_{k+l}e^{-\Delta_{H(x)}(x)}
          \qquad\text{在上述事件内}.
 \end{aligned}}\tag{1464}
$$
确实若 $H(x)=4k+1$，最后由 2 折到 1 仍给 $s_H=-1$。由乘积式和 (399)，$0\le e\ln2+l\ln\lambda-\Delta_H<2\ln\lambda$ 迫使 $-2\le l\le3$，故其实 $H(x)\le2k+7\le4k$。反向再用主环交替。这也证明在同一区间中，将 $4k$ 换成任何更大的偶数，命中的起点集合逐个完全相同。

## 2　两个奇偶类各给一整份入口质量

固定 $b$ 且 $h=H(b)<\infty$，记 $s=s_h(b),\ \delta=\Delta_h(b)$。任意入口前段的修正 $v$ 与后段修正之和为 $v+\delta$，在 (399) 的范围中。对极限测度 $\Lambda_b$ 也有 $v+\delta\le0.379$ 几乎处处。因为实际首达 $b$ 以前不会到 1，整条拼接恰是首次到 1。固定 $e,l$，置
$$
 \boxed{\begin{aligned}
 J_{e,l}(b)&=\{v:\ \theta\le 2^e\lambda^l e^{-v-\delta}
                                                  <\lambda\theta\},\\
 \sum_{l=-2}^3\Lambda_b(J_{e,l}(b))&=\nu(b),\\
 2p_{2k}(0) Z_k(\theta)
      &=\sum_{b:\,h<\infty}\sum_{e=0}^1\sum_{l=-2}^3
          h_{2(k+l)+e-h,b}(-e-s;J_{e,l}(b)).
 \end{aligned}}\tag{1465}
$$
负的时间读为零。第二行是相邻实区间一开一闭的精确分割。没有要求 $v$ 均匀，也没有把它与前段奇步总数视为独立。第三行用 (1464) 并按首次入口时间分类。

## 3　同一精度对全部移动端点成立

先删去 $\ln b>d_0k/2$，用 (665) 及 (663) 后，即使除以 $p_{2k}(0)$ 也只费指数小量。其余项若非空，则 $t=2(k+l)+e-h\gg k$。由 $x\le 2^t b$ 及 $x\ge X_k$ 即得。若 $t$ 低于这个线性门槛，$h\gg k$，拟填的高斯项同样指数小。

对 $t\gg k$ 的项，先用 (1462) 换成 $\Lambda_b(J_{e,l})p_t(-s-e)$，再按 (905) 换时间和格高。这里 $s=h/\kappa+O(\ln(2b))$，两个时间和格高的额外平移都有常数界。除以 $p_{2k}(0)$ 后，所得主项为
$\Lambda_b(J_{e,l})\exp(-h^2/(4\kappa^2 k))$，误差至多
$$
 \frac{C}{b k}\big(1+\ln^2(2b)+(1+\ln(2b))\min(h,\sqrt k)\big).
$$
对 $3\mid b$ 的项直接用只有偶前驱的 $2^{-t}/b$。其余入口有 $1/b\ll \nu(b)$。按 (1465) 先合并两个奇偶类，误差再用 (905) 后的柯西估计，便得 (1463)。有无穷时钟的入口没有进入这项误差。

这个区间与 (902) 直接判定首次到达 4 的区间不同。这里所有 $l$ 在各自的实际格上分摊权重，两个入口时间的奇偶类合计恰为两份。
