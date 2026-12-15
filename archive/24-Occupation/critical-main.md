# XXIV　T349　一个有理区间、一份已到 1 的正项和，直接给出原平方和的消失上界

[总览](README.md) · [相邻格消项](critical-strip.md) · [压缩时钟](critical-time.md) · [原量分解](deficit-square.md) · [整数层](critical-main-check.md)

只需正号快捷迭代。取 $m\ge1$，$X_m=(4/3)^{m^2}$，$w$ 如 (892)。对初值 $x$ 令 $S_i(x)$ 是前 $i$ 步奇输入数减偶输入数，$H(x)$ 是首次到 1。定义**有限正有理数之和**，空和为零，
$$
 \boxed{\displaystyle
 J_m=m\!\!\!\!\!
 \sum_{\substack{X_m<x<16X_m/9,\ H(x)\le2m^2+8m+7\\
            S_i(x)>0\ (1\le i\le H(x)),\ S_{H(x)}(x)\le2m}}
                 \frac{w(x/X_m)}x .}\tag{895}
$$
起点只是普通整数。未到 1 或已触到零的轨道直接停止计数。一个源是否入和由它自己的轨道决定，无须指定速率入口、三进制权重或未知的分量。令
$$
 c_*=\frac{1-e^{-1}}{\sqrt\pi},\qquad
 d_0=\tfrac12\ln(4/3),\qquad d_0c_*=0.0512988680383\ldots,\qquad
 D_m=(d_0-J_m/c_*)_+ .
$$

## 1　精确到一个时间单位的累计缺额

$X_m>1$。在到 1 前及到 1 时所有非空前缀严格为正，随后从 1 开始交替，故实际进入和的点恰是区间内 $x\in\mathcal P,\ V(x)\le2m$ 的点。确实 $g(x)=0,\ S_H=V(x)$，而
$$
 d_0 H(x)=\ln x+\tfrac12(\ln3)V(x)+\Delta_H(x)
              <d_0(2m^2+4+2\kappa m)+0.379
$$
由 (399) 与 (757) 得出，故 (895) 的时间上限已足够。若希望不用 (399) 的低区验证，可以直接按 (760) 和 (752) 使用更宽的有限时限，点集不变。

写 $B^*(j)=\nu^*\{V>j\}$，$f(v)=v e^{-v^2/4}/(2\sqrt\pi)$。有
$$
 \boxed{\begin{aligned}
 m(d_0 c_*-J_m)
    &=\sum_{j=0}^{2m} f(2-j/m)\,B^*(j)+O(1),\\
 B^*(2m)&\le d_0-J_m/c_*+C/m,\qquad
                 \lim_{m\to\infty}J_m=d_0 c_* p .
 \end{aligned}}\tag{896}
$$
对 (895) 的每个 $x$ 写 $b=\psi^*(x)$、$l=r^*(x)$，由 (886) 合格条件成为 $V(b)\le2m-l$。因此
$$
 mJ_m=\sum_{l=0}^{2m}\sum_{V(b)\le 2m-l} A_{m,l}(b).
$$
由 (893) 可同时把这 $2m+1$ 层替换成 $f(l/m)\nu^*(b)$，**合计**误差 $O(1)$。取补集并用
$\sum_{l=0}^{2m} f(l/m)=m\int_0^2 f(v)\,dv+O(1)=mc_*+O(1)$ 得首行。$B^*$ 不增且趋于 $z=d_0(1-p)$，故第二行由单调性和分段取极限得出。误差快速之处是 $J_m$ 与一段加权缺额的比较，不是 $J_m$ 与极限的距离。这里 $J_m$ 是数，与 [T274](tilted.md) 的同名筛集无关。

## 2　不省略原平方和里的周期回访

令 $U_m=D_m+C/m$。由 (888)、(758) 及 (896)，$z\le U_m$，$\sum_{j=1}^n s_j^2\le nU_m^2+C(1+m)$，前 $O(m)$ 个时刻用总质量。由 (681)–(683)，
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
 \le\frac{\mathcal E_n}n
 &\le U_m^2+\frac{C(1+m)}n+
       \min\left\{\frac{(nU_m+C)^2}{102225496\,n},\
                                 Cn U_m^{21/10}\right\},\\
 m=\lfloor\sqrt n/2\rfloor\quad &\Longrightarrow\quad
 \frac{\mathcal E_n(2^n)}n
       \le D_m^2+C nD_m^{21/10}+C n^{-1/20}.
 \end{aligned}}\tag{897}
$$
第二行取充分大 $n$，用 $n m^{-21/10}=O(n^{-1/20})$。在此选择下，(895) 的最大起点小于 $2^n$，最长读取步数也小于 $n$，均对充分大 $n$ 成立。不要求在 $n$ 处把所有源一一前移再统计相同末点。若不用环长的幂次估计，可在第一行取 $m=\lceil n^{2/3}\rceil$ 并只用第一种环上界，分母换为 1 仍可用。

所以
$$
 \boxed{\displaystyle
 [\text{式 (221) 消失}]
 \quad\Longleftrightarrow\quad
 \limsup_{m\to\infty}J_m\ \ge\
          \frac{(1-e^{-1})\ln(4/3)}{2\sqrt\pi}.}\tag{898}
$$
一旦达到右侧，(896) 先给 $p=1$，因此无额外周期，(897) 的最小值整项可删。反向用 T110 或 (220) 与各分量正下界。此顺序只需上极限下界，不要求从 $D_m\to0$ 直接推 $nD_m^{21/10}\to0$。

## 3　压缩到一条窄带仍留下的问题

按 $l=S_H$ 分组，实际只需 $1\le l\le2m$ 和
$$
 2m^2+\kappa l< H < 2m^2+\kappa l+4+0.379/d_0,\qquad
 H\equiv l\bmod 2 .
$$
每个 $l$ 至多四个首次层。若改用硬截断 $H\le 2m^2+\lfloor2\kappa m\rfloor$ 并删掉末高度限制，进入的 $l$ 至多 $2m$，仅可能漏掉最后常数个 $l$。注意这里指**总**高度 $V(x)$，不是 (893) 控制的 $r^*(x)$。对固定 $b$，总高度差是 $V(b)$，故只涉及常数个可能的 $r^*(x)$。大于 $2m$ 或无限的 $V(b)$ 不参加，(893) 第一行及大目标尾给 $J_m$ 的差 $O(1/m)$。两种有限统计有相同极限。

现在只剩证明右边的正项和能到达指定常数。只在所有入口前的逆字上应用 (892)，会得到 $d_0 c_*$ 而漏掉 (896) 的整项 $B^*(j)$。这正是尚未解决的部分。
