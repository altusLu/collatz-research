# XXIV　T525　中心行直接乘模 4 符号，未入门项只有倒数阶

[总览](README.md) · [截停表](shell-before.md) · [实际中心行](middle-profile.md) · [另一种末位取法](marked-bit.md) · [完整和](middle-flow.md)

取正号 $T$，$N=2n^2,\ X=(4/3)^{n^2}$，沿用 (1109) 的 $B',\tau',\nu'$ 和 $s_j(x)=2a_j(x)-j$。令 $\omega(y)=1_{\{y\equiv3\bmod4\}}-1_{\{y\equiv0\bmod4\}}$。定义
$$
 \boxed{\begin{aligned}
 U_n^0&=\sum_{\substack{1\le x\le 2^N\\s_N(x)=0}}\frac{\omega(T^N x)}x,\qquad
 L_n^0=\sum_{\substack{1\le x<X\\s_N(x)=0}}\frac{\omega(T^N x)}x,\qquad
 V_n^0=U_n^0-L_n^0,\\
 U_n^0&=\sum_{y\ge1}\omega(y)
          \sum_{\substack{x\ge1,\ T^N x=y\\s_N(x)=0}}\frac1x+O(1/n).
 \end{aligned}}\tag{1409}
$$
无穷和按 $y$ 递增。对每个合格的正代表 $c$，其余原像是 $x=c+2^N l,\ l\ge1$，末点是 $T^N c+3^{n^2}l$。沿 $l$ 的符号四项一周期，和为零，任意连续部分和绝对值至多 1。分部求和给每个代表的尾至多 $2^{-N}$。共有 $\binom{N}{N/2}$ 个代表，有限条级数相加即得误差。这里未把无穷和当作绝对收敛。

## 1　稠密的未入门表如何对符号求和

用 (922) 的 $Q'_i,e'_i$，入口换为 $B'$。对 $i\ge1$ 有
$$
 \boxed{\displaystyle
 \sum_u\sup_{Y\ge1}\left|\sum_{y\le Y}\omega(y)e'_i(y,u)\right|
          \ll e^{-c\ln^2(2+i)}.}\tag{1410}
$$
各个内和在 $Y\to\infty$ 时收敛。只用二范数 (922) 本身推不出这件事。

如 [T357](shell-before.md)，$e'_i=\mathcal V^{i-1}(k\delta_{+1}-\mathcal U(v_{B'}\delta_0))$，$\mathcal V$ 在离开 $B'$ 前删源，$k(x)=(3\,1_{\{x\equiv2\bmod3\}}-1)/(2x)+O(x^{-2})$。第二项由 (1355) 和 $\tau'(z)\le65536\log_2 z$ 得指数尾，因为从 $x\in B'$ 前进一步至 $z\le2x$ 后还须存活 $i-1$ 步。对第一项按 $2^{m-1}<x\le2^m$ 分档，单点 1 另计，$i-1>65536m$ 的档无贡献。

* $i-1\ge\lfloor\sqrt m\rfloor$ 时，用 (922) 证明的联合一次范数界，每档 $O(e^{-c\ln^2(2+m)})$。这是对 $(y,u)$ 取绝对值，故每个 $u$ 可有不同的 $Y$。短段中删除入口用 (1355) 的稀疏性，其余沿用 (582)。
* $i-1<\lfloor\sqrt m\rfloor$ 时，先撤去这 $i-1$ 步中的删源。损失按绝对值至多 $2^{-0.06603m+O(\sqrt m)}$，因为中间高度至多 $2^{m+i}$，一个入口在任一步的逆像至多 $2^i$ 个。现在固定 $x\bmod 2^{i+1}$，$u$ 和 $\omega(T^{i-1}x)$ 固定，$T^{i-1}x\le Y$ 是区间截断。模 3 系数遍历三项和为零。每类用单调的 $1/x$ 分部求和，代价 $O(2^{-m})$。对 $u$ 和各类一起只付 $O(2^{i+1-m})$，余项 $O(2^{-m})$。

档界可和，且对截断一致。固定 $Y,i$ 时也只有有限多个起点，这是因为 $x\le2^{i-1}Y$。由此可逐档取极限并得到 (1410)。

## 2　中心格还可取出首项

记 $p_t(s)=2^{-t}\binom t{(t+s)/2}$，非法格取零，$c_\omega=\sum_y\omega(y)/y+\sum_{i\ge1,u}\sum_y\omega(y)e'_i(y,u)$，均按上面的次序。则
$$
 \boxed{\displaystyle
 \sum_y\omega(y)Q'_N(y,0)
       =p_N(0)c_\omega+O(n^{-3})=O(n^{-1}).}\tag{1411}
$$
确实将 (922) 的递推展开，系数是 $p_N(0)$ 或 $p_{N-i}(-u)$，$|u|\le i,\ u\equiv i\bmod2$。当 $i\le N/2$，(901) 的一致误差和 $1-e^{-v}\le v$ 给两系数之差 $O((1+i^2)n^{-3})$。剩余各项用 (1410) 的尾。首项常数只属于未入门部分。若要对整个 (1409) 求符号，不能略去早已入门的那部分。
