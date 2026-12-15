# XXIV　T423　小范围等权配对保留系数 1，同时量出重复的代价

[总览](README.md) · [先前的配对表](sample-occupation.md) · [高处环长](high-period.md) · [四块版本](four-gate.md)

记 $R,n\ge3,\ g=0.062,\ \epsilon_R=(1+\ln R)^{-1/22}$。如 (781)，
$$
 m_R=\frac{d_0}R1_{[1,R]},\qquad W_{n,R}=\sum_{j=1}^n U^j m_R,\qquad
 Z_{n,R}^0=\frac{d_0^2}{nR^2}
       \sum_{y\ge3}\left(\sum_{x\le R}\sum_{j=1}^n1_{\{T^jx=y\}}\right)^2 .
$$
同一批整数在时段 $0,\ldots,n$ 中给出 (1076) 的 $r=r_{n,R}$。$L(R)$ 由 (1112) 给出。对任意目标集 $F$ 令 $A_F=\|1_F P_n\|_2/\sqrt n,\ B_F=\|1_F W_{n,R}\|_2/\sqrt n$。则
$$
 \boxed{\begin{aligned}
 |A_F-B_F|&\ll \epsilon_R A_F+\frac{\ln(2R)}{\sqrt n}
              +\sqrt{1+r}\,R^{-g}+J,\\
 J&=\min\{n^{1-g/2}R^{-(1+g)/2},\sqrt{n/L(R)}\,R^{-g}\}
                                      \quad(R\ge n).
 \end{aligned}}\tag{1115}
$$
对于 $R<n$ 只用 $J$ 的第二项。重复量只放大一份幂次小的绝对误差，**不乘在观测到的配对总量上**。相对误差项不能据此扔掉。

## 1　哪里需要额外控制

以 (1109) 的 $\nu',\psi'$ 写 $\zeta=\psi'_*m_R$。由 (773)，如 (781) 逐格截出 $\zeta-\nu'=e+f,\ |e|\ll\epsilon_R\nu',\ \|f\|_1\ll R^{-g}$。因 $\psi'\le x$，$b>R$ 时 $|f(b)|\le\nu'(b)$。令 $L_n=\sum_{j=1}^n U^j$。移去每条路径的入口前缀给
$\|L_n(\zeta-m_R)\|_1\ll \ln(2R)$，由正性和 (1109)，$\|1_F L_n e\|_2\ll\epsilon_R(\|1_F P_n\|_2+1)$。

对 $f$ 必须在实际路径上切开。低源及高源已经到过 $[1,R]$ 的部分，每条轨道至多 $n$ 项，除主环外每点至多 $1+r$ 项。因此在 $F\subset\{3,4,\ldots\}$ 时，除以 $\sqrt n$ 后的二范数至多 $\sqrt{1+r}\|f\|_1$。高源在首次回低区前的部分受 (1073) 及 (1113) 证明中的两种界控制。用 $|f|$ 累加即可。

若 $F$ 含主环点，须另行解释。主环上 $L_n |f|$ 的范数至多 $n\|f\|_1$，对 $R$ 大有 $R^{-g}\ll\epsilon_R$。由 (613) 对主环使用，$n\ll P_n(y)$ 对 $y=1,2$ 成立，故可吸收到相对项。合并后得 (1115)。

## 2　比较原归一化量

设 $A=\mathcal E_n/n$ 或 $\mathcal E_n(2^n)/n$。对下表任意参数，所有样本末点不超过 $(3/2)^n(R+1)<2^n$，这里只要求 $n$ 充分大。记 $Z=Z_{n,R}^0$。
$$
 \boxed{\begin{aligned}
 |\sqrt A-\sqrt Z|&\ll\epsilon_R\sqrt A+\sqrt{r}\,R^{-g}+n^{-\delta},\\
 |A-Z|&\ll \epsilon_R(1+Z)+\epsilon_R^{-1} r R^{-2g}.
 \end{aligned}}\tag{1116}
$$

| 取层法 | 半径 $R$ | 可用 $\delta$ |
|---|---:|---:|
| 全部 | $n^2$ | $0.093$ |
| 全部 | $\lceil n^{1.825}\rceil$ | $0.000075$ |
| $n=\lfloor v^{6/5}\rfloor$，分母如 (1114) | $v^2$ | $0.02$ |

首行不等式直接用 (1115)，末行不等式先在根号处移项，交叉项以 $2ab\le\epsilon_R a^2+b^2/\epsilon_R$ 控制，固定负幂可吸收到 $\epsilon_R$。若 $r=0$，即恢复 (1111) 的相同误差形式。也可直接保留第一行的小量，尤其在 $Z$ 小时不需要先加 1。

## 3　从样本到原量无需假定无回访

对任意 $n,R\ge1$ 还有
$$
 \boxed{\displaystyle
 Z_{n,R}^0\ll\mathcal E_n/n+\frac1{nR}.}\tag{1117}
$$
将初始区间按 $Y=2^{-j}R\ge1$ 分为 $(Y/2,Y]$。对每段用 (609)，并把时段 $1,\ldots,n$ 放宽为 $0,\ldots,n$。系数为 $d_0Y/R$，总和有界，额外向量二范数之和至多 $C\sum_Y \sqrt Y/R\ll R^{-1/2}$。限制到主环外再平方即得。若取截断的原量，需另加样本末点都在截断内的条件。

这里的计算量仍可能很大。即使已去掉短环导致的放大，也没有证明等权整数对的真实重合数在上述范围趋于所需的小量。
