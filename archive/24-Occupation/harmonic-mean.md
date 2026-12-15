# XXIV　T452　用连续逆像列的总权作分母，计算平方与总权之比

[总览](README.md) · [逆字斜率](loss.md) · [首达层](time-transfer.md) · [整数核](checks/harmonic.cpp) · [有理复核](checks/harmonic.py) · [16 位表](checks/harmonic16.csv)

只取正号。$\mathscr H_j$ 如 (357)，是所有 $j$ 步逆字的斜率和，区别于倒数和 $P_j$。对整数 $K>d\ge1$ 定义
$$
 \boxed{\begin{aligned}
 (Lf)(y)&=\tfrac12 f(2y)+\tfrac32\,1_{\{y\equiv2\bmod3\}}f((2y-1)/3),
       &\mathscr H_j&=L^j1,\\
 W_K&=\sum_{i=0}^{K-1}\mathscr H_i,
       &W_{k+1}&=1+LW_k,\\
 U_{d,K}&=\left\langle\frac{\mathscr H_d^2}{W_K}\right\rangle,
       &1/K&\le U_{d,K}\le1 .
 \end{aligned}}\tag{1190}
$$
尖括号取共同完整三进制周期的均值。分母包含 1，也包含分子中尚未平方的那列。每列均值为 1，下界由柯西不等式。直接在 $3^{K-1}$ 个格上求和很快失去可行性。以下只保留 $m\ge d$ 位。

## 1　为什么可用三个提升的平均

置 $M=3^m$。给定 $y\equiv r\bmod M$，在充分长的完整周期上求 $1/W_k(y)$ 的条件平均，记为 $u_k(r)$。偶原像 $2y$ 在模 $M$ 的一个类上取平均。奇项存在时，$(2y-1)/3$ 在模 $M/3$ 的一个类上取平均，折到模 $M$ 有三个等量提升。两者不需要相互独立。

对 $a_i>0,c_i>0$，$1/(1+\sum_i c_i/a_i)$ 是各变量不减的凹函数。事实上它等于 $\inf_{\sum_{i\ge0}t_i=1}(t_0^2+\sum_{i\ge1}a_i t_i^2/c_i)$，由柯西及等号条件，故为仿射函数的下确界。由詹森不等式，若 $v_k\ge u_k$，可用
$$
 \boxed{\begin{aligned}
 a&=v_k(2r),\qquad b=\sum_{3z\equiv 2r-1\ (M)}v_k(z),\\
 u_{k+1}(r)&\le\left(1+\frac1{2a}
                 +1_{\{r\equiv2\bmod3\}}\frac9{2b}\right)^{-1},\\
 U_{d,K}&\le M^{-1}\sum_{r\bmod M}\mathscr H_d(r)^2 v_K(r).
 \end{aligned}}\tag{1191}
$$
求和遍历 $z\bmod M$。无奇原像时，含 $b$ 的整项省略。最后一步因为指定低位后 $\mathscr H_d$ 完全确定。这里若先用 $W_K$ 的平均再取倒数，凸性的方向相反。

## 2　只作整数比较

置 $S=2^{29},\ V_1(r)=S$。在 (1191) 里将 $a,b$ 换成用整数组 $V_k$ 得到的 $A,B$，每轮取
$$
 \boxed{\begin{aligned}
 D&=2S+\lfloor S^2/A\rfloor
              +1_{\{r\equiv2\bmod3\}}\lfloor9S^2/B\rfloor,\quad
 V_{k+1}(r)=\left\lceil2S^2/D\right\rceil,\\
 U_{16,512}
 &\le\frac{555862786531391431291089}{3^{16}\,2^{29+32}}
 <0.0056001259 .
 \end{aligned}}\tag{1192}
$$
即 $v_k=V_k/S$。向下取整分母、向上取整最后一步使每步均为上界。表还给出 $U_{16,384}<0.0059713383$。这些是平均量的上界，不能对每一个小末点直接套用。

程序取 $d=m$，以 $q=2^k r\bmod M$ 标识第 $k$ 张表。偶项沿同一下标读取，奇项的三个旧下标满足 $3q'=q-2^k\bmod M$。$q\equiv0\bmod3$ 的整组始终一个值。另用相同坐标把 $2^d\mathscr H_d$ 精确递推到 $d$，这时每次除 3 仍有足够位数，没有取平均的近似。点乘前用 $2^{d-K}$ 在两个下标间换位，按模 $M$ 求逆。每个列分子用 64 位算出并检查小于 $2^{32}$，$9S^2+S^2+2S<2^{64}$，末行总分子小于 $3^{19}2^{29+64}<2^{128}$。$3^{19}$ 也在所用有符号 32 位上限以内。

[小表](checks/harmonic6.csv) 由 Python 按未换坐标的 $r$ 逐行重算，另在极小模数上把未合并的真实倒数逐个相加，核对詹森方向和精确逆路。完整复算用 --replay 指定编译后的程序。
