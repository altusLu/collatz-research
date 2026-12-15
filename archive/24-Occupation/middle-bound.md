# XXIV　T529　两个有理符号和分别控制式 (221) 的暂态和回访

[总览](README.md) · [不增量](middle-flow.md) · [周期给分](middle-ramp.md) · [投影](deficit-square.md) · [延后步数](intercept-delay.md) · [原量](../22-Balance/limits.md)

令 $m=\lceil\sqrt n\rceil$，$M\ge 2N_0(n)$，$N_0$ 由 (1385) 的纯整数比较给定。只用 (1409) 的 $U_m^0$ 和 (1418) 的 $R_M^0$ 就有
$$
 \boxed{\displaystyle
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 \ll \frac1n+\big((U_m^0)_+\big)^2
             + n\big((R_M^0)_+\big)^{21/10}.}\tag{1421}
$$
两次正部都在相应整行符号求和之后取。沿 (1387) 的子列可取 $M=O(n^2)$。这里参数是中心行的下标，真正的二进制字长分别为 $2m^2$ 和 $2M^2$。

## 1　只访问一次的部分

令 $A_n'=\sum_{j=1}^n U^j\nu'$，取 (681) 的去环均值投影 $\Pi$，并令 $s'_j=\nu'\{H>j+1\}$。对 $m\ge1$ 有
$$
 \boxed{\displaystyle
 \frac{\|\Pi A_n'\|_2^2}{n}\le\frac1n\sum_{j=1}^n(s'_j)^2
       \ll F_m^2+\frac{m F_m}n.}\tag{1422}
$$
前一不等式是 (682) 逐对计数，对任意同一正源成立。也可直接将两条轨道各自在环上的访问段去掉整圈，余段内积扣去均值后至多为两段中较短者，非周期部分按共同互异点计。每条轨道离开目标集 $y\ge3$ 的正时间长度截至 $n$ 为 $\min(n,(H-2)_+)$。

因 $G(v)\gg\min(v,1)$ 对 $v\ge0$ 成立，$s'_j\ll\min(1,F_m(1+m/j))$。用 $\sum_{j\ge1}\min(1,(u/j)^2)\ll u$ 得后式。取 $m=\lceil\sqrt n\rceil$ 并用 (1414)，右侧为 $O(1/n+((U_m^0)_+)^2)$。这是将当前层的暂态代价交给较短中心行的原因。

## 2　全部环均值仍须付费

写 $A_O(n)=\nu'\{b:T^n b\in O\}$。长 $\ell_O>n$ 的环在 $\sum_O A_n'(O)^2/(n\ell_O)$ 中共至多 $(\nu'\{H=\infty\})^2\le F_m^2$。对短环有
$$
 \boxed{\begin{aligned}
 \sum_{\ell_O\le n} A_O(n)&\ll\rho_M,\\
 \sum_{\ell_O\le n}\frac{A_n'(O)^2}{n\ell_O}
 &\le n\sum_{\ell_O\le n}\frac{A_O(n)^2}{\ell_O}
       \ll n\rho_M^{21/10}.
 \end{aligned}}\tag{1423}
$$
若 $T^n b\in O$ 且 $\ell_O\le n$，从 $n$ 到 $M$ 至少走了 $2k_{\ell_O}$ 整圈。由 (1385)，$\Delta_M(b)>2\ln2$，因此 $B_M(b)\ge\nu'(b)/2$。又 $i\le M$ 时 $(s_i)_+\le M$，故 (1420) 每个这样的 $b$ 至少贡献 $(1-G(1))\nu'(b)/2$，得到首行。

还要对**已经上环的质量**证明 $\ell_O^{-1}\ll A_O(n)^{1/10}$，不能仅凭整个分量质量的同向下界。环上各点均为模 3 单位，且 $\psi'$ 把环上的点送到同环上的入口。固定 $b\in B'\cap O$，每个时刻 $t$ 至多有一个 $y\in O$ 以 $\tau'(y)=t$ 到达 $b$，此时 $y\ge2^{t/65536}b$。由 (1109)，
$$
 \ell_O^{-10}\ll\Delta_O\le\frac13\sum_{y\in O}1/y
         \ll\sum_{b\in B'\cap O}1/b
         \ll \nu'(B'\cap O)\le A_O(n).
$$
第一步用 (527) 的库内对数间距。故可对 $A_O(n)^{21/10}$ 求和，再用首行。若不使用有效对数间距，(1421)、(1423) 中的 $21/10$ 都可换成 2。

由 (1355)，原表与 $A_n'$ 只差有界二范数。合并正交分解和 (1422)–(1423)，再将 $\rho_M$ 换成 $(R_M^0)_++O(1/M)$，$n/M^{21/10}\ll1/n$，即得 (1421)。

**极限判据与给定层的估计。** 若 $R_k^0$ 的下极限不正，由 (1418) 可知无额外环，于是每层 $R_k^0=0$，不需要先证多项式速率。再使 $J_k^0$ 的下极限不正便可完成 (221)。若只在 (1421) 中代入一个数值上界，则需注意系数 $n$。本页尚未证明两个下极限不正。
