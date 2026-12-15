# XXIV　T437　完全去掉时间差限制，只问一条轨道是否碰过更小起点的轨道

[总览](README.md) · [有时差的检验](relative-sort.md) · [整表估计](branch-energy.md) · [双侧对数间距](density-rate.md) · [原建议的方向](root-screen.md)

记 $F_t(x)=\{T^i x:0\le i\le t\}$，$Y=2^{24}$。取
$$
 \boxed{\begin{aligned}
 \mathcal J_{R,t}
  &=\{Y<b\le R:3\nmid b,\quad
            F_t(b)\cap F_t(y)=\varnothing\quad(1\le y<b,\ 3\nmid y)\},\\
 J(R,t)&=\sum_{b\in\mathcal J_{R,t}}1/b .
 \end{aligned}}\tag{1150}
$$
这里不查奇步斜率，不查两条时钟的差，也不识别周期。不同合格点的前 $t$ 步连同起点两两无交。判断 $b$ 时必须和**全部**更小单位比较，不能只和先前合格者比较。

任意 $b\in\mathcal J_{R,t}$ 满足 $T^i b\ge b$ 对 $0\le i\le t$。否则取 $y=T^i b$ 即可。因 $b>Y$，乘积修正小于 $i/(3Y)$，得 $M_i(b)>1$ 对 $1\le i\le t$。故
$\mathcal J_{R,t}\subset\mathcal G_{R,t}$。接下来需要反向控制。

## 1　小的相对高度差至少要付多少

对 $d\ge1$ 记 $a_d=\lfloor d\log_3 2\rfloor$，并令
$$
 \delta_d=\min\{1-3^{a_d}/2^d,\ 1-2^d/3^{a_d+1}\},\qquad
 \delta(t)=\min_{1\le d\le t}\delta_d .
$$
都是严格正有理数。对非零整数 $u$ 和任意整数 $s$，
$|u\ln2-s\ln3|\ge\delta_{|u|}$，这是 $1-e^{-z}\le z$ 在两个最近幂处的应用。由 (527) 及 $1-e^{-z}\gg z$ 在 $0\le z\le\ln3$ 上的比较，$\delta(t)\gg t^{-10}$。

若 $b$ 在 $t$ 步内能与较小单位相遇，取满足这一条件的**最小**单位 $y$，再取一对见证 $T^i b=T^j y$，记 $d=|i-j|$。和 (1135) 一样，任一路上出现更小点都会反驳最小性，故两段上各点都不小于 $y$。若 $d>0$，则
$$
 \boxed{\displaystyle
 \ln(b/y)\ge\delta_d-\frac{t}{3y},\qquad
 \ln(b/y)\ge\ln(1+1/y)\ge\frac1{2y},\qquad
 \ln(b/y)\ge\frac{\delta_d}{1+2t/3}.}\tag{1151}
$$
首式由两段乘积相除，其中两个修正同在 $[0,t/(3y)]$，故差值绝对值也至多 $t/(3y)$。末式直接合并，不对两个近邻整数使用固定比例间隔。

## 2　选足够大的辅助参数

定义
$$
 \boxed{\begin{aligned}
 L_t&=B+\left\lceil 32(1+2t/3)
                   \max_{1\le d\le t} d/\delta_d\right\rceil\ll(1+t)^{12},\\
 \mathcal M_{L_t,t}\cap(Y,R]&\subset\mathcal J_{R,t},\qquad
 \mathcal J_{R,t}=\mathcal G_{R,t}\quad (1\le t\le400).
 \end{aligned}}\tag{1152}
$$
$B=7\cdot2^{19}$，$\mathcal M_{L,t}$ 如 (1144)。若相遇且 $d>0$，则 $D_{L_t}(b/y)\ge L_t\ln(b/y)/32\ge d$。若 $d=0$ 无需任何下界。将相遇推进 $t-\min(i,j)$ 步即可排除 $b$ 属于真代表。第一行的幂次只用于渐近结论，$L_t$ 本身不需要无效常数。

在 $t\le400$ 的范围，甚至可直接用 $B$。若 $y\le b/2$，$D(2)>400$。否则 $y>Y/2$，对 $1\le d\le400$ 逐个作有理比较可得
$\delta_d>32d/B+800/(3Y)$，见[复核](checks/meeting.py)。由 (1151) 首式得 $D(b/y)\ge d$。因此只要有任意相遇，就有时差筛能发现的相遇。反向包含已在页首证明。$d=401$ 时这项充分比较失效，不据此断言集合立即出现差别。

对所有 $R$，$J(R,t)$ 随 $t$ 不增。前 $t$ 步无交仍允许以后相遇，特别不能把 $\mathcal J_{R,t}$ 直接解释为已经证实的非主分量。
