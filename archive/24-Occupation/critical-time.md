# XXIV　T294　把压缩步数的未终止质量直接代回式 (221)

[总览](README.md) · [平衡段](critical-balance.md) · [整数映射](critical-map.md) · [原量分解](deficit-square.md) · [有限截断](critical-truncation.md)

记 $V(x)$ 为从 $\psi(x)$ 开始走到 1 所需的 $R$ 步数，终止步也计入，$\psi(x)=1$ 时取 0。无终止则取无穷。记
$$
 \lambda=\log_2 3,\qquad d=1-\lambda/2,\qquad
 \kappa=\frac{\lambda}{2-\lambda}=\frac{\ln3}{\ln(4/3)} .
$$
本页 $\kappa$ 是时间换算数，约为 $3.81884$，与原来的有符号核不同。

## 1　精确的时间比较

设 $H(x)<\infty$。令 $g(x)$ 为到 $\psi(x)$ 以前的单个负步数，即 (753) 的分段中未配给平衡字的折半次数。则
$$
 \boxed{\begin{aligned}
 0\le g(x)&\le\log_2 x,\qquad
  S_H(x)=V(x)-g(x),\qquad
  V(x)=S_H(x)-\min_{0\le i\le H} S_i(x),\\
 H(x)-\kappa V(x)
 &=\frac{\log_2 x-\tfrac{\lambda}{2}g(x)+\Delta_H(x)/\ln2}{d},\\
 \log_2 x&\le H(x)-\kappa V(x)\le(\log_2 x+1)/d .
 \end{aligned}}\tag{757}
$$
单个负步各折半一次，中间的平衡字从不增加数值，故 $2^{g(x)}\le x$。每个 $R$ 步是一个奇输入加一个平衡字，贡献净高度 1，途中始终高于该步的起始高度。故全程最低高度为 $-g(x)$。用 $T^H x=1$ 的实乘积恒等式及 $2a_H=H+V-g$ 得中行，再用 (399) 的 $\Delta_H<\ln 2$ 得上下界。

对非主分量，$H=V=\infty$，只解释两个时钟的未终止指示，不在 (757) 相减两个无穷。这里的时间偏差只随最初的 $x$ 增长，不对每个压缩步另计误差。

## 2　每个前缀只花线性步数

判定 $V(x)>l$ 只需 $O(l+1+\log_2 x)$ 次实际快捷步。先由 (753) 读到 $\psi(x)$，随后依次判定各段。为证明总成本，不对每次判断分别乘上当前位数。对已完整读完的 $l$ 个 $R$ 步，设实际共用 $j$ 步，起点 $b=\psi(x)$，末点 $y$。有
$$
 \log_2 y=\log_2 b-d j+(\lambda/2)l+\Delta_j(b)/\ln2 .
$$
只要未遇到 1，最后的修正对非主分量至多为 $j/256$，对主分量至多为 1。故 $j\le(\log_2 x+1+(\lambda/2)l)/(d-1/256)$。终止步也适用主分量估计。判定到达 $\mathcal P$ 时可能多读一个长度 $O(1+\log_2 y)$ 的窗口。沿同一条轨道保留读过的位，按部分和的首次回到原高度判定，可用栈配对每个 $+1$ 和后面最近的未配对 $-1$。所有窗口的右端点都不超过 $O(l+1+\log_2 x)$，因为各段起点位数至多为初始位数加此前步数。这里计快捷步，未将任意长整数运算视为常数位成本。

## 3　未终止指示给出非负且可和的时间误差

取 $\nu=w_{1/128}$，定义
$$
 B(l)=\sum_{V(x)>l}\nu(x),\qquad
 c_j=B(\lfloor(j+1)/\kappa\rfloor),\quad
 s_j=\sum_{H(x)>j+1}\nu(x).
$$
$B(l)$ 可按 $\psi$ 的像合并，以 $R$ 为唯一后续映射。由 (757)，有
$$
 \boxed{\displaystyle
 c_j\le s_j,\qquad \sum_{j\ge1}(s_j-c_j)<\infty,\qquad
 B(l)\downarrow z=d_0(1-p).}\tag{758}
$$
对每个有限 $V$ 的源，正差只会发生在 $\kappa V(x)\le j+1<H(x)$ 的窗口。其长度至多 $C(1+\log_2 x)$，乘 $\nu(x)$ 后可和，因 (663)、(665) 给幂次尾。对无穷 $V$ 的源两边同为 1。原量可用
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
   &\le C+\sum_{j=1}^n c_j^2+
         \min\left\{\frac{(\sum_{j=1}^n c_j+C)^2}{102225496},\
           C n^{-1/10}\left(1+\sum_{j=1}^n c_j\right)^{21/10}\right\},\\
 \mathcal E_n&\le C(1+l)+n B(l)^2+
         \min\left\{\frac{(nB(l)+C)^2}{102225496},\
                Cn^2 B(l)^{21/10}\right\}\qquad(l\ge0).
 \end{aligned}}\tag{759}
$$
由 (681)–(683) 及 (758) 得首行。次行对前 $O(1+l)$ 项用总质量，之后用单调性，环项用 $z\le B(l)$。无额外周期时两个最小值均可删。只需在这个完全确定的整数映射上证明 $B(l)$ 趋零，但还未证明。
