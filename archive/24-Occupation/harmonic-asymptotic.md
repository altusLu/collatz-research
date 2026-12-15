# XXIV　T458　逆像平方与窗口总权之比的第二项恰为三分之二

[总览](README.md) · [完整周期上的比值](harmonic-mean.md) · [列差消项](rate-weight.md) · [首达窗口](time-transfer.md) · [有限复核](checks/span_check.py)

写 $f_i=\mathscr H_i,\ W_K=\sum_{0\le i<K}f_i$，仍对完整三进制周期取平均。若 $d<K$ 且 $\ln(d+2)/\sqrt{\ln K}\to\infty$，则
$$
 \boxed{\displaystyle U_{d,K}=\frac1K+\frac{2}{3K^2}+o(K^{-2}).}\tag{1208}
$$
尤其允许 $d=\lfloor K^\alpha\rfloor$，$0<\alpha<1$。第二项全部来自 $3\mid y$。若把分子与分母同时限于单位，按**原周期总格数**归一，则
$$
 \boxed{\displaystyle
 \left\langle 1_{\{3\nmid y\}}\frac{(K f_d-W_K)^2}{W_K}\right\rangle=o(1),
 \qquad
 \left\langle 1_{\{3\mid y\}}\frac{(K f_d-W_K)^2}{W_K}\right\rangle
 =\frac{(K2^{-d}-2+2^{1-K})^2}{3(2-2^{1-K})}.}\tag{1209}
$$
这也说明不能把 (1192) 中截到固定十几位后的递推上界直接当作真实渐近式。

## 1　完整周期上的正极限

用无限独立均匀三进制位实现全部完整周期上的平均。只是在取共同周期的极限，不是给实际轨道的后续奇偶位指定分布。按 (666)，$\sum_i\|f_{i+1}-f_i\|_1<\infty$，故几乎处处及一次均值下 $f_i\to f$，且
$$
 \langle f\rangle=1,\qquad 0\le f_i,f\le F=1+\sum_i|f_{i+1}-f_i|,\qquad
 \langle F\rangle<\infty .
$$
若 $3\mid y$，每次只可能取偶原像，$f_i(y)=2^{-i}$。若 $3\nmid y$，则 $f(y)>0$ 几乎处处。确实，由 $f_{i+1}(y)\ge f_i(2y)/2$，零集在乘 2 下向前不变到零测集。乘 2 在单位上保测，故该零集在单位内按测度不变。

给出最后一步的初等理由。模 $3^r$ 的单位在乘 2 下只成一个圈。因为 $4-1=3$，每次把 $4^{3^j}$ 立方，减一后的 3 进阶数恰加 1。故 2 的阶是 $2\cdot3^{r-1}$。任意不变集合在每个单位余数类中的相对份额相同。有限位集合可按测度逼近这里的零集，例如先用 $\{f<\delta\}$ 逼近，再用 $f_i$ 替换 $f$，取 $\delta\downarrow0$ 且避开正质量等值集。因此在单位内该份额等于自身平方。因 $f$ 的积分为 1，零集在单位内只能是零测集。这就有 $W_K/K\to f>0$ 几乎处处于单位。

## 2　不能只把分母换成逐点极限

由每个 $f_i$ 的平均为 1，
$$
 \boxed{\begin{aligned}
 K^2U_{d,K}-K&=\left\langle (K f_d-W_K)^2/W_K\right\rangle,\\
 \left\|\sum_{i=J}^{K-1}\frac{f_d-f_i}{\sqrt{W_K}}\right\|_2
 &\le\sum_{i=J}^{d-1}\sqrt{\eta_i}+K\sqrt{\eta_d},\qquad
 \eta_i=\sum_{r\ge i}\|f_{r+1}-f_r\|_1 .
 \end{aligned}}\tag{1210}
$$
第二行取 $J\le d$。不同下标时 $W_K\ge f_d+f_i$，同一项差为零。于是每项范数平方至多为 $\|f_d-f_i\|_1$，再用三角不等式。由 (666)，$\eta_i\ll\exp(-c\ln^2(i+2))$，$K\sqrt{\eta_d}\to0$。其余尾随 $J$ 一致消失。

固定 $J$ 时，前 $J$ 项限制到单位后各自范数趋零，因为分母趋无穷、分子逐点有界，平方被 $2F$ 支配。先令 $K\to\infty$，再令 $J\to\infty$，得到 (1209) 首式。非单位直接代入，合起来给 (1208)。证明没有用到 $\langle f^2\rangle<\infty$，也没有把倒数移出平均。

**与式 (221) 的距离。** 这给出 (1194) 中在完整周期取平均时可达到的精确系数。它没有对单个指定的正整数给上界，也没有说明尚未到 1 的集合在周期中均匀。即使只换成主项 $1/K$，(1203) 中未知路径的贡献仍须另行控制。
