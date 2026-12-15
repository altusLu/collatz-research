# XXIV　T502　同一串有理数在实数和二进数中的极限必须分开处理

[总览](README.md) · [最小值](minimum-slope.md) · [选定的射线](minimum-orbit.md) · [整数核验](checks/powers.py)

[López 与 Stoll 的预印本](https://arxiv.org/abs/2101.12747) 研究了从奇偶字反演的级数和实数轨道。这里保留可直接证明的有限同余与实数收敛条件。[原文第 7 页式 (15) 后及第 29 页定理 1 的证明](https://arxiv.org/pdf/2101.12747) 涉及从实数域的无理性推断相应二进数的非周期性。下文说明直接换域需要额外的算术论证。本库不使用该推断，也没有从下面的通用例子断言该文在受限字类上的结论为假。

## 1　对正号可以走到哪里

设 $x$ 为逃逸正整数，将奇输入的下标从小到大记为 $d_0,d_1,\ldots$，从 0 计步。写
$$
 \boxed{\begin{aligned}
 b_n&=\sum_{d_i<n}2^{d_i}/3^{i+1},\qquad
            x+b_n=2^nT^n x/3^{a_n(x)},\\
 \lim_{\mathbb R} b_n&=\lambda(x)-x>0,\qquad
 \lim_{\mathbb Z_2}b_n=-x .
 \end{aligned}}\tag{1340}
$$
第一行是 (1334)。由 (1283)，全部轨道的奇输入修正可和，给实数极限。分母始终是奇数，有限恒等式直接给二进制同余。级数在实数域收敛给出比逐项趋零更强的临界约束。令 $\sigma=1-0.062605$，对每个 $p>\sigma$ 都有
$$
 \boxed{\begin{aligned}
 \sum_{j\ge0}\left(2^j/3^{a_j(x)}\right)^p&<\infty,\\
 \#\{j\ge0:\ a_j(x)\ln3-j\ln2\le u\}
       &\ll (1+\lambda(x)e^u)^\sigma .
 \end{aligned}}\tag{1341}
$$
事实上 $T^j x=\lambda_j(x)3^{a_j}/2^j$，$\lambda_j\le\lambda(x)$，按 (1283) 数不重复的状态。特别有 $a_j\ln3-j\ln2\to+\infty$。若 $B\ge2$，在 $0\le j<B$ 中低于 $(1/\sigma-\epsilon)\ln B$ 的次数至多 $O_x(1+B^{1-\sigma\epsilon})$，任意固定 $\epsilon>0$ 均可。这里没有推出斜率的线性增长，也没有证明它不能线性增长。

## 2　同余逐层稳定，加上单调实收敛，仍不足以互推有理性

取 $u_n=\lfloor(1+\sqrt5)(3/2)^n\rfloor-2$，$u_0=1$。令 $c_n=2u_{n+1}-3u_n$。则有完全显式的例子
$$
 \boxed{\begin{aligned}
 c_n&\in\{1,2,3,4\},\qquad
 b'_n=\sum_{i<n}c_i\,2^i/3^{i+1}=2^nu_n/3^n-1,\\
 \lim_{\mathbb R}b'_n&=\sqrt5,\qquad
 \lim_{\mathbb Z_2}b'_n=-1 .
 \end{aligned}}\tag{1342}
$$
取整以前的数记为 $z_n$。由 $z_{n+1}=3z_n/2$，得 $c_n=2+3\{z_n\}-2\{z_{n+1}\}$，是严格介于 0 和 5 之间的整数。逐项相消得有限式，取两处极限即可。右端实数极限无理，但相容余数给出一个普通整数。把所有符号反过来，则实数极限为负无理数，二进数极限为正整数。

这个例子的数字 $c_n$ 允许大于 1，绝非一条 $3x+1$ 奇偶字。它只是否定一种过于宽泛的推理。要利用 (1340)，还须真正用到每个位置只能有一次奇输入、分母的指数必须跟随此前奇步数，以及每个前缀给出实际整数后继。对 (1338) 中的选定起点，还可以附加全体逆字上的竞争条件。一个实数极限无理本身不给 (1336) 所需的上界。
