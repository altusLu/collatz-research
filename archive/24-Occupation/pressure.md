# XXIV　T121　用有限整数不等式约束配对常数

[本轮总览](README.md) · [配对计数](fibres.md) · [有理数核验程序](checks/pressure.py) · [核验摘要](checks/pressure.csv)

对 [式 (301)–(302)](fibres.md) 的 $F_b,\Lambda$，有
$$
 \boxed{\displaystyle
 \tfrac12(1+1/\sqrt3)^2\le\Lambda<1.24493,\qquad
 F_b/2^b\le20\,(1.24493)^b .}\tag{303}
$$
这里是固定快捷步数与高起点块的配对。关于固定奇步数的三进制能量，可对读[第 146 稿第 7 节](https://rstation.ai/problems/collatz/papers/146)。本页用不同的奇步权重，证明只需下列有限平均及 59,049 个有理数比较。该稿的无穷分布定理不作为前提。

## 1　引进一个可选择的权重

令 $p=36602541/10^8$，$q=1-p$。本页 $p,q$ 为辅助参数，与分量密度无关。对周期为 3 的幂的函数，$\langle f\rangle$ 表示一个完整周期上的均值。置
$$
 (Lf)(y)=q f(2y)+3p\,1_{\{y\equiv2\ (3)\}} f((2y-1)/3),\qquad h_b=L^b1 .
$$
若奇原像不存在，第二项省略。按 (300) 展开，
$$
 h_b(y)=\sum_{a=0}^b q^{b-a}(3p)^a m_{b,a}(y).
$$
平方取平均时，对 $a\ge r$，相应有序项为
$q^{2b}(p/q)^{a+r}3^r C_b(a,r)$。因 $p/q\le1,\ 3p^2\ge q^2$，这至少是 $q^{2b}3^{r-a}C_b(a,r)$。所以
$$
 F_b\le q^{-2b}\langle h_b^2\rangle .
$$
只在完整余数周期上取平均。接下来对该平均作加权柯西不等式。

## 2　可重建的有限证书

取 $m=3^9,\ N=3m$，取严格正的 $m$ 周期数组 $g$、$N$ 周期数组 $v$。令 $w=v/g,\ R=(Lg)/g$，并取 $\Theta=1000733/1000000$。所用条件是
$$
 \boxed{\displaystyle
 q(Rv)(x/2)+p(Rv)((3x+1)/2)\le\Theta v(x)
       \quad(x\bmod N).}\tag{304}
$$
这里的除以 2 是乘模 $N$ 的逆元。$Lg$ 只需模 $N$，故所有条件都是有限的。另核对
$$
 \min w>0.189,\qquad
 \langle 1_{\{3\nmid y\}}w\rangle\le(0.8)^2,\qquad
 \langle 1_{\{y\equiv5\ (9)\}}w\rangle\le(0.37)^2.
 \tag{305}
$$

**给出数组的完整构造。** 令 $D=10^{13}$，从长度 1 的数组 $g=(D)$ 开始。若当前长度为 $s$，在模 $3s$ 上将 $g$ 重复三次得到 $u$，同步更新 70 次
$$
 u_{\rm new}(y)=\max\left(10^4,
   \left\lfloor q u(2y)+3p\,1_{\{y\equiv2\ (3)\}} g((2y-1)/3)\right\rfloor\right).
$$
把 $g$ 换成最后的 $u$。做 9 轮，得到所需 $g$。再在模 $N$ 上从 $v\equiv D$ 开始，以 $\widehat R=\lceil DR\rceil/D$，同步更新 48 次
$$
 v_{\rm new}(x)=\left\lfloor q(\widehat Rv)(x/2)+p(\widehat Rv)((3x+1)/2)\right\rfloor .
$$
这些步骤只用于找数组。[程序](checks/pressure.py) 另用有理数从头计算真实 $R$，检查两个数组正性及 (304) 全部 59,049 行。最大比值出现在 $x=36967$，小于 $1.000733$。校验 (305) 的两个平均时每项先向上舍入到 $10^{-6}$。精确最大比值与数组摘要见[表](checks/pressure.csv)。

## 3　从有限证书推出全层结论

对任意 3 幂周期函数 $f$，由柯西不等式 $(Lf)^2\le (Lg)L(f^2/g)$。均值下 $L$ 的伴随为 $L^*z(x)=q z(x/2)+p z((3x+1)/2)$。特别是第二项从三分之一的输出类换元，系数 3 消失。故
$$
 \langle w(Lf)^2\rangle
 \le\left\langle\frac{f^2}g L^*(Rv)\right\rangle
 \le\Theta\langle wf^2\rangle .
$$
为控制前因子，将 $h_b$ 在 $3\nmid y$ 上的部分记为 $t_b$，其余处 $h_b(y)=q^b$，因这些点没有奇原像。于是
$$
 t_{b+1}=Lt_b+3p q^b 1_{\{y\equiv5\ (9)\}} .
$$
上式奇原像被 3 整除的条件恰为 $2y-1\equiv0\pmod9$。令 $\|f\|_w=\langle wf^2\rangle^{1/2}$。由 (305) 逐步相加，
$$
 \|t_b\|_w\le\Theta^{b/2}\left(0.8+3\cdot0.37\sum_{j\ge0}p q^j\right)
 =1.91\,\Theta^{b/2}.
$$
因此 $\langle h_b^2\rangle\le\Theta^b(1.91^2/0.189+1/3)<20\Theta^b$，而 $\Theta/(2q^2)<1.24493$。这就证明了 (303)。

**适用范围。** 若 $X=2^b H$，则 (301) 给 $\sum_y P_{b,>X}^2\le40(1.24493)^b/X$。在 $X\ge2^b$ 时这是有明确常数的指数小量。不能把 $H$ 取为 0 使用。临界尺度 $X\asymp e^{d_0 b}$ 远小于 $2^b$，要用 [T117–T119](window.md) 的另一种方法。
