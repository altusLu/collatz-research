# XXIV　T277　用两个方向的有限字直接上界式 (221)

[总览](README.md) · [有限时钟比较](tilted-time.md) · [投影和环均值](deficit-square.md) · [一层版本](barrier-one.md) · [有限核验](checks/ladder.py)

记 $a_j^+(b)$ 为实际正向 $j$ 步的奇输入数。对目标 $b$ 的每个逆字 $e$，记 $a_j^-=\sum_{i\le j}e_i,\ A_j=3^{a_j^-}2^{-j},\ R_j=\sum_{i\le j,\ e_i=1}A_i/3$。本页所需的单个有限数是
$$
 \boxed{\displaystyle
 \beta_m=
 \sum_{\substack{128<b\le2^m\\3^{128a_j^+(b)}>2^{127j}\ (1\le j\le m)}}
 \ \sum_{\substack{e\in\{0,1\}^m,\ b\equiv R_m\bmod3^{a_m^-}\\
               3^{128a_j^-}<2^{127j}\ (1\le j\le m)}}
              \frac{A_m}{b-R_m} .}\tag{716}
$$
定义只用有限字、整数幂、同余和正有理数。正向字是给定 $b$ 的实际低位决定的唯一字。不能把内外两层各取一次完整周期平均再相乘。$3\mid b$ 的部分若删去，只损失 $O(2^{-m})$，因这时只剩全偶逆字并可用 (709)。

## 1　按比例重排，每个未达层只算一次

令 $d=\tfrac12\log_2(4/3),\ \alpha=1-1/(128d)$，$m_j=\lceil (j+1)/\alpha\rceil$，$b_j=\beta_{m_j}$。由 $j+1\le \alpha m_j<j+2$ 及 $H$ 为整数，$S(\alpha m_j)=s_j$。$m_j$ 严格递增，故 (715) 给出 $\sum_{j\ge1}|s_j-b_j|<\infty$。再由 (679)，$\sum_{j\ge1}|d_0-h_{j+1}-b_j|<\infty$。取 $\ell_*=102225496$，则有
$$
 \boxed{\begin{aligned}
 \mathcal E_n(2^n)\le\mathcal E_n
 &\le C+\sum_{j=1}^n b_j^2+
   \min\left\{\frac{(\sum_{j=1}^n b_j+C)^2}{\ell_*},
       C n^{-1/10}\left(1+\sum_{j=1}^n b_j\right)^{21/10}\right\}.
 \end{aligned}}\tag{717}
$$
证明为在 (681)–(683) 的证明中用 $b_j$ 代替 $s_j$。两列一致有界，未减均值前的投影平方误差为 $O(1)$，额外环的总质量不超过 $n z+O(1)\le\sum_{j\le n} b_j+O(1)$。若无额外环，整个最小值项可删。$\ell_*$ 只在数值分母上用到低区与环长核验，不使用它时可取 1。

## 2　只用一个远短于 $n$ 的层

令 $\eta_m=C\exp[-c\ln^2(2+m)]$。由 (715) 对 $j+1\ge\alpha m$ 取 $a=j+1-\alpha m$，更早的 $s_j$ 直接用 $d_0$，于是
$$
 \sum_{j\le n}s_j^2\le n(\beta_m+\eta_m)^2+C(m+1),\qquad
 z\le\beta_m+\eta_m .
$$
取 $m=m(n)=\lceil 2^{(\log_2(n+2))^{2/3}}\rceil$。此时 $m=n^{o(1)}$ 且 $n^2\eta_m=O(1)$。因此
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le \beta_m^2+\frac{C(1+m)}n+
   \min\left\{\frac{(n\beta_m+C)^2}{\ell_* n},\
                                    Cn\beta_m^{21/10}\right\},\\
 \beta_m&\to z=\tfrac12\ln(4/3)(1-p),\\
 [\text{式 (221) 消失}]&\iff \liminf_{m\to\infty}\beta_m=0
                   \iff \liminf_{m\to\infty}D_m(128)=0 .
 \end{aligned}}\tag{718}
$$
第二个回访上界用 $(u+v)^{21/10}\ll u^{21/10}+v^{21/10}$，将误差放进 $C(1+m)/n$。最后一行由 (708)–(711) 及 T110。若出现趋零子列，$z=0$，从 (708)、(710)、(711) 先排除额外环，再删去最小值项。不能只因 $\beta_m\to0$ 就断言 $n\beta_m^{21/10}\to0$。

## 3　尚差的上界

(709) 已控制所有随 $m$ 逃向无穷的候选 $b$ 的倒数尾，(710) 已控制逆字深度的误差。仍缺的是**正向字的最小正代表**。每个固定 $b>128,\ 3\nmid b$ 若其前 $m$ 位对任意大的 $m$ 都通过同一条直线，(710) 会给它一个永久正权。仅计通过的全部字数、仅估计完整余数周期均值或只证远端尾小，均不能去掉这样的单点。因此本页建立了消失所需的上界和精确极限，未证明这个极限等于零。
