# XXIV　T510　每个非主环只取最小点在第 n 层的一列

[总览](README.md) · [整数列](integer.md) · [首访扣除](power-survival.md) · [入口权](four-gate.md) · [同一时钟](one-clock.md) · [高处的列](high-column.md)

取 $g=0.066$，仍用 (1109) 的 $B',\tau',\psi',h'_i,\nu'$。$J_n$ 是 [T147](integer.md) 从 $J_0=1$ 起递推的整数。本页定义的 $D_n$ 与 (385) 的回补方向相反。对 $y\ge3$ 记 $\ell(y)$ 为最小正回返时间，若在 $n$ 步内没有回返无需再查。周期点上一圈的奇输入数记作 $a(y)$。置
$$
 \boxed{\begin{aligned}
 D_n(y)&=\frac{I_{1,n}(y)}y
 =\frac{J_n(y)-1_{\{\ell(y)\le n\}}3^{a(y)} J_{n-\ell(y)}(y)}{2^n y},\\
 \sigma_y(x)&=\min\{j\ge0:T^jx=y\},\qquad \min\varnothing=\infty .
 \end{aligned}}\tag{1364}
$$
不取第二项时不求其下标或幂次。这里 $a(y)$ 专指奇输入**数**，(1322) 中用同一字母表示的乘子在这里写作 $3^{a(y)}2^{-\ell(y)}$。式 (1364) 由 (1322) 得到，分子是非负整数。

## 1　为什么同一层能累计较早的到达

若 $y\in B',\ y\ge3$，有常数一致的比较
$$
 \boxed{\displaystyle
 D_n(y)\asymp\sum_{\substack{x\in B'\\ \sigma_y(x)\le n}}
          h'_{n-\sigma_y(x)}(x)
 \asymp\sum_{\substack{x\in B'\\ \sigma_y(x)\le n}}
    \frac{1_{3\nmid x}+1_{3\mid x}2^{-(n-\sigma_y(x))}}{x}.}\tag{1365}
$$
先取在时刻 $n$ 第一次到 $y$ 的源 $z$。因 $y$ 是入口，$i=\tau'(z)\le n$，且 $x=\psi'(z)$ 满足 $\sigma_y(x)=n-i$。反过来，任何这样的 $z\to x\to y$ 也必首次到 $y$，因为到 $x$ 以前不可能遇到入口 $y$。故中项恰等于这些 $z$ 的倒数总和。首次到达以前没有重复，(399) 给出斜率除以 $y$ 在 $[e^{-0.379}/z,1/z]$ 内。最后一步用 [T421 第 1 节](four-gate.md) 对 (665) 的延伸，单位有 $h'_d(x)\asymp1/x$，非单位只能用偶逆支。比较在 $d=0$ 也成立。

## 2　周期代价

设 $O$ 只取非主环，$m_O=\min O$，沿用 (1359) 的 $A_O(n)$。则对 $1\le k\le n$，
$$
 \boxed{\begin{aligned}
 \nu'(A_O(n))&\ll D_n(m_O),\\
 \mathcal C_n&=\sum_{\ell_O\le n}\frac n{\ell_O} D_n(m_O)^2,\\
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
       &\ll k/n+R_k^{-2g}+\mathcal C_n .
 \end{aligned}}\tag{1366}
$$
环的最小点从不下降到自身以下，故在 $B'$ 内。环上没有 3 的倍数，否则沿唯一偶逆支回溯，无法回来。每个 $A_O(n)$ 中的源在 $n-1$ 步以内必去过该点，(1365)、(1109) 给首行。也可在 $O\cap B'$ 中取 $D_n$ 最小者。末行用 (1359) 第一行及其互异段估计。只需 (1334) 的有限最小值和每个环**两个深度**的整数列，首个深度统一为 $n$，第二个是 $n-\ell_O$。

若有一个固定的额外环，$x=m_O$ 自身就给出 $D_n(m_O)\gg1/m_O$，故 $\mathcal C_n\gg_O n$。若没有额外环，$\mathcal C_n$ 恒为零。每层可用 (1325) 后的整除条件查环。此处没有假设这些有限检查在任意大时限都通过。
