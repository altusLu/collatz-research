# XXIV　T285　经过全程筛选的最小正代表及其后续奇偶字的联合分布

[总览](README.md) · [前缀消项](ballot-wall.md) · [短延长](ballot-extension.md) · [逆权的平均](ballot-shell.md)

取 [T284](ballot-wall.md) 的 $\mathcal W_n,\rho,N_n$。令 $b(w)\in[1,2^n]$ 是产生该前缀的唯一最小正代表，$y(w)=T^n b(w)$。**下文计算的就是这些整数，并未对同一类补上一批均匀高位。** 令 $\eta_n=C_\rho\exp[-c_\rho\ln^2(n+2)]$。

若 $0\le h\le n^{1/3}$，$\ell\ge0$ 为整数，$u\bmod3^h,\ v\bmod2^\ell$ 任意，$I\subset[0,1]$ 为任一实区间，$|f|\le1$ 可依赖 $a_n$ 和最初 $\lfloor n^{1/3}\rfloor$ 位正向字，则
$$
 \boxed{\displaystyle
 \left|\frac1{N_n}\sum_{w\in\mathcal W_n} f(w)
  \left(1_{\{b/2^n\in I,\ b\equiv u\ (3^h),\ y\equiv v\ (2^\ell)\}}
                           -\frac{|I|}{3^h2^\ell}\right)\right|
       \le\eta_n .}\tag{735}
$$
$y\bmod 2^\ell$ 等价于后续指定的 $\ell$ 位奇偶字。误差是**单格绝对误差**。当 $\ell$ 太大时不能除以 $2^{-\ell}$，也不能据此声称任意长后段独立。

## 1　最小正代表的进位

固定 $a=a_n$，置 $Q=3^a,\ L=3^{a+h}$，把 $R=R(w)$ 同时当实数和三进制余数，写
$$
 U=[R]_L=qQ+r,\qquad 0\le r<Q,\quad0\le q<3^h .
$$
这里方括号取最小非负代表。若正向的 1 位于 $t_1<\cdots<t_a$，由 $j>\rho t_j$ 得
$$
 0\le R/Q=\sum_{j=1}^a 2^{t_j-1-n}3^{-j}
 \le 2^{-n-1}\sum_{t=1}^n 2^{(1-\lambda\rho)t}
 \ll_\rho 2^{-\lambda\rho n}.
$$
记右端的统一上界为 $\zeta_n$。对大 $n$ 有 $\zeta_n<1$。由 $R<y\le Q+R$ 及 $y\equiv r\bmod Q$，得精确公式
$$
 \boxed{\displaystyle
 \delta=1_{\{r\le R\}},\qquad
 y=r+\delta Q,\quad \frac b{2^n}=\frac rQ+\delta-\frac RQ,\quad
 b\equiv 2^n(\delta-q)\pmod{3^h}.}\tag{736}
$$
最后一项在 $Qb=2^n(y-R)$ 中先用模 $3^{a+h}$ 同余，再除以 $Q$。特别是判断 $b$ 的低三进制位需要 $R$ 在第 $a$ 位以上的数字，不能取 $R$ 的低 $h$ 位代替。

暂且排除 $r/Q\le\zeta_n$ 及 $r/Q$ 与 $I$ 的端点距离不超过 $\zeta_n$ 的字。其余字的三个条件等价于
$$
 q\equiv-2^{-n}u\bmod3^h,\qquad r/Q\in I,\qquad r\equiv v\bmod2^\ell .
$$
这在模 $L$ 上只是**一个**公差为 $2^\ell$ 的有限等差数列，长度为 $Q|I|/2^\ell+O(1)$。排除的边界字可单独取 $h=\ell=0$，只估计 $r$ 在至多三个短区间中的个数。下节的余数估计本身不需要事先排除这些字，所以没有循环论证。

## 2　小模数的频率不必用消项

对任意模 $L$、公差与 3 互素、无重复的有限等差数列 $E$，以
$$
 \widehat{1_E}(\xi)=L^{-1}\sum_{t\in E}e_L(-\xi t)
$$
作归一化。对全部频率的绝对和为 $O(1+\ln L)$。这是因为乘公差只是频率置换，等比和上界为 $\min(\#E,1/(2\|\xi/L\|))$，对非零频率求调和和即可。令 $k_0=\lceil n/4\rceil$。非零且约分后模数不超过 $3^{k_0}$ 的频率有
$$
 \sum_{0\ne\xi:\ 3^{a+h-k_0}\mid\xi}
        |\widehat{1_E}(\xi)|\ll (1+k_0)\frac{3^{k_0}}{L}.
$$
确实，整段每经过 $3^{k_0}$ 项就是一个完整周期，在非零频率上消去；只对余下不足一个周期的数列作上一估计，再改分母。因 $a>\rho n>n/2$，此式指数小。空数列直接忽略。

其余频率约分后正落在 (734) 允许的深度范围。对每个 $a$ 先把该层的傅里叶误差相加，再按 (733)–(734) 求和，得到 $U\in E$ 的加权占比与其零频率 $\#E/L$ 所给主项之间的误差至多 $\eta_n$。用同样的估计处理 $h=\ell=0$ 的边界，付 $O(\zeta_n+3^{-\rho n}+\eta_n)$。这证明 (735)，区间的开闭端点也可互换。
