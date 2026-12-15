# XXIV　T296　T33 的模 4 记分有一个可有限求值的整数势

[总览](README.md) · [T31–T33](../14-Variance/mod4.md) · [临界步](critical-map.md) · [上界](critical-sum.md) · [偏移 7237](../18-Front/control.md)

记 $e(x)=x\bmod2$，$s(x)=1_{\{x\equiv3\bmod4\}}-1_{\{x\equiv0\bmod4\}}$。由 (24)，正号下 $s(x)=e(x)+e(Tx)-1$。取 $S_i$ 如 (751)，
$$
 g(x)=-\min_{i\ge0} S_i(x),\qquad Q(x)=g(x)+e(x).
$$
$g$ 按 (753) 在有限时限内求出，且 $0\le Q(x)\le1+\log_2 x$。$Q(1)=Q(2)=1$。

## 1　等式，不是对负项逐个放宽

有
$$
 \boxed{\begin{aligned}
 g(x)&=\max(0,g(Tx)-(2e(x)-1)),\\
 s(x)+Q(x)-Q(Tx)&=1_{\mathcal P}(x),\\
 \sum_{j=0}^{n-1}1_{\mathcal P}(T^j x)
   &=\min_{i\ge n} S_i(x)-\min_{i\ge0} S_i(x).
 \end{aligned}}\tag{763}
$$
第一行按是否取空前缀。非空前缀的最小值是 $2e(x)-1-g(Tx)$，一个不超过 1 的整数。它的正部只能是 0 或 1，取 1 当且仅当 $x\in\mathcal P$。所以 $2e(x)-1+g(x)-g(Tx)=1_{\mathcal P}(x)$，由 (24) 得第二行。对改写前的这一等式求和，$S_n-g(T^n x)=\min_{i\ge n}S_i$，得末行。与 T31 的实对数势相比，此处余项恰为一个逐点可判定事件。**模 4 记分本身不能在给定单步删掉负项。**

## 2　一次性计算迟到成本

取 $Y=2^{48}$，置
$$
 \varepsilon_Y=\log_2(1+1/(3Y)),\qquad
 \xi_Y=\frac{2-\lambda-2\varepsilon_Y}{\lambda}>0,\qquad
 \kappa_Y=1/\xi_Y .
$$
令 $n\wedge H=\min(n,H(x))$。则
$$
 \boxed{\begin{aligned}
 \xi_Y(n\wedge H)-C\log_2(2x)
 &\le\sum_{j<n}1_{\mathcal P}(T^j x)\le n\wedge H,\\
 \sum_{j<n}1_{\mathcal P}(T^j x)-Q(x)
 &\le\sum_{j<n}s(T^j x)\le n\wedge H .
 \end{aligned}}\tag{764}
$$
在主分量上，$i\le H$ 时用 (399) 有 $S_i\ge i/\kappa-(2/\lambda)(\log_2 x+1)$，超过 $H$ 时 $S_i\ge S_H$。在非主分量，所有点大于 $Y$，所以 $S_i\ge\xi_Y i-(2/\lambda)\log_2 x$。结合 (763) 最后一行以及全程最小值不大于零即得。上界用 1、2 均不属于 $\mathcal P$，且两点的 $s$ 均为零。第二行下界用 $Q\ge0$。选择 $Y=128$ 也可，只需相应改动 $\xi_Y$。不能在可能的长周期上把 $\varepsilon_Y i$ 统一丢掉。

## 3　适用范围

对 $3x+7237$ 的 119 环，奇偶总数完全相等，故每个环点绕一圈的高度增量为零，所有点都不满足严格 $\mathcal P$ 检验。它们的 $s$ 一圈和也为零，虽然该环与 125 主环不同。对 $3x+1$，由 (764) 每条永不达 1 的轨道反而必须以至少 $\xi_Y$ 的下密度访问 $\mathcal P$。区别在于低区归属及高段的实数修正。若把偏移直接改成 7237，(751) 首行的截距将变成 $7237(1-r^k)$，可收缩的中心变成 7237，不能得到这里的同一低区结论。[式 (719)–(720)](mod4-score.md) 的新分数专门避免漏掉这条零分环。
