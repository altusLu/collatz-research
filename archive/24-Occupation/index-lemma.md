# XXIV　T154　所需的有理点指数引理

[总览](README.md) · [用于两个素数](two-primes.md) · [原间距问题](../23-Internal/separation.md)

这是经典 Roth 引理在本项目所需的序列形式。广义朗斯基行列式的思路可对照 [Princeton 讲义第 15 章](https://web.math.princeton.edu/mathlab/jr02/diophantine.pdf#page=142) 以及 [Wronskians and Roth's rational-point lemma 第 1–2 节](https://kokunoyumeto.github.io/open-math-courses-public/courses/TR-TRANS/TR-TRANS-11.html)。下文给出全部推导。使用渐近量可以避免调用带显式参数的版本。

## 1　命题和指数的运算

固定正整数 $m$。以下各量可随序号变化，极限均沿同一条序列。令 $z_i=x_i/y_i\in\mathbb Q$ 为最简表示，
$h_i=\ln\max(|x_i|,|y_i|)$。假设
$$
 h_1\to\infty,\qquad h_{i+1}/h_i\to\infty,\qquad
 d_i h_i/T\to1\ (1\le i\le m)
 \tag{406}
$$
其中 $d_i\ge1$ 为整数，$T>0$。设非零整数多项式 $P$ 在第 $i$ 个变量的次数至多 $d_i$，系数绝对值之和为 $\|P\|$，且 $\ln\|P\|=o(T)$。记 $\partial^{[j]}$ 为除以各个阶乘的偏导数，故对整数多项式仍取整数系数。则
$$
 \boxed{\displaystyle
 \operatorname{ind}_{d,z}(P):=
 \min_{\partial^{[j]}P(z)\ne0}\sum_{i=1}^m j_i/d_i=o(1).}\tag{407}
$$
$T\to\infty$，$\sum_i d_i=o(T)$，$d_{i+1}/d_i\to0$ 都由 (406) 得出。未要求各变量的实际次数都接近 $d_i$。

把 $P(z+X)$ 展开，指数就是非零项中最小的加权次数。零多项式的指数视为无穷。加法取下界为两者的较小者。乘法严格相加，因为两项的最低加权齐次部分相乘非零。作一次 $\partial^{[j]}$ 至多损失 $\sum j_i/d_i$，并且指数不会低于零。将所有 $d_i$ 乘同一正整数 $r$，指数就除以 $r$。

## 2　一个变量

若 $P$ 在 $x/y$ 的重数为 $a$，则 $P=(yX-x)^a Q$，$Q$ 为整数多项式。确实这个因子是本原的，若有理商有分母，清除最小公分母后模一个分母素数，两非零多项式的积将等于零。首项系数是 $y^a$ 的倍数，最低次非零项系数是 $x^a$ 的倍数（$x=0$ 时只用 $|y|=1$）。故 $\ln\|P\|\ge a h$。由 (406) 得 $a/d=o(1)$。

## 3　分离最后一个变量

记 $X'=(X_1,\ldots,X_{m-1})$，$Y=X_m$。在有理数域取最短分解
$$
 P(X',Y)=\sum_{j=1}^r A_j(X')B_j(Y).
$$
按 $Y$ 的幂展开可知 $1\le r\le d_m+1$。两组各自线性无关，否则可缩短。可在原次数范围的单项式空间内对系数矩阵作消元取得分解。

以下说明能选出 $r$ 个多重指标 $i_a$，$|i_a|\le r-1$，使
$\det(\partial^{[i_a]}A_j)$ 非零。先看单变量中任意 $r$ 个线性无关多项式。通过列变换把首项次数化为互不相同的 $l_j$，用第 $0,\ldots,r-1$ 阶除阶乘导数作各行。最高总次数项的系数除去各首项系数后为
$\det(\binom{l_j}{a})_{0\le a<r,1\le j\le r}$。各行是依次 $0,\ldots,r-1$ 次、首项非零的多项式在不同点的值，所以行列式非零。对多变量的 $A_j$，取大于各单变量次数的整数 $b\ge2$，沿曲线 $(t,t^b,t^{b^2},\ldots)$ 代入。不同单项式变成不同次幂，故仍线性无关。曲线代入后的每一阶导数行是原偏导数行在曲线上的线性组合，各行的偏导总阶不超过该阶。由单变量结果与行列式的多线性，至少一组偏导行给出非零多项式。这里没有断言它在给定有理点的值非零。

取该组行，另取 $Y$ 的 $b=0,\ldots,r-1$ 阶为列。矩阵乘法给出
$$
 W=\det\big(\partial^{[i_a]}_{X'}\partial^{[b]}_Y P\big)_{a,b}
   =\det(\partial^{[i_a]}A_j)\det(\partial^{[b]}B_j)\ne0 .
 \tag{408}
$$
第二因子可取转置。$W$ 是整数多项式，各次数至多 $r d_i$。由二项式系数界和行列式展开，
$$
 \|W\|\le r!\,(2^{\sum d_i}\|P\|)^r,\qquad
 \ln\|W\|=o(rT).
$$
最后一步用 $\ln r\le\ln(d_m+1)=o(T)$，允许 $r$ 增长。对 $W$ 取一个非零的 $Y$ 系数得到整数多项式 $U(X')$，再取一个非零的 $X'$ 单项式系数得到整数多项式 $V(Y)$。由 (408)，它们分别是两个因子的非零常数倍，且各自系数范数至多 $\|W\|$。这样无需对最短分解中的有理分母作任何估计。

## 4　指数不能保持为正

对 $U,V$ 分别用 $m-1$ 变量归纳假设和第 2 节，次数参数改为 $rd_i$，尺度为 $rT$。(406) 仍成立。由乘法性质，
$$
 \operatorname{ind}_{d,z}(W)=o(r).
$$
反之若沿某子列 $\operatorname{ind}_{d,z}(P)\ge\sigma$，可取 $0<\sigma\le1$ 固定。在每个矩阵元上，前 $m-1$ 个变量的导数损失至多
$(r-1)/d_{m-1}\le d_m/d_{m-1}=o(1)$，充分晚时小于 $\sigma/4$。第 $b$ 列还要扣 $b/d_m$，于是行列式的指数至少为
$$
 \sum_{b=0}^{r-1}\big(3\sigma/4-b/d_m\big)_+
 \ \ge\ \sigma^2 r/16 .
$$
确实 $b\le\sigma d_m/4$ 的列至少有 $\min(r,\lfloor\sigma d_m/4\rfloor+1)\ge\sigma r/8$ 个，每列至少 $\sigma/2$。保留正部很重要，直接把全部导数阶数相加再扣可能得到负数。矛盾即证 (407)。
