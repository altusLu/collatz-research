# XXIV　T378　长零串只需读临界位置旁的一段

[总览](README.md) · [普通最高位](dyadic-word.md) · [尺度递推](dyadic-phase.md) · [上界](harmonic-bit.md)

沿用 (975)，$d=1-\log_2(3)/2$。取整数 $1\le m\le n$，读第 $n$ 位，平均的各行只取
$$
 \mathcal I_{n,m}=\{l\in\mathbb Z:\ d(n-m)\le l<d(n-1)\},\qquad
 J_{n,m}=\sum_{l\in\mathcal I_{n,m}}D_{n,n-l}.
$$
$m$ 大时有 $dm+O(1)$ 行，每行从 $0,\ldots,2^l-1$ 读一次同刻的奇偶性。则
$$
 \boxed{\displaystyle
 J_{n,m}=\frac{B_m}{\ln2}+O_\epsilon\big(\sqrt n+m^{21/22+\epsilon}\big).}\tag{978}
$$
特别地，对任意 $m=m(n)\le n$，若 $m/\sqrt n\to\infty$，则
$$
 \boxed{\begin{aligned}
 \frac{\xi z}{d_0}
 &\le\liminf_n\frac{J_{n,m}}{\#\mathcal I_{n,m}}
 \le\limsup_n\frac{J_{n,m}}{\#\mathcal I_{n,m}}\le\frac z{d_0},\\
 [\text{式 (221) 消失}]&\quad\Longleftrightarrow\quad
          \liminf_n J_{n,m}/m\le0 .
 \end{aligned}}\tag{979}
$$
可选 $m=\lceil\sqrt n\ln\ln(n+10)\rceil$，小 $n$ 时截到 $n$。这些行在原表中占比趋零，仍能检出每个固定的非主分量。式 (954) 只看临界边缘的一行。这里用一段来换取与 $z$ 成正比的下界，并把系数提高到任意可用的 $\xi$，见 (966)。

## 1　把整段向第 $m$ 位平移

令 $r=n-m,\ L=\lceil dr\rceil$，先读全部 $l\ge L$ 的 $F_{n-1}(l)$。在 (973) 的定义中把递推展开 $r$ 次。记 $X_h=-h+\lambda\sum_{j\le h}b_j$ 为递推系数产生的位移，则 $\mathbb E X_h=-dh$，$\mathbb E|X_h+dh|\ll\sqrt h$。有精确分解
$$
 \sum_{l\ge L}F_{n-1}(l)
  =\mathbb E\sum_{l\ge L}F_{m-1}(l+X_r)
      +\sum_{h=0}^{r-1}\mathbb E\sum_{l\ge L}D_{n-2-h}(l+X_h).
$$
右侧单下标的 $D_i(t)$ 是 (973) 的误差，双下标的 $D_{n,k}$ 是 (975) 的实际计数。未对原字给定前段后再引入新位。

对固定 $X_r$，第一项与 $W_{m-1}(X_r\bmod1)$ 的差至多 $1+|L+X_r|$，因负参数的 $F$ 恒零。故其平均为 $B_m/\ln2+O_\epsilon(1+\sqrt r+m^{21/22+\epsilon})$，用 (972)。

## 2　只在截线附近付扩散误差

$D_i$ 在任意平移的整数格上绝对和一致有界。若 $L+X_h\ge d(r-h)/2$，由 (973) 内和至多 $C(1+r-h)^{-2}$。其余情形概率至多 $C\exp(-c(r-h)^2/(1+r))$。按 $h$ 求和，第二项至多 $C(1+\sqrt r)$。最后用 (977) 去掉 $l\ge d(n-1)$，将每行端点从 $(0,2^l]$ 改为 $[0,2^l)$，合付 $O(\sqrt n)$。这给出 (978)。除以 $dm+O(1)$，用 (966) 即得 (979)。

## 3　直接给原量一个有限上界

写 $D=(J_{n,m})_+$，取 $0<\epsilon<1/22$，令
$$
 A=\frac{\ln2}{\xi}D+C_\epsilon(\sqrt n+m^{21/22+\epsilon}).
$$
由 (966)、(978)，$m z\le U_m^*\le A$，每个 $j\ge m$ 的 $s_j\le A/m$。于是
$$
 \boxed{\displaystyle
 \mathcal E_n\le C+d_0 A+(n-m)(A/m)^2
       +\min\left\{\frac{(nA/m+C)^2}{102225496},\
                   Cn^2(A/m)^{21/10}\right\}.}\tag{980}
$$
前 $m$ 步用 $\sum s_j^2\le d_0 U_m^*$，其后逐项用 $s_m^2$，回访用 (681)–(683)。不依赖速率的等价性用 (979)，不能在 (980) 中把未知的 $A/m=o(1)$ 与任意正幂相乘后仍按小量处理。
