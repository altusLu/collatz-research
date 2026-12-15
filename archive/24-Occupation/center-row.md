# XXIV　T350　回到未加高度限制的整轴，把中心格的误差再降一阶

[总览](README.md) · [整轴递推](critical-errors.md) · [速率入口](rate-weight.md) · [第 4 点的一层](center-mass.md)

本页回到原来的 $B=B_{1/128}$、$\nu=w_{1/128}$。不需要按压缩步筛选源。令
$$
 h_{t,b}(s)=
  \sum_{\substack{\tau_\mu(x)=t,\ T^t x=b\\ S_t(x)=s}}\frac1x,\qquad
 S_t(x)=2a_t^+(x)-t,\qquad p_t(s)=2^{-t}\binom t{(t+s)/2}.
$$
二项式下标不合格时取零。则对 $b\in B,\ t\ge1,\ s\in\mathbb Z$，
$$
 \boxed{\displaystyle
 |h_{t,b}(s)-\nu(b)p_t(s)|
       \le \frac{C\big(1+\min(|s|,\sqrt t)\big)}{b\,t^{3/2}} .}\tag{899}
$$
在中心 $s=0$，主项阶为 $1/(b\sqrt t)$，单位目标的相对误差为 $O(1/t)$。统一用 $O(1/\sqrt t)$ 相对误差会在后面把环项放大过多。

## 1　只用无界列和

令 $\epsilon_{j,b}=h_{j,b}-p_1*h_{j-1,b}$。由 (842) 的整轴行反转距离符号，
$$
 \|\epsilon_{j,b}\|_1\le C\eta(j)/b,\quad
 {\rm supp}\ \epsilon_{j,b}\subseteq\{-j,-j+2,\ldots,j\}.
$$
这里只需要无约束的 (582) 以及 (667)–(668) 在每个末计数格求和的证明。因首段和末段的总奇步数相加，(582) 已在取绝对值之前保留了这项计数。无需 (863) 的长末段、临界上界或旋转间距。于是
$$
 h_{t,b}=p_t/b+\sum_{j=1}^t p_{t-j}*\epsilon_{j,b},
 \qquad
 \nu(b)=1/b+\sum_{j\ge1}\sum_l\epsilon_{j,b}(l).
$$

## 2　中心格的一阶差小

当 $s\ge0$ 且奇偶合格时，
$$
 p_r(s)-p_r(s+2)=\frac{2(s+1)}{r+s+2}p_r(s).
$$
用对称性与 $p_r(s)\ll r^{-1/2}e^{-c s^2/r}$，得到
$$
 |p_r(s)-p_r(s+2)|\ll
             r^{-3/2}\big(1+\min(|s|,\sqrt r)\big).
$$
同一格外下标按零处理。若 $1\le j\le t/2,\ |l|\le j,\ l\equiv j\bmod 2$，用
$p_t(s)=\sum_a p_j(a)p_{t-j}(s-a)$ 把 $p_{t-j}(s-l)$ 与右边每项比较，最多走 $j$ 个双格。因此
$$
 \boxed{\displaystyle
 |p_{t-j}(s-l)-p_t(s)|\ll
     j(1+j+\min(|s|,\sqrt t))\,t^{-3/2}.}\tag{900}
$$
乘 $\epsilon_{j,b}(l)$ 并求绝对和，用 $\sum j^2\eta(j)<\infty$。较晚的 $j$ 直接用 $\ell^1$ 尾，得 (899)。这里对的是完整入口质量，未在某条轨道上指定任何独立的后续位。

## 3　中心值附近的绝对高斯误差

还需一个统一的二项式估计。当 $s\equiv t\bmod2$ 时
$$
 \boxed{\displaystyle
 p_t(s)=\sqrt{\frac{2}{\pi t}}\, e^{-s^2/(2t)}
                    + O(t^{-3/2}) .}\tag{901}
$$
对 $\cos^t u$ 展开并取第 $s$ 个傅里叶系数。由奇偶性可取 $[-\pi/2,\pi/2]$ 并将系数写为 $1/\pi$ 倍积分。$|u|\le1/2$ 时 $-C u^4\le\ln\cos u+u^2/2\le0$，由展开或积分 $\tan u-u$ 即得。与 $e^{-tu^2/2}$ 的积分差绝对值至多 $C\int t u^4 e^{-tu^2/2}du=O(t^{-3/2})$，外侧为指数尾。高斯积分的傅里叶值由对 $s$ 求导后分部积分和零点值给出。该误差对所有 $s$ 一致，包括远离中心的合法奇偶格。
