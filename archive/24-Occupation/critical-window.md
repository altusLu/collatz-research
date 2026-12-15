# XXIV　T335　用正的几何权压住新出现一代的过冲

[总览](README.md) · [入口响应](critical-source.md) · [逐代上界](critical-deficit.md) · [有限核对](critical-test.md)

(856) 的误差绝对可和，并不自动给单个大 $h$ 上的任意负幂速率。若一个入口 $b$ 刚刚贡献，$k_b(0)$ 可包含 $g(b)\nu(b)$。要把此项吸收，可以让窗口中**更早的层**预留足够的权重。

取整数 $h$ 充分大，$k=\lfloor h^{1/4}\rfloor$，$m=h-k^3$。在 $m\le j\le h$ 取
$$
 r=1+k^{-2},\qquad
 \omega_j=\frac{r^{j-m}}{\sum_{i=m}^h r^{i-m}},\qquad
 \bar Y_h=\sum_{j=m}^h\omega_j Y_j,\qquad
 b_h=(d_0-\bar Y_h)_+,\qquad B(l)=\nu\{V>l\}.
$$
则有一致的双侧比较
$$
 \boxed{\displaystyle
 B(h)-C\eta(h)\le d_0-\bar Y_h\le B(m-k^2)+C\eta(h),
 \qquad \eta(h)=e^{-c\ln^2(2+h)} .}\tag{860}
$$
减小 $c$ 后，$\eta(k),\eta(k^2)$ 均可用右边速率控制。特别地，$z\le b_h+C\eta(h)$。这不是对单层 $Y_h$ 的同样断言。

## 1　逐入口的好处

由 (851) 可把 $Y_j$ 换成 $Z_j$，代价 $O(\eta(h))$。对 $v=V(b)\le m-k^2$，(856) 给整个窗口内 $k_b(j-v)=\nu(b)+O(\eta(k^2)/b)$。非负性并对这些 $b$ 求和，即得右侧。为证左侧，要求窗口内每个 $v\le h$ 的总贡献至多 $\nu(b)$ 加可控小误差。

先扔掉 $b>2^k$，由 (663)、(856) 其全部贡献 $\ll\sum_{b>2^k,\ b\in B}(1+\log_2 b)/b\ll e^{-c'k}$。以下只看 $b\le2^k$ 的单位，非单位贡献为零。有 $1/b\ll\nu(b)$，且 $g(b)\le k$。把所有 $j-v>k^2$ 的响应换成 $\nu(b)$，总误差 $\ll\eta(k^2)\nu(b)$。若 $v<m+k^2$，在窗口内 $0\le j-v\le k^2$ 的部分落在开头 $2k^2+1$ 层，权重之和 $\ll e^{-c'k}$，故至多再花 $O((k+1)e^{-c'k}\nu(b))$。

若 $m+k^2\le v\le h$，则 $v$ 以前缺少的质量至少为
$$
 \sum_{j=v-k^2}^{v-1}\omega_j\nu(b)
       \ge e^{-1}k^2\omega_v\nu(b).
$$
它高于 $v$ 起刚加入的各层可能的正误差，因为
$$
 \boxed{\displaystyle
 \sum_{j=v}^{\min(h,v+k^2)}\omega_j\big(k_b(j-v)-\nu(b)\big)_+
 \ \le C\omega_v\nu(b)
       \left(1+k+\sum_{l\ge1}\eta(l)\right)
 \ \le e^{-1}k^2\omega_v\nu(b).}\tag{861}
$$
这里 $\omega_j/\omega_v\le e$，末个不等式仅对充分大的 $k$ 断言。于是全窗口的和至多 $\nu\{V\le h\}+O(\eta(h))$。这给左侧，且没有要求入口出现时刻具有给定的分布。

## 2　回到原量，仅需短于任意正幂的代数

由 (758)，$s_j$ 与 $B(\lfloor(j+1)/\kappa\rfloor)$ 的差绝对可和。前 $\lceil\kappa h\rceil$ 项用总质量，以后用 (860) 与单调性。由 (681)–(683) 得
$$
 \boxed{\begin{aligned}
 h&=\left\lceil2^{(\log_2(n+2))^{2/3}}\right\rceil,\\
 \frac{\mathcal E_n(2^n)}n\ \le\ \frac{\mathcal E_n}n
 &\le b_h^2+\frac{C(1+h)}n+
      \min\left\{\frac{(n b_h+C)^2}{102225496\,n},\
                            Cn b_h^{21/10}\right\}.
 \end{aligned}}\tag{862}
$$
使用 $n^2\eta(h)=O(1)$。若不需要环长的幂次界，只用第一项即可。$h=n^{o(1)}$ 是**最大代数**的规模，逐个生成 $4h$ 步逆字仍可很贵。窗口的各个 $Y_j$ 只在到 1 的首次层求和，完全给定，没有外部密度输入。

由 (860)，$\bar Y_h\to d_0p$。若能证 $\limsup_h\bar Y_h\ge d_0$，则先得 $z=0$，从而可删除 (862) 的最后一项，再由首两项得到消失。不能因 $b_h\to0$ 的猜测就直接把 $n b_h^{21/10}$ 当作小量。该上极限的下界仍待证。
