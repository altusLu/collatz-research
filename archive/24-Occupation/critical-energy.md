# XXIV　T356　压缩后同一时刻的碰撞也可以直接控制原平方和

[总览](README.md) · [临界窄带](critical-strip.md) · [压缩映射](critical-map.md) · [原平方和](deficit-square.md) · [普通整数](shell-pairs.md)

沿用 (886)–(887)、(892)–(893)，$R$ 在 $\mathcal P$ 上取下一次到 $\mathcal P\cup\{1\}$ 的点，1 吸收。记 $U_R$ 为按 $R$ 推送。只对 $y\in\mathcal P$ 求平方，定义
$$
 \boxed{\begin{aligned}
 Y_m(y)&=m^2
 \sum_{\substack{x\in\mathcal P,\ m\le r^*(x)<2m\\ R^{2m}x=y}}
       \frac{w(x/X_m)}{x f(r^*(x)/m)},\qquad \widehat E_m=\sum_y Y_m(y)^2,\\
 K_m&=1_{\mathcal P}\sum_{j=1}^m U_R^j\nu^*,\qquad
 \|Y_m-K_m\|_1\ll1 .
 \end{aligned}}\tag{919}
$$
这里入口在起点端选择样本，所有样本都在**同一个**压缩时刻比较。因为 $R^{r^*(x)}x=\psi^*(x)$，固定 $l=r^*(x)$ 时可用 $U_R^{2m-l}$ 前推 (893) 的整张表。$f$ 在 $[1,2]$ 上有严格正的下界，故每层一次误差 $O(1/m)$，$m$ 层合计才是 $O(1)$。

## 1　两个有限时钟的比较

令 $\gamma=0.046,\ \alpha=2\gamma/(1+\gamma)$。则
$$
 \boxed{\begin{aligned}
 \mathcal E_m(2^m)\le\mathcal E_m
   &\ll 1+\widehat E_m+m^{1-\alpha}(1+\widehat E_m)^\alpha,\\
 \widehat E_m&\ll 1+\mathcal E_{8m}.
 \end{aligned}}\tag{920}
$$
这个版本不要求估计周期长度的丢番图下界。

**对角对和全尾。** 记 $B_j^*=\sum_{V(b)>j}\nu^*(b)$、$A_j=\sum_{V(b)>j}\nu^*(b)^2$。保留同一源同一时刻的平方，得
$\sum_{j=1}^m A_j\le\|K_m\|_2^2\ll 1+\widehat E_m$。对 $0<t\le1$ 在权重 $t$ 处分段。由 (887)、(663)，小于 $t$ 的正权都在 $b>c/t$，总重至多 $Ct^\gamma$，其余按 $A_j/t$ 估计。取 $t=A_j^{1/(1+\gamma)}$，零值另取极限，得 $(B_j^*)^2\ll A_j^\alpha$。因此由凹性及 (758)、(888)，
$$
 \sum_{j=1}^m s_j^2
     \ll 1+\sum_{j=1}^m(B_j^*)^2
     \ll 1+m^{1-\alpha}(1+\widehat E_m)^\alpha .
$$
每个 $\lfloor(j+1)/\kappa\rfloor$ 只重用有界次。这控制 (681) 的去均值部分。

**额外周期。** 对额外周期 $O$，长度为 $d_O$，记 $a_O=\#(O\cap\mathcal P)>0$。非空性由 (753)，且 $R$ 按原次序访问其中各点。原 $P_m$ 与 $\sum_{j=1}^m U^j\nu^*$ 在全部额外周期上的一次误差有界。对 $\nu$ 用 (623)、(627)、(664) 得到，再把每个源前移 $\tau^*(b)$ 步，两个等长窗口的差至多 $2\tau^*(b)$，乘 $\nu(b)$ 后可和。对 $b\in B^*$，若前 $m$ 个正时刻中有 $u$ 步处在 $O$，则至多再用 $m$ 个压缩步就能取得至少 $u$ 次在 $O\cap\mathcal P$ 的访问。确实进入环后下一次临界点就在该环上，若首次进入是第 $i$ 步，则此前的正时刻至多给 $i-1$ 次临界访问。若起点在环上则全程在环上。故
$$
 \sum_O P_m(O)^2/d_O
    \ll 1+\sum_O K_m(O\cap\mathcal P)^2/a_O
    \le 1+\|K_m\|_2^2
$$
其中首个常数可统一放大。与上一段合并得第一行。这里保留了到环以前的时耗，未用 $m\nu^*(C)$ 作为实际回访质量的下界。

**反向比较。** 若 $R^jb\in\mathcal P$，从 $b$ 到它共走 $t$ 步，奇输入数为 $(t+j)/2$，所有奇输入至少为 3。由
$1\le b(10/3)^{(t+j)/2}2^{-t}$ 得 $t\le12\ln b+7j$。对 $b\le e^{m/12}$、$j\le m$ 有 $t\le8m$。不同 $j$ 给不同的原时刻，故此部 $K_m$ 被 $1_{\mathcal P}\sum_{t=1}^{8m}U^t\nu^*$ 逐点支配。大源的一次误差 $O(m e^{-c m})$。由 (664) 及前移源的一次误差界给出第二行。

## 2　精确增长量

令 $\mathcal X$ 为逃逸分量，$\mathcal C$ 为额外周期分量。$O_C$ 是 $C$ 上的环。将 $Y_m$ 分为落在这些环上的部分和其余部分，则
$$
 \boxed{\begin{aligned}
 \lim_m\frac1m\sum_{y\notin\cup_C O_C}Y_m(y)^2
   &=d_0^2\sum_{C\in\mathcal X}d(C)^2,\\
 \lim_m\frac1{m^2}\sum_{y\in\cup_C O_C}Y_m(y)^2
   &=d_0^2\sum_{C\in\mathcal C}d(C)^2/a_{O_C}.
 \end{aligned}}\tag{921}
$$
对 $K_m$ 展开成源对。在环外同一逃逸分量的两条路径共有尾，故前 $m$ 步共同访问数为 $m-O_{b,c}(1)$。若至少一条路径最终入环，环外交集有界。其余不同分量没有交集。环内同一额外周期的两张访问表各处的访问数都是 $m/a_{O_C}+O_{b,c}(1)$。两种归一化后内积均至多 1，先截有限源再用 $\nu^*$ 可和与 (887)。由 (919) 用平方根误差转到 $Y_m$。这里环内确实要用压缩后的周期，不能换回 $d_O$。

由 (920) 及 T110，式 (221) 与 $\liminf_m\widehat E_m/m=0$ 等价。尚未证明临界样本的这一碰撞界。下一页开始改用没有入口筛选的普通整数。
