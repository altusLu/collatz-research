# XXIV　T353　中心格测到的长尾强度以及一条有理函数展开

[总览](README.md) · [中心格](center-mass.md) · [原量](center-energy.md) · [高阶消项](center-cancel.md)

在 (903) 的 $F_m$ 中，取 $a_0=1/(4\kappa^2)$，无穷时钟的指数项一律取零。因为 $1-e^{-u}\asymp\min(u,1)$，
$$
 \boxed{\begin{aligned}
 m(F_m-z)&\asymp
 \sum_{H(b)<\infty}\nu(b)\min(H(b)^2,m),\\
 \sup_m m(d_0-C_m)_+<\infty
 &\ \Longleftrightarrow\
 z=0\ \text{且}\ \sum_{H(b)<\infty}\nu(b)H(b)^2<\infty .
 \end{aligned}}\tag{911}
$$
用 (906) 双侧比较，再对截断平方取单调极限即可。此较强条件蕴含 $\sup_n\mathcal E_n<\infty$，见 (909)。这里只给强条件的意义，没有把它当作证明消失的必要条件。

## 1　先分离入口再展开

以下要对不同 $m$ 的中心格作有符号运算。记 $\epsilon_{j,b}(u)$ 为 [T350](center-row.md) 中从 $j-1$ 到 $j$ 的误差，另置 $\epsilon_{0,b}(u)=1_{\{u=0\}}/b$，有
$$
 \sum_{j,u}\epsilon_{j,b}(u)=\nu(b),\qquad
 \sum_u|\epsilon_{j,b}(u)|\ll\eta(j)/b,\qquad |u|\le j,\quad u\equiv j\bmod2
$$
后两条件限于非零项。对非负整数 $r$ 和 $|s|\le r,\ s\equiv r\bmod2$，定义
$$
 K_m(r,s)=\frac{p_{2m-r}(s)}{p_{2m}(0)}\quad(0\le r\le2m),
 \qquad K_m(r,s)=0\quad(r>2m).
$$
于是有精确展开
$$
 \boxed{\begin{aligned}
 C_m&=\sum_{\substack{b\in B\\ H(b)<\infty}}\ \sum_{j,u}
     \epsilon_{j,b}(u)\,K_m(H(b)+j,S_{H(b)}(b)+u),\\
 |K_m(r,s)|&\le C\sqrt m .
 \end{aligned}}\tag{912}
$$
用 (904)，再将 $h_{t,b}$ 按 (899) 证明中的卷积恒等式拆开。因为 $p_j$ 对称，两个有符号高度在 $K_m$ 内相加。对每个固定 $m$，(663) 保证绝对收敛。$H(b)=\infty$ 的源没有主环首次到达项。

令 $r_\pm=(r\pm s)/2$，$z'$ 表示形式变量。对 $r<m$，
$$
 \boxed{\begin{aligned}
 K_m(r,s)&=K(1/m;r,s),\\
 K(z';r,s)&=
 \frac{\prod_{v=0}^{r_+-1}(1-vz')\prod_{v=0}^{r_--1}(1-vz')}
      {\prod_{v=0}^{r-1}(1-vz'/2)},\\
 \ln K(z';r,s)&=\frac{r-s^2}{4}z'
                          +\sum_{l\ge2}q_l\,(z')^l,\qquad
 |q_l|\le 3 r^{l+1}\quad(l\ge2).
 \end{aligned}}\tag{913}
$$
用两个二项式相除得乘积，再对各因子的 $\ln(1-vz')$ 逐个展开，线性项由等差和给出。条件 $r<m$ 只用于安全地使用乘积，(912) 本身不受此条件限制。

## 2　一个不可混用的系数

对固定 $r,s$，主修正取决于 $r-s^2$，可能为正或为负。若 $H=H(b)$ 很大且 $\ln b,j$ 较小，则 $r=H+j$、$s=H/\kappa+O(\ln(2b)+j)$，主导次数为 $-a_0 H^2$。下页对增长中的 $r,s$ 统一处理其余低次项，避免对无限个入口逐项展开后忽略余项。
