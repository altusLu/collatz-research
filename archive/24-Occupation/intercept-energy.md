# XXIV　T516　同一层的两项上界，不查询回返时间

[总览](README.md) · [半截距](intercept.md) · [极限前的逆字](loss.md) · [首访最大值](column-maximum.md) · [少量目标](intercept-delay.md)

用 $G_n(y)=J_n(y)/(2^ny)$，$W_n^*$ 如 (1381)。以下判据**在第 $n$ 层只读这一层的字**，不提前知道周期集合，不对每个目标另查首次返回。

## 1　保留完整平方时有绝对常数

$$
 \boxed{\begin{aligned}
 \max\{G_n(y),L_n^*(y)\}&\le P_n(y)\le 2G_n(y)+L_n^*(y)\quad(y\ge3),\\
 \max\left\{\frac1n\sum_{3\le y\le2^n}G_n(y)^2,\frac{W_n^*}n\right\}
 &\le\frac{\mathcal E_n}n\\
 &\le \frac8n\sum_{3\le y\le2^n}G_n(y)^2+
            \frac{2W_n^*}n+O(n^2(3/4)^n).
 \end{aligned}}\tag{1382}
$$
斜率除以 $y$ 就是 $e^{-\Delta_n(x)}/x$。若不在 (1379) 的名单上，它至少保留真实权的一半。名单上的源直接付一次真实权。逐点平方后用 [T111](interval.md)；上界中 $W_n^*$ 可只取 $y\le2^n$ 的部分，下界则对全高度成立。若对所有末点求和，末项可去掉。主项无需环相位补偿，保留下来的第二项完全由一批低位代表构成。

## 2　第一项压到高处的一个数

对 $2\le Y\le2^n$，记 $M_n^+(Y)=\max_{Y<y\le2^n}G_n(y)$，空集作零。有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n}n
 &\ll M_n^+(Y)+W_n^*/n+Y^2/n+n^2(3/4)^n,\\
 \frac{\mathcal E_n}n
 &\ll M_n^+(\sqrt n)+W_n^*/n+o(1).
 \end{aligned}}\tag{1383}
$$
高处的 $G_n$ 一次和不超过 $\sum_{x\le4^n}1/x\ll n$。低处用 $a_y=\sup_j G_j(y)/y$，由 (358) 有 $\sum_y a_y<\infty$。故
$\sum_{y\le Y}G_n(y)^2\le\sum_{y\le Y}y^2 a_y^2=o(Y^2)$，因为除以 $Y^2$ 后每一项趋零，且可由 $a_y^2$ 支配。这里用到的是库内的绝对增量和，不从完整三进制周期均值换到低代表。若要单独列出幂次，可取 $Y=\lfloor n^{1/3}\rfloor$，第一行的两个余项合为 $O(n^{-1/3})$。

## 3　两个条件各自保留什么

对 $Y_n\to\infty$、$Y_n=O(\sqrt n)$，
$$
 \boxed{\displaystyle
 \liminf_n\mathcal E_n(2^n)/n=0
 \quad\Longleftrightarrow\quad
 \liminf_n\{M_n^+(Y_n)+W_n^*/n\}=0
 \quad\Longleftrightarrow\quad
 \begin{cases}
 M_n^+(Y_n)\to0,\\
 \mathcal A_n=\varnothing\quad\text{对每个 }n .
 \end{cases}}\tag{1384}
$$
由 (1381)，中间式强迫所有名单为空，进而 $G_n(y)=D_n(y)$ 对 $y\ge3$ 成立。若有逃逸，则固定单位入口必在 $n$ 步内越过 $Y_n$，(1375) 的证明给出固定正下界。反过来，左式由 (1382) 和 T111 使所有名单为空，且由 [T110](../23-Internal/bridge.md) 或下述直接论证排除逃逸。此时用 (1375) 第一式。末式推出左式只需 (1383) 的低处小 $o$ 形式。

直接论证为，若有逃逸单位入口 $x$，则前 $n+1$ 个互异点 $y$ 皆有 $D_n(y)\gg\nu'(x)$，见 (1369)。这些点都大于 2 且至多为 $(x+1)(3/2)^n$，对充分大 $n$ 均不超过 $2^n$。故第一项不可能沿子列消失。本页没有证明右端两个条件。给出某个大而有限的空名单也不能替代全称量词。
