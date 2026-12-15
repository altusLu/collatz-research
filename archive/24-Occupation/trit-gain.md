# XXIV　T476　给极限常数定上界，先扣掉同一余数上更好的前缀

[总览](README.md) · [常数的定义](height-constant.md) · [余段的计数](trit-price.md) · [三进制程序](checks/trit_gain.cpp)

(1249) 的隐常数适合做渐近比较。若要给 $\mathscr C$ 数值区间，需一条保留系数的上界。以下的字一律按正向次序读，用 (1247) 的斜率、阈值和三进制同余。记 $L=\ln(3/2)$。固定两个整数 $1\le H\le K$。

## 1　哪些前缀可以顶替

给长度 $h$ 的非空字 $u$，$h\le H$。允许用另一条字 $q$ 替换它，要求同时满足
$$
 \boxed{\begin{aligned}
 |q|&\le H,\qquad (a(q),|q|)<_{\rm lex}(a(u),h),\\
 \beta(q)&\equiv\beta(u)\pmod{3^{a(q)}},\qquad d(q)\ge d(u),\\
 D_H(u)&=\max_{q\ {\rm 合格}} A(q),\qquad
 G_H(u)=\left(1-\frac{D_H(u)}{A(u)}\right)_+ .
 \end{aligned}}\tag{1262}
$$
字典序先看奇位数。空字合格。每个真末段也合格，因为去掉开头只会提高阈值。同余由仿射拼接直接给出。若 $G_H(u)>0$，则 $u$ 首位必奇，且 $G_H(u)\le 1/3$，对比去掉首位即可。

对任意末段 $v$，$\beta(uv)=A(v)\beta(u)+\beta(v)$，且
$d(uv)=\min(d(v),A(v)d(u))$。因此只要 $uv$ 在给定 $(t,z)$ 合格，$qv$ 就合格。虽然 $q$ 允许比 $u$ 更长，$qv$ 在同一字典序下必然先于 $uv$。这里不能以“先按长度”作为加入候选的规则。

## 2　同一出口只付最大值的增量

置
$$
 \boxed{\begin{aligned}
 U_{h,H}(d)&=2^{-h}\sum_{|u|=h,\ d(u)=d}G_H(u),\\
 V_l(d)&=2^{-l}\sum_{|v|=l}
       \left(L+\min\{\ln d(v),\ln A(v)+\ln d\}\right)_+ .
 \end{aligned}}\tag{1263}
$$
$d$ 在长度 $h$ 的阈值中取遍。则
$$
 \boxed{\displaystyle
 0\le\mathscr C-\mathscr C_K
    \le \frac12\sum_{j>K}
          \min_{1\le h\le H}\sum_d U_{h,H}(d)V_{j-h}(d) .}\tag{1264}
$$

**证明。** 先固定奇步总数上限 $A_0\ge K$，从已有的 $F_K$ 出发，加入所有 $|w|>K,\ a(w)\le A_0$ 且斜率大于 1 的字。因 $|w|<A_0\log_2 3$，这是有限表。按 (1262) 所用的次序加入，同档可任意排列。写 $w=uv,\ |u|=h$。每个竞争者 $qv$ 或已在表内，或斜率至多 1，后者由空字覆盖。因此此字增加的最大值至多 $A(w)G_H(u)$。余数份额乘 $A(w)$ 等于 $2^{-|w|}$，而 $t\in[2/3,1]$ 下的有效对数宽度恰是 (1263) 中的正部。

对长度 $j$ 的全部字一起使用一个切点 $h$。按 $d(u)$ 汇总，两个有限字表的笛卡尔积给出乘积和。每个 $j$ 可选最优切点。增加 $A_0$ 至无穷，与按长度增加有相同上确界，故得结论。这里的乘法来自对所有形式字求和，未对固定正整数的后续位作分布假设。
