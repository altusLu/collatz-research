# XXIV　T295　识别给定个数的临界返回只需一个固定长度的奇偶字

[总览](README.md) · [压缩时钟](critical-time.md) · [整数势差](critical-score.md) · [原量](tilted-bound.md)

记 $S_j=2a_j^+-j,\ g(x)=-\min_{j\ge0}S_j(x)$。任意起点的这个最小值都有限。事实上 (753) 的首次截停位置就达到最小值，之后若在 $\mathcal P$ 则所有前缀严格正，若到 1 则交替而不负。因此无须知道 $H(x)$ 便可计算 $g(x)$，且 $0\le g(x)\le\log_2 x$。

## 1　一个终端比较

若 $x\le2^s,\ l\ge0$ 为整数，取
$$
 M=8(s+l+2).
$$
则有
$$
 \boxed{\displaystyle
 1_{\{V(x)>l\}}=
 1_{\{\min(S_M(x),S_{M+1}(x))-\min_{0\le j\le M} S_j(x)>l\}} .}\tag{760}
$$
若 $H\le M$，则 $\min(S_M,S_{M+1})=S_H$，因为主环的高度只在 $S_H$ 与 $S_H+1$ 间交替。故 (757) 给出等式。若 $H>M$，在 $i=M,M+1$ 均有
$$
 S_i\ge (2/\lambda)\big((d-1/256)i-s-1\big)>l .
$$
这里用 $T^ix\ge1$、主分量到首次到 1 的损失小于 1 个二进制单位、非主分量每步小于 $1/256$。最后一步可用 $\lambda<1.585$。另一方面，若 $V\le l$，(757) 将给 $H\le\kappa l+(s+1)/d<M$，矛盾。于是两边全为 1。这个检验不需在每个临界步都重新扫描未来。

## 2　原量可用完全有限的推送

用 (665) 的 $h_{\mu,i}$，$\mu=1/128$，记
$$
 B_{s,i}(l)=\sum_{\substack{x\le2^s\\V(x)>l}} h_{\mu,i}(x).
$$
$x$ 的判断用 (760)。$h_{\mu,i}$ 只需倒推 $i$ 步，并逐源检查首次进入 $B_\mu$。有
$$
 \boxed{\displaystyle
 \sup_{l\ge0}|B_{s,i}(l)-B(l)|
     \le C\big(2^{-0.046s}+e^{-c\ln^2(i+2)}\big).}\tag{761}
$$
第一项用 (663)、(665) 的倒数尾，第二项用 (665) 的一致相对误差乘 $\sum_{x\in B_\mu}1/x$。和结果不依赖 $l$。

取 $s=\lceil(\log_2(n+2))^2\rceil,\ i=\lceil 2^{(\log_2(n+2))^{2/3}}\rceil$。对任意整数 $l\ge0$，令 $u=B_{s,i}(l)$。由 (759)，
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n
 \le u^2+\frac{C(1+l)}n+
 \min\left\{\frac{(nu+C)^2}{102225496n},\
                              Cn u^{21/10}\right\}.}\tag{762}
$$
误差被 $n^2$ 放大后仍可吸收。可取 $l=s$，此时 (760) 读 $16s+17$ 个奇偶位，起点只用 $s$ 位。这种写法有实际的跨界后段，不能套用 (737) 对相对短段的等权比较。也没有证明多项式运算时间。
