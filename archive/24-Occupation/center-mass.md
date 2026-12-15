# XXIV　T351　一个高度区间、一个固定时刻、一个目标 4

[总览](README.md) · [中心格](center-row.md) · [原量的单层界](center-energy.md) · [原始缺额](deficit-layer.md) · [核验](center-check.md)

令 $m\ge1$ 为整数。只用正号快捷映射，定义非负有理数
$$
 \boxed{\displaystyle
 X=(4/3)^m,\qquad
 C_m=\frac{4^m}{\binom{2m}{m}}\!
       \sum_{\substack{X/2<x\le X\\T^{2m-2}x=4}}\frac1x .}\tag{902}
$$
空和为零。这里 $C_m$ 是单层统计，不表示分量。令 $d_0=\ln(4/3)/2,\ a=\ln3/2,\ \kappa=a/d_0$。以下用原速率入口 $\nu=w_{1/128}$，记
$$
 F_m=\sum_{b\in B_{1/128}}\nu(b)\big(1-e^{-H(b)^2/(4\kappa^2 m)}\big),
 \qquad z=\nu\{H=\infty\}=d_0(1-p).
$$
无限时钟的指数项取零。则
$$
 \boxed{\begin{aligned}
 F_m&\downarrow z,\qquad
 |d_0-C_m-F_m|
       \le C\left(\frac1m+\sqrt{\frac{F_m-z}{m}}\right),\\
 z&\le d_0-C_m+C/m,\qquad
 \lim_m C_m=d_0p .
 \end{aligned}}\tag{903}
$$
特别地，$C_m$ 在极限上方的过冲至多 $O(1/m)$。从下方接近的速度由未解决的长尾决定。两侧不能互换。

## 1　为何区间会自动选择正中央

首次在第 $2m$ 步到 1 等价于第 $2m-2$ 步到 4，因为进入 1 的前驱只有 2，2 的两个前驱为 1、4，而从 1 不会再到 4。若 $H(x)=2m$ 且有 $q$ 个奇输入，则
$$
 x=X\,3^{m-q} e^{-\Delta_{2m}(x)} .
$$
由 (399)，$1/2<e^{-\Delta}\le1$。故 $q=m$ 恰给 $X/2<x\le X$。若 $q\ge m+1$，至多 $X/3$。若 $q\le m-1$，大于 $3X/2$。所以
$$
 \boxed{\displaystyle
 p_{2m}(0) C_m=
  \sum_{\substack{H(x)=2m\\ S_{2m}(x)=0}}\frac1x
  =\sum_{\substack{b\in B_{1/128}\\H(b)\le 2m}}
        h_{2m-H(b),b}\big(-S_{H(b)}(b)\big).}\tag{904}
$$
最后一式按首次速率入口分类，因 $1\in B_{1/128}$，不可能在此前到 1。每个 $b$ 的末段是真实时钟，奇步数相加得到参数。等式保留所有中间前缀，允许负高度。若要完全绕开 (399) 的数值界，可直接用 (904) 的第一个和定义 $C_m$，只检验总奇步数。下文对这个版本只需首次到 1 的 $\Delta$ 有某个绝对上界，见文末。

## 2　把指定末段的费用算到源上

简记 $H=H(b)<\infty,\ s=S_H(b),\ t=2m-H$。沿真实到 1 的段有
$$
 a s=d_0 H-\ln b-\Delta_H(b),\qquad
 |s-H/\kappa|\le C\ln(2b).
$$
先扔掉 $\ln b>d_0m/2$ 的目标，(665)、(663) 给归一化后的误差 $\ll\sqrt m\,e^{-c m}$。若小目标参与，$|s|\le t$，所以
$$
 2m=t+H\le (1+\kappa)t+m/2+C .
$$
因而对大 $m$ 必有 $t\ge c_0m$，取 $c_0=1/(1+\kappa)$ 即可。其它小目标中 $H=\infty$ 的项在 (904) 和高斯主项中都为零，$H>2m-c_0m$ 的有限项在 (904) 为零，对应的高斯主项也指数小。特别排除了极短前段借中心归一化而产生异常放大的可能。

对剩余 $t\ge c_0m$，$s\equiv H\equiv t\bmod2$。由 (899)、(901)，
$$
 \frac{h_{t,b}(-s)}{p_{2m}(0)}
   =\nu(b)\sqrt{\frac{2m}{t}} e^{-s^2/(2t)}
        +O\left(\frac{1+\min(|s|,\sqrt m)}{b\,m}\right).
$$
令 $L_b=\ln(2b)$，$u_b=\min(H,\sqrt m)$。则
$$
 \boxed{\displaystyle
 \left|\sqrt{\frac{2m}t}e^{-s^2/(2t)}
                  -e^{-H^2/(4\kappa^2 m)}\right|
   \ll \frac{1+L_b^2+(1+L_b)u_b}{m}.}\tag{905}
$$
先在同一 $t$ 下把 $s$ 换成 $H/\kappa$。高斯函数在两者之间的导数绝对值至多 $C\min(H+L_b,\sqrt m)/m$。再把 $t$ 变为 $2m$，整个含根号函数的时间导数至多 $C m^{-1}(1+H^2/m)e^{-cH^2/m}$。乘时间差 $H$ 后 $\ll u_b/m$。这给出 (905)。

## 3　过冲只花一个倒数阶

$3\mid b$ 时只有连续偶前驱，$h_{t,b}(-s)\le 2^{-t}/b$，用 $t\ge c_0m$ 后可忽略。对单位有 $1/b\ll\nu(b)$。一切有限对数矩由 (663)、(665) 保证。因此 (904) 的累计误差至多
$$
 \frac C m\left(1+\sum_{H<\infty}\nu(b)(1+L_b)u_b\right)
 \ll \frac C m+\frac C m\left(\sum_{H<\infty}\nu(b)u_b^2\right)^{1/2}.
$$
$u_b^2\ll m(1-e^{-H^2/(4\kappa^2m)})$，即得 (903) 首行。用
$C\sqrt{(F_m-z)/m}\le (F_m-z)/2+C^2/(2m)$，得
$$
 \boxed{\displaystyle
 \tfrac12(F_m-z)-C/m\le d_0-C_m-z
                      \le\tfrac32(F_m-z)+C/m .}\tag{906}
$$
$F_m\downarrow z$ 用有限总质量及逐点极限。这里的隐常数还未变成可用的十进制上界，单次 $C_m>d_0$ 不能据此推出矛盾。

**依赖。** 对 (904) 的中央奇步数版本，首次到 1 的轨道在末点以前无重复。粗略的 $\Delta\ll1$ 也可如下直接取得。对 $2^{s-1}<y\le2^s$ 的轨道点，若在随后 $s$ 步内有一次降至 $2^{0.98s}$ 以下，每个时移的像在未到 1 部分单射，故至多 $O(s2^{0.98s}+s)$ 个，末尾 $s$ 点另算。否则由前 $s$ 步的实际对数乘积，$a_s^+\ge(0.98s-O(1))/\log_2 3$。每个字在该档至多出现一次，二项式尾给 $O(2^{(1-c)s})$ 个。乘 $2^{1-s}$ 后求和即得。这样证明中心行的相对估计本身不要求低区的全量计算。低区用于把中心条件简化成 (902) 指定的数值区间。
