# XXIV　T524　这一个有理峰值的两个精确极限

[总览](README.md) · [峰值定义](middle-strip.md) · [实际奇偶差](middle-profile.md) · [分量质量](entrance-law.md) · [环外前驱](peak.md) · [整数核验](middle-test.md)

$\mathcal X$ 为逃逸分量，$O$ 只取非主环，$C(O)$ 为通向它的整个分量。写 $d(C)$ 为自然密度，$\nu'(C)=d_0 d(C)$，用 (664)、(1109)。设 $q=\lfloor\sqrt n\rfloor$，$D_n\ge 2q$ 为任意整数，$w_n(y)=\min(1,y/q)$。本页的极限不要求 $D_n$ 能捕捉全部长至多 $n$ 的环。约定空集上确界为零。

## 1　没有周期回返的目标

$$
 \boxed{\displaystyle
 \lim_n\max_{\substack{3\le y\le D_n\\y\in\mathcal N}}
           w_n(y) K_n(y)
      =\frac{d_0}{\sqrt\pi}\sup_{C\in\mathcal X} d(C) .}\tag{1406}
$$
对非周期点，(1403) 中每个 $b$ 至多访问一次，且 $g\le1/\sqrt\pi$。$K_n$ 在所有这些点上一致有界，固定有限批低点的加权值趋零，高处用 (1404)。先将 $b$ 限于一个固定有限集，漏项至多为入口尾的 $1/\sqrt\pi$ 倍。在有限集上，最终入环者只能给出有限多个非周期点。余下到达同一个 $y$ 的入口必属于同一逃逸分量，故给所需上界。

固定一个逃逸分量及其中有限多个入口。它们有共同尾，取其中一个入口从头第一次越过 $q$ 的目标 $y_n$。当 $q$ 足够大，这次越界已在共同尾上，$q<y_n\le(3q+1)/2\le D_n$。每个所选入口至此的步数至多 $q+O(1)$，因为第一个入口在越界以前无重复，其余只相差固定位移。因此 $|s_j|/n\to0$，每笔的高斯因子趋于 $1/\sqrt\pi$。用 (1404) 再放开有限集，得反向。没有假定逃逸轨道的奇步频率有极限。

## 2　单个周期点及其一致上界

令 $\ell=|O|$，$r$ 为一圈奇输入数，$\alpha_O=(2r-\ell)/\ell$。对每个 $y\in O$，
$$
 \boxed{\begin{aligned}
 K_n(y)&\le \frac{n\,\nu'(C(O))}{2r-\ell}+O(1),\\
 \lim_{n\to\infty}\frac{K_n(y)}n
       &=\frac{\nu'(C(O))}{2r-\ell}.
 \end{aligned}}\tag{1407}
$$
首行的常数与环和点无关。设 $\Delta_O=\ell\ln2-r\ln3$。由 (1397) 中的逐步界，有
$\alpha_O=(d_0-\Delta_O/\ell)/a\ge(d_0-\ln(10/9))/a>0$，$a=(\ln3)/2$。沿任何到 $y$ 的路，从首次到 $y$ 以后每增加 $\ell$ 步就多 $\Delta_O$。首次到 $y$ 前的修正由 (399) 控制，故
$s_j(b)\ge\alpha_O j-(\ln b+0.379)/a$。记 $B_b=(\ln b+0.379)/a$，每个 $b$ 对 $Z_n(y)$ 的高斯和至多为
$$
 g(0)+\frac1\ell\int_0^\infty
      g\left(\frac{(\alpha_O v-B_b)_+}{n}\right)\,dv
 =g(0)+\frac{B_b g(0)+n}{\ell\alpha_O}.
$$
用的是正向访问在一条公差 $\ell$ 的等差数列上，以及 $\int_0^\infty g(v)\,dv=1$。$\sum_b \nu'(b)(1+\ln b)<\infty$，由 (1403) 得首行。对固定 $b$，相继访问时的 $s_j$ 每次增加 $2r-\ell$，黎曼和除以 $n$ 趋于 $1/(2r-\ell)$。用上界支配求和，再用 (1403)，得次行。

## 3　无需辨认周期的两种尺度

允许右端无穷，有
$$
 \boxed{\begin{aligned}
 \lim_n\frac qn\Theta_n(D_n)
 &= d_0\sup_O \frac{(\max O)\,d(C(O))}{2r_O-\ell_O},\\
 \lim_n\Theta_n(D_n)
 &=
 \begin{cases}
 \dfrac{d_0}{\sqrt\pi}\sup_{C\in\mathcal X} d(C),
                        &\text{无非主环},\\
 +\infty,               &\text{有非主环}.
 \end{cases}
 \end{aligned}}\tag{1408}
$$
第一行上界用 $q w_n(y)\le y$ 及 (1407) 的一致常数，误差 $O(q/n)$。下界对每个固定环取最大点，最终被 $q$ 覆盖，继而取上确界。即使有无穷多个环也无需交换最大值和极限。若有任一非主环，由 (575) 或 (460)，$\nu'(C(O))\gg1-e^{-\Delta_O}$，又 $\Delta_O\ge r_O/(3\max O+1)$，且 $r_O\le\max O$。所以第一行右侧有一个和具体周期无关的严格正下界。没有额外环时用 (1406)。

因此即使把检验压到 $3\le y\le 2\lfloor\sqrt n\rfloor$，也可由单个峰值的下极限为零推出 (221)。若需要对**当前**层直接给 (1401) 那样的上界，仍须按 (1402) 或其他证明给足覆盖范围。本页算出了可能的极限，并未证明右端只取零。
