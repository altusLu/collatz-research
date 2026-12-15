# XXIV　T117　临界高度的真实整数源与高斯时间权重

[本轮总览](README.md) · [T112 的向量尾界](vector.md) · [临界平方和](critical.md) · [式 (167)](../21-Clock/renewal.md)

取自然对数单位，令
$$
 h=\ln3,\quad a_+=\ln2,\quad d_0=\ln2-h/2,\qquad
 \sigma=h/2,\quad
 \phi_\sigma(t)=\frac{1}{\sigma\sqrt{2\pi}}e^{-t^2/(2\sigma^2)}.
$$
本页 $a$ 为固定实数。令 $u_n=d_0n+a\sqrt n+O(1)$，$X=e^{u_n}$，使用下列有限整数源
$$
 \mu_u(x)=e^{-u}1_{\{1\le x\le e^u\}},\qquad
 \nu_X(x)=\frac1h\int_{\ln X}^{\ln X+h}\mu_u(x)\,du
 =\frac1h\left(\frac1{\max(X,x)}-\frac1{3X}\right)_+ .
 \tag{289}
$$
$\mu_u$ 的质量与 1 相差至多 $e^{-u}$。$\nu_X$ 支持在 $[1,3X]$，质量 $1+O(1/X)$。若除以实际总质量，以下极限不变。$X$ 可取 $2^{\lfloor(d_0n+a\sqrt n)/\ln2\rfloor}$。

令 $U$ 沿 $T$ 推送，$\kappa=Uv-v,\ v(x)=1/x$。本页证明在**全体正整数**的普通 $\ell^2$ 范数上
$$
 \boxed{\displaystyle
 \left\|U^n\nu_X-
     \sum_{j=0}^{n-1}\frac{\phi_\sigma(a+d_0j/\sqrt n)}{\sqrt n}\,U^j\kappa
 \right\|_2\ll_a\frac{(n^{1/10}+\ln^2 n)\ln n}{\sqrt n}
 =o(n^{-1/4}).}\tag{290}
$$
常数还可依赖 $u_n$ 中的有界余项上限。这里 $j$ 是下降后的剩余步数。覆盖整整 $\ln3$ 的高度宽度使每个固定时刻只需计一个格点。

## 1　单步替换与累积误差

只在辅助比较中用独立的 $Z_i$，各以一半概率取 $\ln2$ 或 $\ln2-\ln3$。令 $S_0=0$，$S_i=\sum_{t=1}^i Z_t$，则 $\mathbb EZ_i=d_0$，标准差为 $\sigma$。在 $u$ 足够大时对任意 $k\ge1$ 有
$$
 \left\|U^k\mu_u-\mathbb E U^{k-1}\mu_{u-Z_1}\right\|_2
 \ll e^{-c\ln^2 u}.\tag{291}
$$
事实上，当 $k-1\ge l=\lfloor u/(4\ln2)\rfloor$ 时用 [式 (167)](../21-Clock/renewal.md) 与 [式 (241)](../23-Internal/mixing.md)，丢掉奇步数坐标，再前移 $k-1-l$ 步。总变差控制 $\ell^2$，取整引起的总质量误差为 $O(e^{-u})$，速率的核对见 [T105](../23-Internal/descent.md)。若 $k-1<l$，直接用 $\|U^j f\|_2\le2^{j/2}\|f\|_2$ 和 $\|\mu_u\|_2\le e^{-u/2}$，两项都指数小。短段情形只给平方范数估计，不能说真实整数的第一位与后面独立。

取 $L=n^{1/10}$，$u>L$，在 $\tau=\min\{k:S_k\ge u-L\}$ 停止。每次对**已含全部剩余步数**的向量使用 (291)，故先前的误差不再乘 $2^{k/2}$。对任意区间 $I\subseteq(L,\infty)$ 积分，到 $m\le n$ 为止，误差的范数至多
$$
 C\sum_{i<m}\int_I\mathbb E[1_{\{\tau>i\}}e^{-c\ln^2(u-S_i)}]\,du
 \le Cn\int_L^\infty e^{-c\ln^2 t}\,dt\ll n e^{-c'\ln^2 L}.
$$
尚未停止部分为 $\mathbb E[1_{\{\tau>m\}}\mu_{u-S_m}]$，积分后范数不超过 $\int_L^\infty e^{-t/2}dt$。两项之和记为 $\varepsilon_n$，比任意固定的 $n$ 负幂小。积分允许无界 $I$，因为 $\ell^2$ 范数可积。

## 2　反读首次越界

在 $\tau=k$ 处令 $s=L+S_k-u$。则 $0\le s<\ln2$，之前未到门槛恰要求 $S_k-S_{k-i}>s$ 对 $1\le i\le k$ 成立。反读前 $k$ 个独立辅助增量，$S_k$ 本身不变。因此以 $O_{\ell^2}(\varepsilon_n)$ 的向量误差有
$$
 \begin{aligned}
 \int_I U^m\mu_u\,du
 &=\sum_{k=1}^m U^{m-k}\int_0^{\ln2}\!\mu_{L-s}
       \Pr\{\min_{1\le i\le k} S_i>s,\ L+S_k-s\in I\}\,ds
       +O_{\ell^2}(\varepsilon_n).
 \end{aligned}\tag{292}
$$
端点的选择不改变积分。对辅助和有 $\Pr(|S_i-d_0i|\ge t)\le2e^{-2t^2/(ih^2)}$，因为中心化增量的指数矩为 $\cosh(zh/2)\le e^{z^2 h^2/8}$，再优化指数参数。

定义
$$
 b(s)=\Pr\{\inf_{i\ge1}S_i>s\},\qquad
 \rho_L=\int_0^{\ln2} b(s)\mu_{L-s}\,ds .
$$
几乎必然 $S_i\to\infty$，且把无限条件截为 $i\le k$ 的误差一致为 $O(e^{-ck})$。还可核对 $\int_0^{\ln2} b(s)ds=d_0$。令 $M_k=\max_{0\le j\le k} S_j$，有限条件的积分经反读等于 $\mathbb E(M_k-M_{k-1})$，而 $\mathbb E(M_k-S_k)\le\sum_{j\ge1}\mathbb E(-S_j)_+<\infty$。求平均即得。

先取 $I=(L,\infty)$。这时 $S_k>s$ 已由最小值条件保证。$\int_I\mu_u\,du=1/\max(e^L,x)$ 与 $v$ 的 $\ell^1$ 差为 $O(1+L)$。将有限条件换成 $b(s)$ 花费 $O(1)$，因为 $\|\mu_{L-s}\|_1\le1$。故对 $K_m=\sum_{j<m}U^j$，
$$
 \sup_{1\le m\le n}\|K_m(\rho_L-\kappa)\|_2\ll 1+L,
 \tag{293}
$$
这里用 $P_m=v+K_m\kappa$ 以及 $\|v\|_2<\infty$。这一步给出终端入点向量与原问题有符号核的联系。

## 3　窄区间只取一个格点

取 $m=n$，$I=[u_n,u_n+h)$。在 (292) 记 $k=n-j$。若 $j>\sqrt n\ln n$，则 $u_n-L+s-d_0 k\ge c j$ 对大 $n$ 成立，上述偏差界使所有这些项的总质量及相应高斯尾部均为 $O_a(n e^{-c'\ln^2 n})$。

其余 $j$ 上，$[u_n-L+s,u_n-L+s+h)$ 恰含 $k\ln2+h\mathbb Z$ 中一个点 $z$。对任何 $r\ge1$、$z'\in r\ln2+h\mathbb Z$，
$$
 \Pr(S_r=z')=\frac{h}{\sqrt r}\,
        \phi_\sigma((z'-d_0r)/\sqrt r)+O(r^{-3/2}).
$$
可直接用二项展开的傅里叶反演证明。在 $[-\pi,\pi]$ 积分
$e^{-it(z'-d_0r)/h}\cos^r(t/2)/(2\pi)$。原点附近把余弦幂换成 $e^{-rt^2/8}$，绝对误差至多 $Cr t^4e^{-c rt^2}$，其积分为 $O(r^{-3/2})$。其余区间与补全高斯积分的尾部都指数小。相位模为 1，故误差对格点一致。

只保留前 $l=\lceil\ln^2 n\rceil$ 个最小值条件，损失 $O(e^{-cl})$。给定前 $l$ 个增量，用上式计算 $S_{k-l}=z-S_l$ 的剩余独立部分。这里 $z-S_l$ 属于正确格子，且
$$
 \frac{z-S_l-d_0(k-l)}{\sqrt{k-l}}
 =a+\frac{d_0j}{\sqrt n}+O_a((L+\ln^2 n)/\sqrt n).
$$
由高斯密度及其导数有界，(292) 中的概率等于
$$
 b(s)\,\frac{h}{\sqrt n}\phi_\sigma(a+d_0j/\sqrt n)
      +O_a((L+\ln^2 n)/n).
$$
在 $\sqrt n\ln n+1$ 个时刻上相加，除以 $h$，即得到 (290) 中先写 $\rho_L$ 的版本。最后令 $f_{n,j}=\phi_\sigma(a+d_0j/\sqrt n)/\sqrt n$，则
$|f_{n,n-1}|+\sum_{j<n-1}|f_{n,j+1}-f_{n,j}|\ll_a n^{-1/2}$。对 (293) 分部求和，将 $\rho_L$ 换成 $\kappa$ 只再付 $O_a((1+L)/\sqrt n)$，证毕。

此处的高斯来自比较过程的首次越界时刻。真实整数进入低区以后，无论还有多少步，始终用 $U^j$ 沿其真实路径前移。
