# XXIV　T407　在原步数内用一次无权计数控制式 (221)

[总览](README.md) · [原平方和](deficit-square.md) · [首达时差](clock-delay.md) · [移动负尾](clock-shift.md) · [等权末点表](equal-test.md)

取 $n$ 大，$l=\lfloor n/\beta\rfloor,\ Y=2^l,\ N=\lfloor\beta l\rfloor=n+O(1)\le n$。$T$ 是正号快捷映射，$P_n(y)=\sum_{T^n x=y}1/x$，$\mathcal E_n=\sum_{y\ge3}P_n(y)^2$。以下两种分数任取其一。

* **只看末点。** 令 $Z_l=2\#\{1\le x\le Y:T^N x\le2\}/Y$，$M=\lfloor\sqrt N\rfloor$。
* **只数奇步。** 令 $Z_l=V_l$，$M=\lfloor t/(\sqrt t+q)\rfloor$ 如 (1064)。实际轨道在 $N$ 步结束，完整二项分母只用 $t=h_+$ 步。

写 $D=(1-Z_l)_+$。$D$ 只对整个比值取一次正部。令 $p=d(C_1)$，$z=d_0(1-p)$。有
$$
 \boxed{\begin{aligned}
 Z_l&\longrightarrow p,\qquad
     c\,U_M/M-C/M\ \le\ 1-Z_l\ \le\ C(1+U_M)/M,\\
 z&\le s_M\le U_M/M\ll D+1/M .
 \end{aligned}}\tag{1067}
$$
对于末点版，在 (1061) 取 $t=N,\ q=N\bmod2$。此时 $B(t,q)=1/2+O(1/\sqrt t)$，$M$ 至多差一个整数。对每个固定入口的有限 $H(b)$，用 (1040) 取 $J\ge\max(1,H(b))$，得 $\Pr_Y\{H\le N\}\to p/2$，因为 $\tau=N$ 的格在 (1062) 下只有 $O(1/\sqrt N)$，无限 $H$ 不计。改用 $T^N x\le2$ 的误差已在 T405 核对。奇步版直接用 (1064)。

## 1　分别计入投影和完整绕圈

设 $\ell_*=102225496$。对上述任一选择有
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n\le\frac{\mathcal E_n}n
 &\le C\left(\frac{1+MD}{n}+(D+1/M)^2\right)\\
 &\quad+\min\left\{\frac{(Cn(D+1/M)+C)^2}{\ell_* n},
                          C n(D+1/M)^{21/10}\right\}.
 \end{aligned}}\tag{1068}
$$
若没有额外周期，整个第二行可删除。由 [式 (681)–(683)](deficit-square.md)，投影部分至多 $C+\sum_{j\le n}s_j^2$，环均值部分至多 $\min\{(nz+C)^2/\ell_*, C(1+n^2 z^{21/10})\}$。头 $M$ 项用 $s_j\le d_0$，余下用 $s_j\le U_M/M$，即
$$
 \sum_{j=1}^n s_j^2\le d_0 U_M+(n-M)_+(U_M/M)^2 .
$$
由 (1067) 代入便得。没有把环均值的分母误写成 $n^2$，没有用有限两环样本代替长时的起点表。

## 2　把可自行消失的项全部移开

因为 $M\ll\sqrt n$ 且 $1/M\ll\sqrt{\ln n/n}$，得到
$$
 \boxed{\begin{aligned}
 \frac{\mathcal E_n(2^n)}n
      &\ll D^2+nD^{21/10}+
          \begin{cases}
             n^{-1/20} &\text{只看末点},\\
             n^{-1/20}(\ln n)^{21/20}&\text{只数奇步},
          \end{cases}\\
 [\text{式 (221) 消失}]&\iff\limsup_l Z_l\ge1
                            \iff\liminf_l (1-Z_l)_+=0 .
 \end{aligned}}\tag{1069}
$$
第一行只要求 (1067) 的一格精度。若只掌握 $O(n^{-1/22}\sqrt{\ln n})$ 的相对误差，代入 $nD^{21/10}$ 无法得到趋零的余项。最后的 $21/10$ 使用库内双对数间距和环质量下界。若不用间距，(1068) 的第一种环界仍成立，单凭它不能删除 $n/M^2$。

**速率与等价性。** 对任意一种统计，沿子列 $D=o(n^{-10/21})$ 可直接由第一行得到式 (221) 的消失上界。不带速率时由 (1067) 先得 $z=0$，再由 [非主分量下界](../23-Internal/bridge.md) 排除每个非主分量，包括所有可能的额外环，最后回到 (681)–(683)。反向也是 (1067) 和 [第 XXIII 轮的等价结论](../23-Internal/bridge.md)。所有 $l$ 都能由 $l=\lfloor n/\beta\rfloor$ 取到。

**仍未解决。** (1069) 把不受控制的误差分离成实际计数的缺额。尚未证明主环频率的上极限至少为 $1/2$，也未证明校准后的奇步比例的上极限至少为 1。有限层 $D=0$ 只产生相应有限层带隐常数的上界。
