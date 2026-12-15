# XXIV　T343　实际临界点首次到达指定入口的时间与高度联合主项

[总览](README.md) · [带界递推](critical-errors.md) · [一阶矩](critical-heat.md) · [对照层](critical-free.md) · [普通整数区间](critical-shell.md)

取 $\mu=1/128,\ B=B_\mu$，$b\in B$。记 $k$ 位逆字头部为 $w$，它是正向到达 $b$ 前**最后** $k$ 个奇偶位反读。先在到达 $b$ 的全部 $n$ 步首次入口源上定义
$$
 \nu_{b,w}=\lim_{n\to\infty}
    \sum_{\substack{\tau_\mu(x)=n,\ T^nx=b\\e_{1:k}=w}}\frac1x .
$$
此极限存在，$\sum_w\nu_{b,w}=\nu(b)$。令 $p_n(l)=2^{-n}\binom n{(n+l)/2}$，非法指标取零，令 $B_n(l)=(l/n)p_n(l)$ 对 $l\ge1$，其余为零。这里 $B_n$ 是反射计数函数。对 $x\in\mathcal P$ 再取 $S_n(x)=l$ 的质量
$$
 C_{n,l,w}(b)=\sum_{\substack{x\in\mathcal P,\ \tau_\mu(x)=n,\ T^n x=b\\
                         S_n(x)=l,\ e_{1:k}=w}}\frac1x .
$$
对 $0\le k\le n/8,\ l\ge1$，有对实际整数目标一致的估计
$$
 \boxed{\begin{aligned}
 \sum_w|C_{n,l,w}(b)-\nu_{b,w}B_n(l)|
          &\ll\frac{1+k+g(b)}{b\, n^{3/2}},\\
 \sum_{l\ge1}\sum_w|C_{n,l,w}(b)-\nu_{b,w}B_n(l)|
          &\ll\frac{(1+k+g(b))^2}{b\,n}.
 \end{aligned}}\tag{877}
$$
$B_n(l)$ 在 $l\asymp\sqrt n$ 的合法格上约为 $1/n$。实际目标的系数是 $\nu_{b,w}$，并非在临界点的任意后缀上使用公平位。

## 1　允许记录整个短头

在 (842) 的入口行把 $M$ 和误差再按 $w$ 切分。对 $j\ge m=2k$，构造 $r_{j,b}^L$ 时头部长度 $j-\lfloor\sqrt j\rfloor\ge k$。在 (845) 中已对实际中间点逐个取绝对值，每个点确定唯一头部，故
$$
 \sum_w\|r_{j,b,w}^L\|_1\ll\eta(j)/b
$$
对所有上界、一切整轴行都成立。小 $j$ 调常数。整轴总质量的极限给出 $\nu_{b,w}$，且其误差对这些头部取绝对和后仍至多 $C\eta(j)/b$。从 $m$ 层起解递推，$m$ 层初始向量的总质量 $\le C/b$，由 (665) 即得。$m=0$ 按原始定义。

## 2　首次上达的反射项

$l\le g(b)$ 时 $C=0$，只用 $B_n(l)\ll l n^{-3/2}$。其余情形如 (874)，从 $b$ 逆读须在末步首次上达 $l$。于是在上界 $L=l-1$ 取第 $n-1$ 层边界，添奇前驱。由 (845) 对距离零的列消项与提前入口的删项，取一半的总误差 $\ll\eta(n)/b$，可对全部 $w$ 求和。只须考虑 $l\le n$。

对 $s\ge1,u\ge0$，精确反射给
$$
 \boxed{\displaystyle
 \tfrac12(\mathsf P^{s-1}\delta_u)(0)
    =\tfrac12(p_{s-1}(u)-p_{s-1}(u+2))=B_s(u+1).}\tag{878}
$$
因此从第 $j$ 层距离 $u=l-1+t$ 传播至首次上达的系数是 $B_{n-j}(l+t)$。这里 $j=m$ 时用初始向量，$j>m$ 时用 $r_{j-1,b,w}^L$。$|t|\le j$，且 $t\equiv j\bmod2$。当 $j<l$ 时，行在此处还没有受到边界影响，向量恰是相应的整轴向量平移。用整轴向量的总和替代，目标系数正好是 $\nu_{b,w}B_n(l)$，包括延到无限层的整轴误差。

## 3　统一移位误差

由二项式相邻比及峰值有
$$
 p_s(v)\ll s^{-1/2} e^{-c v^2/s},\qquad
 \sup_v |B_s(v+2)-B_s(v)|\ll s^{-3/2},\qquad
 \sum_v |B_s(v+2)-B_s(v)|\ll s^{-1}.
$$
对 $v\ge0$ 用 $p_s(v+2)=p_s(v)(s-v)/(s+v+2)$，差至多 $C(1+v^2/s)p_s(v)/s$，边界单列即可。又有
$$
 B_n(l)=\sum_v p_j(v) B_{n-j}(l-v)
$$
在 $l>j$ 时成立，因为 $l-v>0$，按 $n$ 位中最后 $n-j$ 位的条件平均，其净和的均值为 $(n-j)l/n$。这只是对二项系数的组合恒等式。故对 $j\le n/2,\ l>j$，把 $B_{n-j}(l+t)$ 换成 $B_n(l)$ 的一致误差 $\ll j n^{-3/2}$，在 $l>j$ 上的绝对和 $\ll j/n$。步距是 2 而非 1。

若 $l\le j\le n/2$，两种向量不必相同，分别用 $B_{n-j}(l+t),B_n(l)\ll j n^{-3/2}$，再对至多 $j$ 个 $l$ 求和。对 $j>n/2$，用误差绝对和的快速衰减即可，带界行只需 $l\le n$。初始层代价分别是 $O((1+m)/(b n^{3/2}))$ 和 $O((1+m)^2/(bn))$。最后将 $l\le g(b)$ 所缺的主项也计入，得 (877)。

## 4　单时刻总量

有 $\sum_{l>0}B_n(l)=2^{-n}\binom{n-1}{\lfloor(n-1)/2\rfloor}=1/\sqrt{2\pi n}+O(n^{-3/2})$，在 (878) 按高度相加即得。故对 $|f|\le1$，
$$
 \boxed{\displaystyle
 \sum_{\substack{x\in\mathcal P\\\tau_\mu(x)=n}}
           \frac{f(\psi_\mu(x))}{x}
    =\frac{\nu(f)}{\sqrt{2\pi n}}+O(1/n).}\tag{879}
$$
用的是 $k=0$ 及 $\sum_{b\in B}(1+\log_2 b)^2/b<\infty$。各层质量的总和发散，这与固定速率入口的倒数尾可和并不冲突。
