# XXIV　T379　只读末点余数的原量上界，带显式双侧误差

[总览](README.md) · [完整余数表](harmonic-residues.md) · [原像外尾](interval.md) · [原式](../22-Balance/limits.md)

这一页只用有限计数，不用入口定理或三进制消项。取 $n\ge1$，$M\ge4096$ 为整数，令 $\mathcal P_M$ 为 $\sqrt M<p\le M$ 的所有素数。用 (963) 定义的原始倒数表 $R_{n,p}$，**整列**删去 1、2 两个余数。记
$$
 F_{n,p}=\sum_{r\bmod p,\ r\ne1,2}R_{n,p}(r)^2,\quad
 h=1+n\ln2,\quad e_n=\sqrt2\,(\sqrt3/2)^{n/2}.
$$
下列误差没有未指定常数。
$$
 \boxed{\displaystyle
 \frac1{\#\mathcal P_M}\sum_{p\in\mathcal P_M}
       |F_{n,p}-\mathcal E_n|
    \le 2h e_n+e_n^2+\frac{8 h^2\ln(2\cdot3^n)}{M}.}\tag{981}
$$
把绝对值移到平均外，右边仍是双侧误差。特别地，
$$
 \boxed{\begin{gathered}
 M/n^2\longrightarrow\infty\quad\Longrightarrow\quad
 \frac{\mathcal E_n}{n}
      =\frac1{n\,\#\mathcal P_M}\sum_{p\in\mathcal P_M}F_{n,p}+o(1),\\
 [\text{式 (221) 消失}]\quad\Longleftrightarrow\quad
 \liminf_n\frac1{n\,\#\mathcal P_M}\sum_{p\in\mathcal P_M}F_{n,p}=0
 \quad\text{在上述模数范围内}.
 \end{gathered}}\tag{982}
$$
可用 $M=\max(4096,\lceil n^2\ln(2+n)\rceil)$，也可把均值换成中位数，误差上界乘 2 即可。单个任意指定的模数没有这种保证。不应因为每个模数只需 $O(\ln n)$ 位，就认为枚举所有起点也只需多项式时间。

## 1　回到正整数而不做回访截断

取 $P_n^0(y)$ 仅计 $x\le2^n$，$E^0=\sum_{y\ge3}P_n^0(y)^2$。每个目标至多有 3 个两步原像。若有奇原像则目标模 3 为 2，偶原像模 3 为 1，后者只能再有一个原像。若无奇原像则两步前至多两个。于是每个目标的 $n$ 步原像至多 $2\cdot3^{\lfloor n/2\rfloor}$ 个。柯西不等式得
$$
 \boxed{\displaystyle
 \|P_n-P_n^0\|_2^2
 \le 2\cdot3^{\lfloor n/2\rfloor}\sum_{x>2^n}x^{-2}
 \le e_n^2,\qquad 0\le\mathcal E_n-E^0\le2h e_n+e_n^2.}\tag{983}
$$
因为 $\|P_n^0\|_2\le h$。这一项也可用来改进 (968) 中截掉高源的常数误差。

## 2　同时核算误并和误删

令 $k=\lfloor M/2\rfloor$。由 $\binom{2k}k\ge4^k/(2k+1)$，每个素数在二项式中的指数不超过 $\lfloor\log_p(2k)\rfloor$，故
$$
 \#\mathcal P_M\ge
 \frac{(M-1)\ln2-\ln(M+1)}{\ln M}-\sqrt M
 \ \ge\ \frac{M}{2\ln M}.
$$
指数上界由对每个 $p^j$ 作阶乘整除计数，相减后每项为 0 或 1。末个不等式在 4096 成立，其后 $\ln(M+1)/M$ 和 $\ln M/\sqrt M$ 都不增。于是任一非零 $|D|\le 2\cdot3^n$ 被这些素数整除的比例至多 $4\ln(2\cdot3^n)/M$。

所有 $x\le2^n$ 的末点 $y=T^n x$ 满足 $y+1\le(3/2)^n(x+1)\le2\cdot3^n$。对每一有序源对，若两末点不同，只有 $p\mid y-y'$ 才可能误并。若相同且 $y\ge3$，只有 $p\mid y-1$ 或 $p\mid y-2$ 才可能误删。任何一端实际为 1、2 时两种计数都不给分。将这两种误差中较大的比例乘全部源对倒数和上界 $h^2$，再用 (983)，得到 (981)。对中位数，至少一半的项在同侧且离 $E^0$ 或 $\mathcal E_n$ 不小于中位数的偏差，故多付因子 2 足够。

这里还需要证明的是去掉两列后的余数碰撞确实只有 $o(n)$。控制误并与误删不能排除真正的相同末点。
