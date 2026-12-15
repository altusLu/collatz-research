# XXIII　T103–T104　从联合混合到逆字下界与按时到达

[导航](README.md) · [联合混合](mixing.md) · [XII 的 J 与首次落点](../12-Diagnostics/inputs.md)

思路来自[第 12 稿第 13 节和附录 A](https://rstation.ai/problems/collatz/papers/12)所述 El Jaouhari 选块和 Fourier Wren 的固定总和方法。这里以线性增长的块长、固定总和的分子单射、尾段卷积重做所需下界。全部输入为 T101 和初等计数。

## 1　T103　J 的精确口径

对几何字 $w$ 取 $D(w)$ 为指数总和，令
$$
 A(w)=3^{|w|}2^{-D(w)},\qquad B(w)=\tfrac13\sum_{i=1}^{|w|}A(w_{\le i}).
$$
有 $B(wv)=B(w)+A(w)B(v)$。存在固定 $Q_*,z_*$，$3\nmid z_*$，以及固定 $R_0,B_0,c_0>0$，使对所有充分大 $n$，所有 $|d-2n|\le2\sqrt n$ 和 $z\equiv z_*\pmod{3^{Q_*}}$，都有
$$
 3^n\Pr\left(B(w)\equiv z\pmod{3^n},\ D(w)=d,\
 \max_{i\le n}A(w_{\le i})\le R_0,\ B(w)\le B_0\right)
 \ge c_0\pi_n(d),\qquad |w|=n.\tag{252}
$$
先取固定类，再让 $n$ 变大。$B$ 的最后一个限制在实数中检查。

### 选块和放大上限

取固定大整数 $b_0$，$b_i=b_0+i$，$r_i=\sum_{v<i} b_v$，$q_i=r_i+b_i$。第 $i$ 块只收长度 $b_i$、总和在 $2b_i\pm b_i^{2/3}$ 的字，记为 $\mathcal W_i$。前 $i$ 块都合格的前缀族记 $\Gamma_i$，$\Gamma_0$ 只有空字。由几何数对数矩母函数在零处的展开，取 $t=\pm c b_i^{-1/3}$，拒收概率至多 $C e^{-c' b_i^{1/3}}$。增大 $b_0$ 使总和小于 $1/2$，故 $\Pr(\Gamma_i)\ge1/2$。每完整块使乘子至多乘 $2^{-\delta b_i}$，可取 $\delta=(2-\log_2 3)/2$。

令 $w\in\Gamma_i$。有 $A(w)\le2^{-\delta r_i}$。接下来的任意不足 $b_i+b_{i+1}$ 个自由指数，每步乘子至多乘 $3/2$。由于 $r_i$ 二次增长，
$$
 \sum_{i\ge0}(b_i+b_{i+1})2^{-\delta r_i}(3/2)^{b_i+b_{i+1}}<\infty,\qquad
 \sup_i 3^{b_i+b_{i+1}}2^{-\delta r_i}<\infty .\tag{253}
$$
第一式同时控制所有已选块内部和最后自由段的部分乘子及其和，给出 (252) 的两个实数常数，可取两者均不小于 1。合格前缀总和 $D(w)$ 只有 $O(b_i^2)$ 种可能。

对模 $3^q$ 的函数 $f$，以 $\langle f\rangle_q$ 表示全群均值。定义
$$
 (\mathcal T_w f)(z)=A(w)1_{\{z\equiv B(w)\ (3^{r_i})\}}
 f((z-B(w))/A(w)\bmod3^q),\qquad |w|=r_i.
$$
只在指示量为 1 时作除法。该算子对应把一个特定前缀接在自由字之前，$A(w)$ 包含该前缀的概率 $2^{-D(w)}$ 和密度倍率 $3^{r_i}$。直接代入得 $\mathcal T_w\mathcal T_v=\mathcal T_{wv}$，与向高模数提升相容。对 $q\le b_i+b_{i+1}$，
$$
 \left\|\sum_{w\in\Gamma_i}\mathcal T_w f_{D(w)}\right\|_\infty
 \le C\sum_{D\ {\rm 可取}}\langle|f_D|\rangle_q .\tag{254}
$$
事实上，固定 $D,z$ 和函数自变量 $x\bmod3^q$，须有 $B(w)\equiv z-A(w)x\bmod3^{r_i+q}$。由 [T101 的分子单射](mixing.md)，至多 $1+B_0 2^D/3^{r_i+q}$ 个字。乘 $A(w)$ 再对 $x$ 求和，均值的系数至多 $3^q A(w)+B_0$，由 (253) 有界。空前缀也适用。

### 从粗层逐次提升到全深度

令 $R_q(t,u)(z)=3^q\Pr(B_t\equiv z\bmod3^q,D_t=u)$，$t\ge q$。提升时只重复低位函数。对 $k\le q\le t$，记 $E_{k,q}(t,u)=\langle|R_q(t,u)-R_k(t,u)|\rangle_q$。由 T101 及独立后缀，
$$
 \sum_u E_{k,q}(q,u)\ll_A k^{-A},\qquad
 E_{k,q}(t,u)\le\sum_v \pi_{t-q}(u-v)E_{k,q}(q,v).\tag{255}
$$
每个 $u$ 的界可取 $C_A k^{-A}/\sqrt{1+t-q}$，含 $t=q$。没有除以任一尾段小概率。

固定 (252) 的 $n,d$，取 $j=\max\{i:q_i\le n\}$。对 $i\le j$ 令 $t_i=n-r_i$，在深度 $q_i$ 定义
$$
 G_i=\sum_{w\in\Gamma_i}\mathcal T_w R_{b_i}(t_i,d-D(w)).
$$
这正是固定总和 $d$ 且头 $i$ 块合格的联合子密度，只保留 $q_i$ 位。对 $i<j$，从 $G_i$ 到 $G_{i+1}$ 先将尾段深度从 $b_i$ 增到 $q=b_i+b_{i+1}$，再删去首块不合格的部分。固定前缀总和 $D$ 时，前一步尾函数变化的绝对均值为 $E_{b_i,q}(t_i,d-D)$，后一步损失的均值为
$\Pr(D_{t_i}=d-D,\ \text{首块拒收})$。后者至多 $C e^{-c b_i^{1/3}}/\sqrt{1+t_i-b_i}$，因为拒收后面仍有独立尾段。由 (254)、(255) 和 (242)，
$$
 \frac{\|G_{i+1}-G_i\|_\infty}{\pi_n(d)}
 \le C_A b_i^3\left(b_i^{-A}+e^{-c b_i^{1/3}}\right).\tag{256}
$$
具体地，总和种数花 $O(b_i^2)$，而 $\sqrt{n/(1+t_i-q)}\le\sqrt{1+r_i+q}=O(b_i)$。这同时处理只剩极短尾段的情形。比较的函数一律先提升到同一深度。

最后 $b_j\le t_j<b_j+b_{j+1}$。将 $G_j$ 中的 $R_{b_j}$ 换为 $R_{t_j}$ 得到深度 $n$ 的精确子密度 $H$。用 (254)、(255) 得
$\|H-G_j\|_\infty/\pi_n(d)\le C_A b_j^{3-A}$，此处 $\sqrt n=O(b_j)$，没有可假设很长的独立尾段。取 $A=6$，上述误差可求和。

### 固定起始类

固定 $i$ 后 $G_i/\pi_n(d)$ 一致趋向深度 $q_i$ 上不限制总和、只要求 $\Gamma_i$ 的密度 $g_i$。确实，固定头 $q_i$ 位指数和为 $v$ 的每个字，其重加权倍率为 $\pi_{n-q_i}(d-v)/\pi_n(d)$。对固定 $v\ge q_i$，用组合数相除得
$$
 2^v\,\frac{(n-1)_{\underline{q_i}}(d-n)_{\underline{v-q_i}}}
 {(d-1)_{\underline v}}\ \longrightarrow\ 1
$$
在给定中央窗内一致，下标为下降阶乘。对全部 $v$，(242) 给一致常数上界，先截断 $v$ 再增大截断即可。深度固定，余数只有有限个。

先选固定 $i$ 足够大使 (256) 起的总误差连同最后提升小于 $1/8$。$g_i$ 的均值至少 $1/2$，非单位处为零，故有单位 $z_*$ 使 $g_i(z_*)\ge1/2$。再取 $n$ 充分大使固定层误差小于 $1/8$。于是在该类的**每个**提升上 $H\ge\pi_n(d)/4$。由 (253)，$H$ 的全部字满足实数约束，得到 (252)，其中 $Q_*=q_i$。

## 2　T104　P 和 F 的回接

用 [XII 第 2 节](../12-Diagnostics/inputs.md) 的逐字反演。为明确覆盖范围，这里核对普通步与偶目标。给定正奇单位 $a$，取固定大 $e$ 使 $r=(2^e a-1)/3\equiv z_*\bmod3^{Q_*}$ 且 $r>(R_0+2B_0+2)a$。可任意加大 $e$，因为 $2$ 模 $3^{Q_*+1}$ 的阶为 $2\cdot3^{Q_*}$，由 $v_3(4^{3^v}-1)=v+1$ 归纳。置 $\ell=\log_2(X/(2r))$，$g_*=2-\log_2 3$。取 $|n-\ell/g_*|\le c\sqrt\ell$ 和唯一整数 $d$ 满足 $\ell-1<d-n\log_2 3\le\ell$，$c>0$ 足够小使 $|d-2n|\le2\sqrt n$。

每个 (252) 的字给一个奇源 $x=(r-B_n)2^d/3^n\in(X/8,X]$。所有中间反演值 $(r-B_i)/A_i$ 为奇整数且大于 $a$，逐层整性来自 $B_i\equiv B_n\bmod3^i$，奇性来自递推 $(2^{e_i}x_{i-1}-1)/3$。不同字由实际轨道唯一读出，不同 $n$ 对应不同首次到达 $a$ 的奇步数 $n+1$。每层至少 $c_0\,2^d3^{-n}\pi_n(d)\gg_a X/\sqrt{\ell}$ 个，累加得 $\gg_a X$。

* 对固定目标 $2^v a$，可预先要求 $e>v$，最后的 $3r+1=2^ea$ 在快捷步和普通步下都会经过 $2^v a$。由此覆盖 [P 的固定正单位目标](https://www.proofatlas.ai/formalizations/positive-lower-density-collatz-predecessors/)，含偶目标。没有声称任一非单位目标也有正比例前驱。
* 取 $a=1$。快捷步数为 $d+e$，普通步要加上 $n+1$ 次奇操作，合计
$$
 d+e+n+1=\frac{3}{\ln(4/3)}\ln x+O(\sqrt{\ln x}+1)<10.46\ln x\tag{257}
$$
对充分大的 $x$ 成立。常数比较可由 $\ln(4/3)=2\sum_{k\ge0}7^{-2k-1}/(2k+1)$ 的前两项验证。这给出 [F 的按时比例](https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/)。要限制在上半区，仍按 [XI 第 5 节](../11-Foundations/conditional.md) 乘以有界的 2 幂并计重数。

**早期条目的回接。** 若存在反例，取其轨道上的一个奇单位，P 使其前驱全体有正下密度。它们都不到 1，目标 1 本身也有正比例前驱，得 T01。对 T03，取 $u\le 2^L/11$ 的 F 成功者。由 $10.46\ln 2<8$，在 $8L$ 前已可到 1。故 $11u$ 在偏移 11 下按时进入目标对，所占整区间比例有固定正下界。代入 [C05 的真实标签下界](../11-Foundations/core.md) 即得正下极限。若限制到上半区，先按上段的有界倍增把 $11u$ 送入所需半区。

J 还保留了随 $M$ 变化的首次奇落点下界和实数乘子，故 XII 及后续针对其他符号和偏移所做的逐项反演可继续使用。仅由 P 或 F 本身不能恢复这些附加限制。
