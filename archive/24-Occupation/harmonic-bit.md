# XXIV　T374　用一个完整周期的最后一位给式 (221) 上界

[总览](README.md) · [余数表](harmonic-residues.md) · [等权版本](phase-odd.md) · [逐层平方](deficit-square.md) · [逆字代表](harmonic-word.md)

令 $n\ge1$，$\sigma(y)=2\,1_{\{y\ {\rm 奇}\}}-1$，取
$$
 B_n=\sum_{x=1}^{2^n}\frac{\sigma(T^{n-1}x)}x,\qquad
 U_n^*=\sum_{j=1}^n s_j,\quad s_j=\nu\{H>j+1\},\quad z=\nu\{H=\infty\}.
$$
$x=1,\ldots,2^n$ 的前 $n$ 个输入奇偶字恰好各出现一次，读的正是该字最后一位。等权时和恒等于零，这里给每个字的权为它的最小正整数代表的倒数。与 (954) 比较，权重改变后，无须走过完整字的边界。

## 1　入口以前的符号只留下常数

令 $\xi=2\ln2/\ln(10/3)-1>0$，也可使用 (764) 的 $\xi_{2^{48}}$。则
$$
 \boxed{\begin{aligned}
 B_n&=\sum_b\nu(b)\sum_{j=1}^n\sigma(T^j b)+O(1),\\
 \xi U_n^*-C&\le B_n\le U_n^*+C,\qquad
 \xi z\le\liminf_n B_n/n\le\limsup_n B_n/n\le z .
 \end{aligned}}\tag{966}
$$
对 $n-1$ 用 (963) 的 $Q=2$ 及奇偶差，补上区间 $(2^{n-1},2^n]$ 的总倒数和及单个时间项，误差有界。由 (24)，每一段 $\sigma$ 和 $\omega$ 的和只差首尾两符号之半。用 (765) 得次行。若取较小的初等 $\xi$，则到 1 以前所有奇输入至少为 3，故对 $u\le H(b)$ 有
$$
 1\le T^u b\le b(10/3)^{(u+\sum_{0\le j<u}\sigma(T^j b))/2}2^{-u}.
$$
取对数，进入 1 后的严格交替只付常数，再对 $b$ 用 $\sum\nu(b)\ln(2b)<\infty$。上界来自每个未到 1 的符号至多为 1。因 $s_j\downarrow z$，得到极限比较。

## 2　把一个数代回未删回访的原量

记 $D=(B_n)_+$，$\ell_*=102225496$，$d_0=\ln(4/3)/2$。有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+\frac{d_0}{\xi}D+
       \min\left\{\frac{(D/\xi+C)^2}{\ell_*},\
                        C n^{-1/10}(1+D)^{21/10}\right\},\\
 [\text{式 (221) 消失}]&\quad\Longleftrightarrow\quad
    \liminf_n B_n/n\le0\quad\Longleftrightarrow\quad B_n=o(n).
 \end{aligned}}\tag{967}
$$
由 (681)–(683) 证明中 $\sum s_j^2\le d_0 U_n^*$ 以及 $nz\le U_n^*$，再用 (966)。不调用低区大规模核验或 (527) 时，保留第一种周期项并将 $\ell_*$ 换成 1。若 $\liminf B_n/n\le0$，先有 $z=0$，由 T110 排除非主分量，故没有周期项。反向由 T110 和 (966)。没有将 $o(n)$ 直接代入平方后宣称除以 $n$ 趋零。

## 3　斜率损失还可精确写出

置 $a=\ln3/2,\ \kappa=a/d_0$，引入一个只对奇末点 $y\ge3$ 计入的修正
$$
 f(y)=\frac1a1_{\{y\ {\rm 奇},\ y\ge3\}}\ln(1+1/(3y)),\qquad
 B_n^+=B_n+\sum_{x\le2^n}\frac{f(T^{n-1}x)}x .
$$
这里上标 $+$ 指加修正，不表示正部。写 $u_b=\min(n,H(b))$，则
$$
 \boxed{\displaystyle
 B_n^+=\frac1\kappa U_n^*
       +\frac1a\sum_b\nu(b)\ln(T^{u_b} b)+O(1).}\tag{968}
$$
确实 $f\in\ell^2$，对它用 (664) 和柯西不等式。删去 $x>2^n$ 的影响有界，因为每个末点至多有 $2^{n-1}$ 个原像，所删质量表二范数平方至多 $2^{n-1}\sum_{x>2^n}x^{-2}$。与 (966) 合并，将 $j=1,\ldots,n$ 移为 $0,\ldots,n-1$。在 $0\le j<u_b$ 时，实际乘积公式给出
$$
 \sum_{j<u_b}(\sigma+f)(T^j b)
 =u_b/\kappa+(\ln T^{u_b} b-\ln b)/a .
$$
余下段只交替，$u_b$ 与 $\sum_{j=1}^n1_{\{H(b)>j+1\}}$ 差至多 2，得 (968)。这里第二项非负，不能假设永久逃逸时它是 $o(n)$。因 $f$ 有界且只在首次到 1 前非零，$B_n^+\le C U_n^*+C$。故 (967) 也适用于 $B_n^+$ 并可取 $\xi=1/\kappa$，此时线性项系数恰为 $\ln3/2$。

未证的是 (966) 反向所需的上界。下一页将这一任务写成一个纯有限的二进制代表问题。
