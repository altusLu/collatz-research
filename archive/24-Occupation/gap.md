# XXIV　T134–T135　同尺度与倍尺度碰撞在平滑值两侧

[本轮总览](README.md) · [未平滑极限](raw.md) · [相位限制](phase.md) · [区分周期与逃逸](bands.md)

令 $u=d_0 n+a\sqrt n+O(1)$，$X=e^u$，$h=\ln3$，$b=\ln2$，$M=\lfloor c_1\sqrt n\rfloor$，沿用 [T133](raw.md) 的 $J(a)$。取三个有限源
$$
 R_n(s)=U^n\mu_{u+s},\qquad R=R_n(0),\qquad W=R_n(b),\qquad
 Q=U^n\nu_X=\frac1h\int_0^h R_n(s)\,ds .
$$
$R,W$ 分别来自 $[1,X]$、$[1,2X]$，以 $X,2X$ 为分母。有限向量用如下双线性型
$$
 [V,Z]_n=\sqrt n\sum_{y\ge3}V(y)Z(y)/r_M(y).
$$
[第 175 稿](https://rstation.ai/problems/collatz/papers/175) 讨论相位与轨道最小元的关系。此处保留真实末点，比较同尺度、倍尺度的配对，并用库内 $2^{48}$ 检验推出相位弧长。

记 $E=\sum_{C\ {\rm 逃逸}}q_C^2$。下面两个极限只含逃逸。也可将双线性型只放在非周期点上并去掉 $r_M$，但实测时无须知道哪些轨道最终会重复。
$$
 \boxed{\begin{aligned}
 0.0436\,J(a)E
 &\le \lim_n[R-Q,R-Q]_n \le (h-1)J(a)E,\\
 0.0223\,J(a)E
 &\le \lim_n[Q-R,W-Q]_n \le (1-7h/8)J(a)E .
 \end{aligned}}\tag{345}
$$
第一行还等于 $\lim([R,R]_n-[Q,Q]_n)$，第二行等于 $\lim([Q,Q]_n-[R,W]_n)$。分别减去**对应的同一个**平滑值，额外周期的贡献精确消失。若保留这些环，不能把 4.36% 和 2.23% 解读为总概率的相对差。

## T134　逃逸的修正因子与区间自配对

对每个逃逸分量 $C$，由 (328)、(335) 用 $t=\delta(x)\in[0,\delta]$，$\delta=13/50$。对连续函数 $g$ 记
$$
 L_C(g)=\lim_{Y\to\infty}Y^{-1}
       \sum_{\substack{x\le Y\\x\in C}}g(\delta(x)).
$$
存在性可先把 $g$ 从此弧连续延拓到长 $h$ 的圆上，再同 (344) 的证明用三角多项式一致逼近。$L_C$ 为正泛函，$L_C(1)=q_C$。令
$$
 K(t)=\sum_{r\in\mathbb Z}\frac{e^{i\omega_r t}}{1+\omega_r^2}
 =\frac{h(e^{-t}+e^{t-h})}{2(1-e^{-h})},\qquad 0\le t\le h ,
$$
按 $h$ 延拓。后式逐项积分得所示傅里叶系数，级数绝对收敛，唯一性可用同一个三角多项式逼近核。于是
$$
 \mathcal K_C=(L_C\otimes L_C)K(t-z),\qquad
 \boxed{\displaystyle
 \frac{h}{\delta+2\tanh((h-\delta)/2)}q_C^2
      \le\mathcal K_C\le h q_C^2.}\tag{346}
$$
乘积泛函表示分别取两次平均。上界因 $K(0)=h$，也可对每一个 $|p_{C,r}|$ 用 $q_C$。

**下界。** 取 $h$ 周期实函数 $f$，弧 $[0,\delta]$ 上为 1，补弧上为
$$
 f(t)=\frac{\cosh(t-(h+\delta)/2)}{\cosh((h-\delta)/2)} .
$$
设 $\widehat f_r=h^{-1}\int_0^h f(t)e^{-i\omega_r t}\,dt$。$f$ 连续、分段光滑，分段二次分部积分给 $\widehat f_r=O((1+|r|)^{-2})$。用傅里叶级数和柯西不等式，
$$
 q_C^2=|L_C(f)|^2
 \le\mathcal K_C\sum_r(1+\omega_r^2)|\widehat f_r|^2
 \le\mathcal K_C\,h^{-1}\int_0^h(f^2+(f')^2)dt .
$$
最后一个不等式只需对每个有限频率集用正交投影，导数的傅里叶系数是 $i\omega_r\widehat f_r$。补弧上 $f''=f$，故积分是 $[ff']_\delta^h$ 加上 $\delta$。这给 (346)。$h>1.098612$ 和 $e^\delta\ge\sum_{j=0}^4\delta^j/j!$ 已足以验证 (346) 的下界系数大于 1.0436，因为 $\tanh((h-\delta)/2)=(3-e^\delta)/(3+e^\delta)$。

## T135　把一个区间扩大一倍

任取 $0\le s\le h$。在 (344) 的逼近中把一端的三角形中心移到 $s$，令宽度趋零，端点用单侧逼近。第 $r$ 个频率的系数多乘 $e^{-i\omega_r s}$。所以
$$
 \lim_n [R_n(0),R_n(s)]_n
  =\frac{\Psi(a)^2}{c_1}
      \sum_{\substack{C\ne C_1\\C\ {\rm 周期}}}q_C^2
    +J(a)\sum_{C\ {\rm 逃逸}}\mathcal K_C(s),\qquad
 \mathcal K_C(s)=(L_C\otimes L_C)K(s+t-z).
 \tag{347}
$$
同样 $\lim[R_n(s),Q]_n=\lim[Q,Q]_n$，因为 $Q$ 只保留零频率。$s=h$ 时所有相位回到原值，故无条件有
$$
 \lim_n [R_n(h)-R_n(0), R_n(h)-R_n(0)]_n=0 . \tag{348}
$$
也就是说将源区间扩大三倍，在这一阶的归一化范数中不可分辨。此结论并不涵盖任意固定倍数。

取 $s=b$，则 $\delta<b<h-\delta$。对所有 $t,z\in[0,\delta]$ 都有 $0<b+t-z<h$，故 $K$ 的两个指数项无需跨过周期边界。令 $m_{C,\pm}=L_C(e^{\pm t})$，得到
$$
 \mathcal K_C(b)=\frac{7h}8 m_{C,+}m_{C,-},\qquad
 q_C^2\le m_{C,+}m_{C,-}\le\cosh^2(\delta/2)q_C^2.\tag{349}
$$
前一常数由 $e^{-b}=1/2$、$e^{b-h}=2/3$ 给出。乘积下界由柯西不等式。上界用 $(1+e^\delta)-e^t-e^{\delta-t}\ge0$，积分后取算术几何平均。用 $h<1.098613$ 及 $\cosh$ 的正项级数得 $(7h/8)\cosh^2(13/100)<0.9777$。于是 (344)、(346)、(347)、(349) 一起证明 (345)。

## 3　直接接到所求的消失上界

将 (345) 两行相加再乘 2，注意 $R,W$ 的自配对极限相同，得到
$$
 \boxed{\displaystyle
 0.1318\,J(a)E\ \le\ \lim_n [W-R,W-R]_n
          \ \le\ (h/4)J(a)E.}\tag{350}
$$
式 (220) 中的**整个非周期项**因此有
$$
 \boxed{\displaystyle
 \lim_n \mathcal E_n^{\rm off}/n
 \le\frac{d_0^2}{0.1318\,J(a)}
   \liminf_n \sqrt n\sum_{y\ge3}
      \frac{\big((U^n(\mu_{u+b}-\mu_u))(y)\big)^2}{r_M(y)}.}\tag{351}
$$
在 $X$ 为整数时，右边只是比较两个**相邻等长**整数区间。令 $N_-(y)$ 计 $1\le x\le X$，$N_+(y)$ 计 $X<x\le2X$，则差恰为 $(N_+(y)-N_-(y))/(2X)$。任何固定周期的相位在此相消，存在其他周期时也可用。只需证明该比较量沿一列趋零就能排除逃逸。另一充分条件是证明 $\limsup_n([R,W]_n-[Q,Q]_n)\ge0$，即 (345) 第二行的反方向。两者均仍待证。

**常数口径。** 上述严格间隔使用 $2^{48}$ 的 [逐点下降验证](cycles.md)。只用 $2^{40}$ 时仍可取 $\delta=0.366$，因 $\delta<\ln(3/2)$，(346) 及 (349) 的解析式仍成立，但数值间隔必须相应缩小。所有数值比较在[核验程序](checks/phase.py)中用有理数完成。
