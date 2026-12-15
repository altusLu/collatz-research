# XXIV　T404　首达时限的误差只有一个二项格，并保留该格的实相位系数

[总览](README.md) · [从起点拆步](clock-recursion.md) · [负尾校准](clock-shift.md) · [逐个入口的方法](negative-clock.md)

设 $t\to\infty,\ q\ge0,\ q\equiv t\bmod2$。沿用 (1057) 的 $d_0,a_0,p_t$。本页 $Y$ 可以是实数，$\Pr_Y$ 用 $1,\ldots,\lfloor Y\rfloor$ 等权。写
$$
 \ln Y=d_0t+a_0q+\theta,\qquad |\theta|\le C_0,\qquad
 B(t,q)=\sum_{s\le-q}p_t(s).
$$
定义一个完全由有限整数区间组成的级数
$$
 \boxed{\begin{aligned}
 c(\theta)&=\sum_{v\in2\mathbb Z}
            (1_{\{\theta+a_0v<0\}}-1_{\{v\le0\}}),\\
 L(\theta)&=c(\theta)-
       \sum_{i=0}^\infty\sum_{v\equiv i\bmod2}
              K_i(\theta+d_0i+a_0v),\\
 L(\theta+\ln3)&=L(\theta)-1.
 \end{aligned}}\tag{1058}
$$
取 $q\le C_1\sqrt{t\ln(2+t)}$，$C_1$ 可为任意固定常数。则
$$
 \boxed{\displaystyle
 \Pr_Y\{\tau\le t\}
 =B(t,q)+p_t(q)\left[L(\theta)+O_{C_0,C_1}((1+q)/t)\right].}\tag{1059}
$$
相同结论对 $q\le c_1\sqrt t\ln(2+t)$ 也成立，$c_1>0$ 取足够小。在 $q=0$ 的偶数层，$B(t,0)=1/2+p_t(0)/2$。因而用 $1/2$ 代替格和需把 $1/2$ 加到系数 $L$ 中。

## 1　误差层与格偏移一次求和

由 (1055)，若 $K_i(w)\ne0,\ w=\theta+d_0i+a_0v$，则
$i+|v|\ll_{C_0}1+w_+$。故每个固定次数 $m$ 都有
$$
 \sum_{i+|v|>R}(1+i+|v|)^m |K_i(\theta+d_0i+a_0v)|
       \ll_{m,C_0}\exp(-c_2\ln^2(2+R)),
$$
其中 $c_2$ 可统一取小。第一项 $c(\theta)$ 只含有界个非零格。这证明 (1058) 的局部一致绝对收敛，平移一周用 $v\mapsto v+2$ 即得末式。

由 (1057)，将 $s=-q+v$ 代入，精确得到
$$
 \begin{aligned}
 \Pr_Y\{\tau\le t\}-B(t,q)
  ={}&\sum_{v\in2\mathbb Z}p_t(-q+v)
             (1_{\{\theta+a_0v<0\}}-1_{\{v\le0\}})\\
    &-\sum_{i=0}^t\sum_{v\equiv i\bmod2}
              p_{t-i}(-q+v) K_i(\theta+d_0i+a_0v)+O(Y^{-1}).
 \end{aligned}
$$
边界是严格小于，因为 $I$ 在零点取 1。$O(Y^{-1})$ 只为把 $e^{-\ln Y}$ 改成 $1/\lfloor Y\rfloor$，$Y$ 为整数时为零。

## 2　对同一中心格作相对比较

对 $i+|v|\le t^{1/4},\ v\equiv i\bmod2$，
$$
 \boxed{\displaystyle
 \frac{p_{t-i}(-q+v)}{p_t(q)}
   =1+O\left(\frac{(1+i+|v|)^2(1+q)}{t}\right).}\tag{1060}
$$
可先从 $t$ 撤 $i$ 个位，每次按 $p_{n-1}(s\mp1)/p_n(s)=1\pm s/n$ 走，余下的偏移用相邻格
$p_n(s+2)/p_n(s)=(n-s)/(n+s+2)$。全程步数 $O(i+|v|+1)$，每步偏离 1 至多 $C(1+q+i+|v|)/t$。实际累计上界为 $O((1+i+|v|)(1+q+i+|v|)/t)=o(1)$，再放宽得到 (1060)。并不要求 $|v|\le i$。

对较远的 $(i,v)$，按第 1 节先用绝对尾。由 (901) 的中央值和相邻比，
$p_t(q)\gg t^{-1/2}e^{-Cq^2/t}$，故 $q=O(\sqrt{t\ln t})$ 时可将此尾除以 $p_t(q)$ 后仍省下任意固定幂。若取 $q\le c_1\sqrt t\ln t$，则先将 $c_1$ 取小到能被尾中 $\ln^2 t$ 的系数吸收。对短段用二阶绝对矩，相加即为 (1059)。

## 3　相位系数连续

取 $q=0$、偶数 $t$，令 $Y=e^{d_0t+\theta}$。在任意紧区间，$(\Pr_Y\{\tau\le t\}-B(t,0))/p_t(0)$ 一致趋于 $L(\theta)$。相邻整数的比例变化至多 $1/\lfloor Y\rfloor$。所以先在相邻的 $\theta=\ln j-d_0t$ 之间线性插值，误差至多 $O(\sqrt t e^{-d_0t})$。连续函数一致收敛证明 $L$ 连续。级数里每一项的跳跃不能单独忽略。

(1059) 的常数只依赖库内的模 3 消项及 (662)–(663)。在这里无需双对数间距。这个误差阶先对**全部入口**求和才得到。给每个入口单独加不同的后续时限时，不能把每一项都擅自换成同一个 $L$。
