# XXIV　T376　所有倍增尺度合起来，尾数的选择只有次线性影响

[总览](README.md) · [完整周期](harmonic-bit.md) · [二进制字](dyadic-word.md) · [三进制消项](stopped.md) · [间距](density-rate.md)

令 $F_i(t)=2^{-t}\sum_{1\le x\le2^t}\sigma(T^i x)$，对 $t<0$ 取 0。按 1 周期叠加
$$
 W_i(u)=\sum_{l\in\mathbb Z}F_i(l+u),\qquad 0\le u<1 .
$$
因 $\sigma(T^i x)$ 是周期 $2^{i+1}$ 的零均值符号，$t>i+1$ 时 $|F_i(t)|\le2^{i+1-t}$。$W_i$ 逐个 $i$ 绝对收敛。记 $B_n$ 如 (966)。对任意 $\epsilon>0$，有
$$
 \boxed{\displaystyle
 \sup_u\left| W_{n-1}(u)-\frac{B_n}{\ln2}\right|
                      \ll_\epsilon n^{21/22+\epsilon}.}\tag{972}
$$
只要 $o(n)$ 时可不用 (527)。这项估计没有要求某个给定尺度的末位本身接近均匀。

## 1　递推误差在大尺度上一致可和

令 $\lambda=\log_2 3$，$D_i(t)=F_{i+1}(t)-\tfrac12(F_i(t-1)+F_i(t+\lambda-1))$。在 $X=2^t\ge1$ 上精确分出偶、奇原像，得到
$$
 D_i(t)=\frac1{3X}\sum_{y\le3X/2}
   (3\,1_{\{y\equiv2\bmod3\}}-1)\sigma(T^i y)+O(1/X).
$$
偶数端相同，奇数端最多差一个整点。由 (624) 证明中**截停前去掉入口限制**的同档三进制消项，对大档 $2^{m-1}<y\le2^m$ 的任意子区间，若 $i\ge\lfloor\sqrt m\rfloor$，则上式分子中的该段至多 $C2^m\exp(-c\ln^2(m+2))$。确实可先保留 $\lfloor\sqrt m\rfloor$ 步的末点，以后乘确定的符号。若 $i<\lfloor\sqrt m\rfloor$，直接用 $3\cdot2^{i+1}$ 的零均值完整周期。合并各档，得
$$
 \boxed{\begin{aligned}
 |D_i(t)|&\le C\exp(-c\ln^2(2+t)) \qquad (t\ge0),\\
 \operatorname{Var}_{[l,l+1)} D_i &\le C\qquad(l\ge-1).
 \end{aligned}}\tag{973}
$$
第二行是函数的总变差。每个 $F_i$ 在长 1 的区间上，连续衰减的总量有界，跳跃的绝对和至多相应倍增区间的总倒数和。$D_i(t)=0$ 对 $t<-1$ 成立。

在圆上记 $\mathcal A f(u)=(f(u)+f(u+\lambda))/2$，$G_i(u)=\sum_l D_i(l+u)$。精确递推给
$$
 W_{i+1}=\mathcal A W_i+G_i .
$$
不对 $G_i$ 的平均值作小量假设。它含入口以后的偏差。

## 2　一个有界变差函数的旋转平均

对有界变差的圆函数 $g$，记其均值为 $\bar g$。若 $p,q$ 互素，$|\lambda-p/q|\le q^{-2}$，则对 $j\ge1$
$$
 \boxed{\displaystyle
 \|\mathcal A^j g-\bar g\|_\infty
     \le C\,\operatorname{Var} g\left(\frac1q+\frac q{\sqrt j}\right).}\tag{974}
$$
在任意连续 $q$ 个整数上，$u+h\lambda$ 与逐点移动至多 $1/q$ 的等分网格对应。积分与网格平均相差至多 $\operatorname{Var} g/q$，移动所经区间最多固定重叠，故完整块误差 $O(\operatorname{Var} g/q)$。算 $\mathcal A^j$ 时，权重为 $2^{-j}\binom jh$，在 $[0,j]$ 外补零。按长 $q$ 的块用块平均权重代替，所付一次和至多 $q$ 乘该列的总变差，即 $O(q/\sqrt j)$，因为二项列单峰且最大项 $O(j^{-1/2})$。应用于 $g-\bar g$ 得 (974)。此二项列来自对算子幂的代数展开。

由鸽巢原理取 $1\le q\le J=\lfloor j^{5/11}\rfloor$，$\|q\lambda\|\le 1/J$，约分后仍可用相同要求。由 (527)，$q\gg J^{1/10}$，故括号 $\ll j^{-1/22}$。只用无理性时，固定任意越来越好的 $p/q$，先令 $j\to\infty$ 再送 $q\to\infty$ 即得 $o(1)$。

## 3　误差对时刻求和

对 $G_i$ 先截到 $-1\le l\le L$。按 (973)，圆上的总变差至多 $C(L+2)$，这里计入端点跳跃。截去部分的上确界范数 $\ll\exp(-c'\ln^2(L+2))$。$W_0$ 同样可截，其尾指数小。取 $L=\lceil(j+1)^\epsilon\rceil$，得到
$$
 \|\mathcal A^j G_i-\bar G_i\|_\infty
    \ll_\epsilon(j+1)^{-1/22+\epsilon}
$$
一致于 $i$，也适用于 $W_0$。在精确递推中展开到 $W_0$，逐项减去其平均，求和得 $O_\epsilon(n^{21/22+\epsilon})$。定性版本可先取固定的 $L$ 再令 $L\to\infty$。

最后对 $t$ 积分，按有限截断换序，得到
$$
 \bar W_{n-1}=\int_{\mathbb R}F_{n-1}(t)\,dt
     =\frac1{\ln2}\sum_{x\ge1}\frac{\sigma(T^{n-1}x)}x
     =\frac{B_n}{\ln2}+O(1).
$$
上限截在 $\log_2 X$ 时还要减去 $F_{n-1}(\log_2 X)/\ln2$，它对固定 $n$ 趋零。从 $2^n$ 以后的尾由周期和估计一致有界。以上证明 (972)。因为 $W_{n-1}(0)$ 对 $l\ge n$ 的每项都等于零，下一页只需处理 $n$ 个完全有限的二进制事件。
