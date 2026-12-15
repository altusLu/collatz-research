# XXIV　T361　一次碰撞的精确常数与原平方和的显式首项上界

[总览](README.md) · [确定的时间核](shell-profile.md) · [普通整数对](shell-pairs.md) · [原增长分解](../22-Balance/limits.md)

沿用 (928)。$\mathcal N$ 为非周期点，$\mathcal X$ 为逃逸分量，$\mathcal C$ 为额外周期分量，$O_C$ 为相应的环。设
$$
 G_1(\lambda)=\int_0^\infty g_\lambda(v)\,dv,\qquad
 G_2(\lambda)=\int_0^\infty g_\lambda(v)^2\,dv .
$$
对全体整数同一时刻的有限表有
$$
 \boxed{\begin{aligned}
 \lim_m\frac1m\sum_{y\in\mathcal N}A_m(y)^2
   &=G_2(\lambda)d_0^2\sum_{C\in\mathcal X}d(C)^2,\\
 \lim_m\frac1{m^2}\sum_{C\in\mathcal C}\sum_{y\in O_C} A_m(y)^2
   &=G_1(\lambda)^2d_0^2\sum_{C\in\mathcal C}\frac{d(C)^2}{\ell_C},\\
 \lim_m\frac{A_m(1)+A_m(2)}{m\ln3}
   &=\frac{G_1(\lambda)}{2\kappa}p .
 \end{aligned}}\tag{931}
$$
特别地，$\lambda=0$ 时 $G_1=\kappa,\ G_2=\kappa/\sqrt{2\pi}$。原始权的总和 $\sum_y A_m(y)/m$ 由黎曼和趋于 $\ln3$，所以观察到的主环比例恰趋于 $p/2$。未知的 $p$ 仍保留。

## 1　两种碰撞的时间尺度

对 $K_m$ 展开源对，先固定 $b,b'$。若属于同一逃逸分量，存在固定的步数差使访问沿共同尾部逐点重合，环外内积除 $m$ 后趋于 $G_2$。这来自高斯黎曼和，删掉有限项和把一个自变量移固定步数都不影响极限。若有一条轨道最终入环，环外交集有限，除 $m$ 后趋零。不同分量没有交集。逐对内积至多 $\sum_{j\ge1}g_\lambda(j/m)^2=O_\lambda(m)$，故可按 $\nu(b)\nu(b')$ 加总并取极限。

对同一周期，任一固定源沿环上每个点的访问权除 $m$ 趋于 $G_1/\ell_C$，只需在等差数列上取高斯黎曼和。环内内积除 $m^2$ 后有一致常数上界，合计给第二行。主环亦然，两个点各得 $G_1 d_0p/2$。用 $\nu(C)=d_0d(C)$ 及 $2\kappa d_0=\ln3$。最后由 (928) 的二范数常数误差，三式均成立。若将 $\mathcal N$ 换成主环外的全部点，第一种归一化可能因额外环而发散。

## 2　无需辨认周期即可用的有限上界

取 $\lambda=1/2$，所读时刻 $2m^2+\lfloor m/2\rfloor$。定义
$$
 Q_m=\sum_{y\ge3}\left(\sum_{T^{2m^2+\lfloor m/2\rfloor} x=y}
                      \frac{W(x/X)}x\right)^2 .
$$
有
$$
 \boxed{\begin{aligned}
 \sqrt{\frac{\mathcal E_m(2^m)}m}
    &\le\sqrt{\frac{\mathcal E_m}m}
      \le \sqrt\pi\, e^{1/(16\kappa^2)}\sqrt{m Q_m}
                         +\frac C{\sqrt m},\\
 [\text{式 (221) 消失}]
   &\quad\Longleftrightarrow\quad \liminf_m m Q_m=0
       \quad\Longleftrightarrow\quad Q_m=o(1/m).
 \end{aligned}}\tag{932}
$$
由 $g_{1/2}(j/m)\ge\pi^{-1/2} e^{-1/(16\kappa^2)}$ 对 $1\le j\le m$ 成立，$K_m$ 逐点支配该常数乘 $\sum_{j=1}^m U^j\nu$。对 $y\ge3$ 用 (664)、(928) 得首行。必要性由 T110 及 (931)，充分性由首行。在这个单一正核族内，选 $1/2$ 使 $[0,1]$ 上的最小值最大。没有把两个二范数误差都当成平方误差。

这也把临界尺度的危险项具体化了。只排除额外环时有
$$
 \lim_m m Q_m=G_2(1/2)d_0^2\sum_{C\in\mathcal X}d(C)^2.
$$
右侧对任何固定逃逸分量都严格为正。估计单个末点的权至多 $O(1/m)$ 并不够，因为一条不重复长尾能同时产生量级为 $m$ 个这样的末点。
