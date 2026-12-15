# XXIV　T130　高处同步碰撞的相位限制

[本轮总览](README.md) · [倒数和常数](reciprocal.md) · [周期界](cycles.md) · [第一个频率](harmonic.md)

仍取 $h=\ln3$，$\omega_r=2\pi r/h$，$r\in\mathbb Z$。定义
$$
 P_{n,r}(y)=\sum_{T^n x=y}x^{-1+i\omega_r},\qquad P_{n,0}=P_n.
$$
此处第二下标是频率。$r=1$ 时每个源的绝对值仍是 $1/x$，但在任一连续整数区间上 $\sum x^{-1+i\omega_1}=O(1)$。这是同相应积分比较，导数绝对值可积，积分的原函数为 $x^{i\omega_1}/(i\omega_1)$。只在未分末点时可以这样消项。

## 1　逐个原像上的算术关系

记 $\Delta_n(x)=\sum_{0\le j<n,\ T^j x\ {\rm 奇}}\ln(1+1/(3T^j x))$。若 $T^n x=y$ 则
$$
 \ln x=n\ln2+\ln y-A_n(x)h-\Delta_n(x).
$$
因此
$$
 \boxed{\displaystyle
 e^{-i\omega_r(n\ln2+\ln y)}P_{n,r}(y)
 =\sum_{T^n x=y}\frac{e^{-i\omega_r\Delta_n(x)}}x .}\tag{332}
$$
设 $R=2^p$，在只用 $p=40$ 时取 $\delta=0.366$，用 $p=48$ 时取 $\delta=0.260$，两档都在 [式 (328)](reciprocal.md) 内。若 $x,z$ 同步到同一点，两条路在到达前各自没有重复且所有输入大于 $R$，则
$$
 \boxed{\quad \operatorname{dist}(\ln(x/z),h\mathbb Z)\le\delta .\quad}\tag{333}
$$
因两项修正都在 $[0,\delta]$，这里没有多余因子 2。两条路径之间可以提前相遇。比如 $x\in[X,1.1X]$，$z\in[2X,2.2X]$，有 $\ln(3/2.2)>0.26$ 和 $\ln(2/1.1)>0.26$，故 $p=48$ 时不可能碰撞。该排除在所有时长上同时成立。

令 $L_R=\bigcup_{x\le R,\ j\ge0}\{T^j x\}$，由 [低区逐点验证](cycles.md) 它是有限集。若末点 $y\notin L_R$ 非周期，那么每一条到它的路径都满足上述两项要求。若路径中发生过重复，之后的任何新末点只能在环上。于是对 $r=1$，
$$
 \Re\!\left(e^{i\omega_1(\delta/2-n\ln2-\ln y)}
                       P_{n,1}(y)\right)
 \ \ge\ \cos(\pi\delta/h)\,P_n(y).
$$
这给出统一的**非周期平方和上界**
$$
 \boxed{\displaystyle
 \mathcal E_n^{\rm off}\le
 \sec^2(\pi\delta/h)\sum_{y\ge3}\frac{|P_{n,1}(y)|^2}{r_n(y)}+O_R(1).
 }\tag{334}
$$
因为非周期点 $r_n(y)=1$，有限的 $L_R$ 中非周期点按 [式 (212)](../22-Balance/transport.md) 贡献有界。只取 $3\le y\le 2^n$ 时，两端可同时限制在该区间。$\delta<h/4$ 时系数严格小于 2。对其他额外环上已绕圈的源，(333) 的假设可能失效，故没有把整个 $\mathcal E_n$ 放在 (334) 左边。

## 2　逃逸分量的相位极限

对逃逸分量 $C$，每个 $x\in C$ 有
$$
 \delta(x)=\lim_n\Delta_n(x),\quad
 B(x)=x e^{\delta(x)}=\lim_n 2^n T^n x/3^{A_n(x)},\quad
 B(Tx)=3^{1_{\{x\ {\rm 奇}\}}}B(x)/2 .
$$
由 (328)，$0\le\delta(x)\le\delta$。固定 $b\in C$，若 $T^i x=T^j b$，置 $\chi_C(x)=j-i$。无重复保证定义唯一，$\chi_C(Tx)=\chi_C(x)+1$。写 $\lambda_r=e^{i\omega_r\ln2}$，则
$$
 \lambda_r^{\chi_C(x)}=(B(b)/B(x))^{i\omega_r}.
$$
下列均值存在
$$
 p_{C,r}=\lim_{X\to\infty}\frac1X
          \sum_{\substack{x\le X\\x\in C}} e^{-i\omega_r\delta(x)},
 \qquad p_{C,0}=q_C,\qquad
 \boxed{\cos(\pi\delta/h)\,q_C\le |p_{C,1}|\le q_C.}\tag{335}
$$

**存在性。** 在 $C$ 以外把被平均的函数 $F$ 延为零。沿一步有 $|F(Tx)-F(x)|\le|\omega_r|/(3x)$。在 [T78 式 (167)](../21-Clock/renewal.md) 的左右端检验 $F$，除概率 $O(2^{-u/4})$ 的小起点以外，缓冲段每个状态至少为 $2^{u/2-O(1)}$。将 $F$ 从各端点按实际轨道退回各自源，额外误差 $O_r(u2^{-u/2}+2^{-u/4})$。因此实部、虚部的平均满足 [T79](../21-Clock/renewal.md) 同一更新式，余项对每个固定幂次都可积。其积分比较和从两个非公度平移到点态极限的论证只用该更新式与有界性，故两部都有极限。最后把复平面上实际相位区间的中点转到正实轴，即得 (335)。$r$ 变大时不主张同一下界。

**可分辨的差异。** 第一频率在每个固定额外环上随绕圈转动，因为 $2^l\ne3^a$。逃逸时总转角被 (328) 控住，不能在这一频率上完全消项。[下页](harmonic.md) 把这个区别转为所有分量一起求和的极限。起点的原始相位、末点的相位和乘积修正三者须同时保留。
