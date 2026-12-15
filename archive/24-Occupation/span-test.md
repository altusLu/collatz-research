# XXIV　T457　至少两万个层数使完整归一化平方和小于五千分之一

[总览](README.md) · [上界推导](span-bound.md) · [首达时限](clock48.md) · [42 位直方图](square-test.md) · [整数表](checks/span.csv) · [程序](checks/span.py)

使用到 $2^{48}$ 的归纳时限，不需要外部的验证记录。这里直接处理 $x$ 不设上限、$y\ge3$ 不设上限的平方和。记
$$
 N(r;A,B)=\#\{A\le n\le B:\mathcal E_n/n<r\}.
$$
有
$$
 \boxed{\begin{aligned}
 N(0.00020;100000,3700000)&\ge20034,\\
 N(0.00021;100000,3700000)&\ge131700,\\
 N(0.00025;100000,4400000)&\ge493730,\\
 N(0.00030;100000,4400000)&\ge881247 .
 \end{aligned}}\tag{1205}
$$
因 $\mathcal E_n(2^n)\le\mathcal E_n$，同一批层数满足式 (221) 的相应上界。与 [T451](checkpoints.md) 的逐层区间不同，这里不指定见证是哪一步。四项的见证集允许重叠，不能相加。

## 1　时限和中段半径

取 $H_*=2331,R=2^{48}$。前两项用 $h=767,d=16,K=320$，后两项用 $h=842,d=16,K=384$。中段 $h<j\le966$，从 [全部首达格](checks/histogram.csv) 取 $H(x)\ge j$ 的最小起点减一为 $R_j$。每格只需读取最小起点，先对同一时间取最小值，再从长时间向下取累积最小值。程序检查这些半径都不小于 $2^{32}$。

更大的 $j$ 使用
$$
 \boxed{\begin{aligned}
 H_{42}&=966,\quad H_{43}=998,\quad
 H_b=1691+128(b-43)\quad(44\le b\le48),\\
 R_j&=2^{\max\{42\le b\le48:H_b<j\}}\qquad(966<j\le2331).
 \end{aligned}}\tag{1206}
$$
$H_{43}$ 来自 (660) 的分段证明，$H_{42}$ 使用 (1185)。这里的 $H_b$ 是整个 $[1,2^b]$ 的时间上界。较大的 $b$ 无需知道最大值是否真的取到。将 $\sum_{h<j\le2331}R_j^{-1}$ 向上取到分母 $2^{100}$ 的格点即可。

## 2　区间内的整数检验

[程序](checks/span.py) 将每个区间按 1000 个连续下标为一组，最后一组允许不满。对一组 $u\le n\le v$，取
$$
 \boxed{\displaystyle
 q_n=10^{-9}\left\lfloor10^9
          \sqrt{\big(ru-a M(v) A(v)/R-2^{-24}\big)_+}
       \right\rfloor.}\tag{1207}
$$
因为 $A,M$ 都不减，满足 (1204)。最大比值也在各组用 $A(v)$，分母为组内同一个正 $q_n$，零组略去。首项有 $M(T_*)=999424$，且
$\sum q_n>56257260,\ D<52235208,\ S W\max A/q<3644663$。最后除以 $\max q_n$ 时程序保留完整分数，输出列中的整数只供阅读。

复核顺序如下。首两条检查已经保存的旧表与整数归纳。后两条重算平均的上下关系、分段时间表、所有权重及层数。要从头生成全部大表，另用各自的 --replay 选项。

~~~powershell
python -B -X utf8 24-Occupation/checks/clock48.py
python -B -X utf8 24-Occupation/checks/histogram.py
python -B -X utf8 24-Occupation/checks/harmonic.py --report
python -B -X utf8 24-Occupation/checks/span.py --report
~~~

这些不等式与任意有限多个极小密度的假想非主分量仍相容。没有从一个有限区间对 $\liminf$ 作上界。
