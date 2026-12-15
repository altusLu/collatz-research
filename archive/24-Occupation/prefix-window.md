# XXIV　T212　指定原始前缀长度的临界碰撞常数

[本轮总览](README.md) · [联合检验](prefix-limit.md) · [临界相关系数](clock-law.md) · [时差平均](lag-average.md) · [返回式 (221)](../22-Balance/limits.md)

取 $n\to\infty,\ N=\lfloor\alpha n\rfloor$，$\alpha=1-\log_2(3)/2$，$k/N\to\theta<1$。也可取 $N=i-1,\ n=\lfloor\beta i\rfloor$，只需 $N=\alpha n+O(1)$。按 [T205](prefix-labels.md) 抽同前缀有序对 $x,x'$。记 $r=\alpha\theta$，$A_r=1/4+\arcsin(r)/(2\pi)$。取 $M=\lfloor c\sqrt n\rfloor,\ c>0$。让 $I,I'$ 在 $0,\ldots,w-1$ 上各自独立均匀，也独立于样本。用实际末点
$$
 Y=T^{n+I}x,\qquad Y'=T^{n+I'}x',\qquad
 B_{n,k,w,M}=M\,\mathbb E\frac{1_{\{Y=Y'\ge3\}}}{r_M(Y)}.
$$
$r_M$ 只用从 $Y$ 起再走 $M-1$ 步确定。延迟可以靠穷举全部时差取平均。令 $P_*$ 和 $E_*$ 分别为非主周期分量与逃逸分量的密度平方和。则有某个 $\delta_0>0$，当 $n^{1/2-\delta_0}\le w=o(\sqrt n)$ 时，
$$
 \boxed{\displaystyle
 \lim_n B_{n,k,w,M}
      = A_r P_*+\frac{c}{\sqrt{1-r}}\,
              \frac{d_0}{4\sqrt\pi\,\sigma}E_*,
 \qquad \sigma=\tfrac12\ln3.}\tag{546}
$$
可直接取 $w=\lfloor\sqrt n/\ln(n+2)\rfloor$，不必知道指数。$r$ 是 $k/n$ 的极限，**不能填成 $k/N$**。

## 1　向量检验不会按末点数损失

将 [式 (525)](prefix-limit.md) 中的标量 $f$ 改为任意实希尔伯特空间的单位球值函数。结论仍成立，绝对值改为范数。逐项检查即可。

* (521)、(526) 只用平衡合流成功则取值相同，失败时距离至多 2。二次平均前用 $\|v\|^2\le2\|v\|$。
* (520) 展开平方时两个 $B$ 的乘积改成内积，模至多 1，仍可在共同平移中先把节点移回。时间权重不变。
* (522) 的中心化为向量值二次平均的正交投影。(525) 换重数时平方范数差至多为两向量之差的 4 倍。因而常数均与维数无关。每个有限试验也只涉及有限多个坐标。

记 $e_y$ 为坐标单位向量，取检验
$$
 v(z)=\frac1{\sqrt w}
 \sum_{j=0}^{w-1}\frac{1_{\{T^j z\ge3\}}e_{T^j z}}{\sqrt{r_M(T^j z)}} .
$$
只要 $w\le M$，同一点在这段上的出现次数 $m_y\le r_M(y)$。因此
$\|v(z)\|^2=\sum_{y\ge3}m_y^2/(wr_M(y))\le1$。不加回返修正则在短周期上不成立。

前缀代表记为 $c_0$，$a=A_k(c_0)$。写 $m=n-k,\ u_a=(N-k)\ln2+a\ln3$。设 $Z_a$ 在 $[1,e^{u_a}]$ 上均匀。对 $v(T^n x)$ 用向量版 (525)，后续时钟 $m$ 超过要求，因为 $k/N$ 一致远离 1。于是存在 $\gamma>0$ 使
$$
 \mathbb E_{c_0}
 \left\|\mathbb E(v(T^n x)\mid c_0)-\mathbb E v(T^m Z_a)\right\|^2
       \ll n^{-\gamma}.
$$
由给定前缀后独立重抽两商和两时差，左边第一向量的平均平方范数乘 $M/w$ 恰是 $B_{n,k,w,M}$。用反三角不等式得
$$
 \boxed{\displaystyle
 \left|\sqrt{B_{n,k,w,M}}-
 \sqrt{\mathbb E_a M\|R_{m,w,u_a}\|_{[M]}^2}\right|
    \ll \sqrt{M/w}\, n^{-\gamma/2}.}\tag{547}
$$
$a$ 按完整前缀的二项计数。取 $0<\delta_0<\min(\gamma,1/4)$，误差趋零。若取 $w=1$，会产生 $n^{1/4}$ 的损失，本证明没有足够大的指数消去它。

## 2　计算两个不同的平均

记 $G$ 为标准正态。归一化高度满足
$$
 \frac{u_a-d_0m}{\sqrt m}
 =\frac{(\ln3)(a-k/2)+O(1)}{\sqrt{n-k}}
 \ \Longrightarrow\ W_0=\sigma\sqrt{\frac r{1-r}}G .
$$
这里 $u_a\asymp m$ 对全部候选成立。由 (543) 的一致有界性，先限制在任一固定紧区间，再用 (545) 并令区间增大，即可按上述极限变量积分。

一方面，$\mathbb E\Psi(W_0)^2=A_r$，与 [式 (542)](clock-law.md) 同一个二维扇形概率。另一方面，$W_0$ 对称且 $J(t)+J(-t)=2J(0)$，故
$\mathbb E J(W_0)=J(0)=d_0/(4\sqrt\pi\,\sigma)$。最后 $M/\sqrt m\to c/\sqrt{1-r}$。代入 (547) 得 (546)。两项对前缀长度的响应并不相同。

## 3　配平两个系数

取
$$
 c=\frac{4\sqrt\pi\,\sigma}{d_0} A_r\sqrt{1-r}.
$$
由 [式 (287)](overlap.md) 和 [式 (468)](first-pairs.md) 得
$$
 \boxed{\begin{aligned}
 \frac1{A_r}\lim_n B_{n,k,w,M}
     &=\sum_{C\ne C_1}q_C^2
       =\lim_n\frac{\mathcal D_n}{d_0^2 n},\\
 W&\le\frac{3d_0^2}{A_r}\liminf_n B_{n,k,w,M},\\
 [\text{式 (221) 消失}]&\ \Longleftrightarrow\
       \liminf_n B_{n,k,w,M}=0\\
 &\ \Longleftrightarrow\
       \liminf_n\sqrt n\,\Pr(Y=Y'\ge3)=0 .
 \end{aligned}}\tag{548}
$$
未除回访数的概率给上界。若式 (221) 成立，T110 排除全部非主分量，所有 $y\ge3$ 都有 $r_M(y)=1$，故最后一项也趋零。若有额外分量，(546) 对每个固定 $c>0$ 都给正下界。只有第一行的等权常数需要上述特选 $c$。

**尚未证明。** (548) 把消失目标放回原始同前缀有序对及短时差内。没有证明右端的概率为 $o(n^{-1/2})$，也没有把这个结论扩展到给定的单条前缀或同一确定时刻。
