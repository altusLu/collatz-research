# XXIV　T386　实际最低点的两侧，各有一个逐整数的估计

[总览](README.md) · [斜率新低列](record-pressure.md) · [高起点指数](source-exponent.md) · [原像间隔](interval.md)

对 $x\ge1$，用 $A_t(x)$ 表示前 $t$ 步的奇输入数。取 $0<p\le1/2,\ q=1-p$，定义有限乘积
$$
 W_p(x,t)=(2p)^{A_t(x)}(2q)^{t-A_t(x)} .
$$
对 $0\le t\le n$，若 $T^t x=z$ 为整段 $T^i x,\ 0\le i\le n$ 的最低值，且是**第一次**取到它，则
$$
  T^i x>z\quad(0\le i<t),\qquad T^j z\ge z\quad(0\le j\le n-t).
$$
这两组条件也充分。只要乘子新低列的上界就能处理前一组，后一组可直接作整数计数。

## 1　第一次取到最低值的前段

定义
$$
 H_{t,p}(z)=\sum_{\substack{T^t x=z\\T^i x>z\ (0\le i<t)}}
                              \frac{W_p(x,t)}x .
$$
则一致于全部正整数 $z$，
$$
 \boxed{\displaystyle
 H_{t,p}(z)\le e^{o_p(t)}/z,\qquad H_{0,p}(z)=1/z .}\tag{1004}
$$
对每个非空末段，真实末端 $z$ 低于段首，仿射偏移非负，所以该段斜率严格小于 1。因此整字属于 (1000) 的 $\mathcal R_t$。且在首次命中 $z$ 前无重复点，否则不可能首次到达。写 $A=3^{A_t(x)}/2^t$，则
$$
 0\le\Delta=\ln(z/(Ax))
      \le\frac13\sum_{v=1}^t\frac1{z+v}
      \le\frac13\ln(1+t/z),\qquad
 \frac{W_p(x,t)}x=\frac{e^\Delta}z(3p)^{A_t(x)}q^{t-A_t(x)} .
$$
用 (1000) 即得 (1004)。对数修正只付多项式因子，不需预先核实任何低区。

## 2　最低值以后的重复也允许

置 $S_l=\{z\ge1:T^i z\ge z,\ 0\le i\le l\}$，记 $V_l f=U^l(1_{S_l}f)$。对每个 $y\ge1$ 有
$$
 \boxed{\begin{aligned}
 \#\{z\in S_l:T^l z=y\}&\le l+(l+1)^2,\\
 \|V_l f\|_2&\le(l+2)\|f\|_2,\qquad
             W_p(z,l)\le(2\sqrt{pq})^l\quad(z\in S_l).
 \end{aligned}}\tag{1005}
$$
先计 $z<l$，至多 $l$ 个。对 $z\ge\max(1,l)$，固定 $a=A_l(z)$，把 $v=2^l y/3^a$ 看作已知实数。沿途所有值都至少为 $z$，故即使有重复
$$
 0\le v-z=z(e^{\Delta_l(z)}-1)
           \le z(e^{l/(3z)}-1)\le l .
$$
最后用 $e^w-1\le3w$ 对 $0\le w\le1/3$ 成立。每个 $a$ 只给长 $l$ 的区间，共 $l+1$ 个选择。二范数界由柯西不等式。又每个奇步至多乘 2，偶步乘 $1/2$，$T^l z\ge z$ 强制 $2A_l(z)\ge l$，这就给出乘积上界。$l=0$ 时各式直接成立。

这里的 $(l+2)$ 替代 (997) 平方根的指数代价，原因是后段起点本身必须是这段的最低值。没有先把不同首次时间当成互不相交的末点。

## 3　普通整数的奇步数下尾

取任意 $X\ge1$，则
$$
 \boxed{\begin{aligned}
 \sup_{X\ge1}\frac1X\sum_{x\le X}W_p(x,n)&\le\exp(o_p(n)),\\
 \sup_{X\ge1}\frac1X\#\{1\le x\le X:A_n(x)\le\alpha n\}
   &\le\exp\big[-n(\ln2-H(\alpha))+o_\alpha(n)\big]
        \quad(0<\alpha<1/2).
 \end{aligned}}\tag{1006}
$$
这里 $H(\alpha)$ 为 (998) 的二元熵。当 $X\le2^n$，用 $1/X\le1/x$，按 $t,z$ 切开，(1004)–(1005) 给上界
$\sum_{t\le n} e^{o_p(n)}\sum_{z\le X}1/z\le e^{o_p(n)}$。把 $o_p(t)$ 换成一致的 $o_p(n)$ 是取 $0\le t\le n$ 的最大上包络。$X>2^n$ 时按完整周期求和，字双射给每周期均值 1，最后不完整周期按非负性补全即可。

取 $p=\alpha$，因 $p<q$，次行事件中的 $W_p(x,n)$ 至少为 $\exp(n(\ln2-H(\alpha)))$。这证明 (1006)。对 $X=2^n$，单取 $\lfloor\alpha n\rfloor$ 个奇输入的一层已给相同指数。这个上界对任意长度的初始整数区间一致，**不是**对给定任一奇偶前缀后的条件律作断言。它处理的是低于一半的下尾，不能反过来排除奇输入偏多的永久轨道。
