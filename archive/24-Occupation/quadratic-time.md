# XXIV　T494　允许分子远超十九步，起点很小时先把余下的共同步数移走

[总览](README.md) · [首达](time-transfer.md) · [原预算](arrival-budget.md) · [二次上界](quadratic.md) · [端点](endpoint.md)

取 (1220) 的 $R,H_*,S,M$，$H_*\le2811,\ R\ge2^{48}$，$c_2=0.69315,\ c_3=1.099$，$f_d,W_K,U_{d,K}$ 如 (1190)。现允许 $16\le d<K\le4096$。写
$$
 \psi_{d,K}=f_d^2/W_K,\qquad b_s(d,K)=\sum_{H(y)=s}\psi_{d,K}(y)/y .
$$
对 $s>H_*$，(1194) 中的常数改为 $1+10^{-9}$ 仍成立，
$$
 \boxed{\begin{aligned}
 h_{s+d}^2&\le (1+10^{-9})^2 b_s(d,K)\sum_{i=0}^{K-1}h_{s+i},\\
 \psi_{d,K}&\le L^{d-16}\psi_{16,k}\qquad(16<k\le K-d+16).
 \end{aligned}}\tag{1316}
$$

## 1　小输入不需要指数随步数增长的平移上界

若 $H(y)=s>H_*$，任一 $d$ 步逆路的所有输入均大于 $R$，因为余时至少为 $s$。故实数修正至多 $d/(3R)$，并且
$P_d(y)\le e^{d/(3R)} f_d(y)/y\le(1+10^{-9}) f_d(y)/y$。首个分母比较 $W_K(y)/y\le\sum_{i<K}P_i(y)$ 如前。由 (1194) 的柯西即得首行。对于第二行，正算子 $L^{d-16}$ 满足
$(L^{d-16}f_{16})^2\le (L^{d-16}W_k)(L^{d-16}\psi_{16,k})$，而 $L^{d-16}W_k$ 只含完整分母的一部分。

取一张 (1191) 的上界表 $U_{16,k_i}\le u_i$，其中 $17=k_0<\cdots<k_p\le K-d+16$。则
$$
 \boxed{\begin{aligned}
 G(d,K)&=\sum_{i<p}u_i[1+c_3(k_{i+1}-k_i)]
      +u_p[1+c_2(d-16)+c_3(K-k_p)],\\
 \sum_{\substack{R<y\le3^K\\H(y)>H_*}}\psi_{d,K}(y)/y&\le G(d,K).
 \end{aligned}}\tag{1317}
$$
当 $3^K<R$ 左边为空。其余情形，将每个 $y$ 的 $d-16$ 步逆路移到实际源 $z$，$z\le2^{d-16}3^K$。保留 $H(y)>H_*$ 的条件至关重要。

对 $H(y)>H_*$ 的子集，所有逆源 $z>R$。每个 $z$ 只到一个 $y$，斜率除以 $y$ 不超过 $1/z$。在 $3^{k_i}<z\le3^{k_{i+1}}$ 用 (1316) 的 $k_i$，最后至 $2^{d-16}3^K$ 用 $k_p$。选择按逆源区间逐项作出是合法的，因为移走公共步数时可以先用最大允许的 $k$，再在各项上缩短分母。由 $R>3^{17}$、正周期函数的分部求和即得所写的 $G$。

## 2　上端与无穷尾

令 $T<F$，$F=2^{26}$，取 $M=M(T)$ 且 $M\ln2>K\ln3$。$s>H_*$ 的层上只需 $s+d\le T$，即使 $d$ 很大也有
$$
 \boxed{\displaystyle
 \sum_{\substack{y\ge2^{M+K}\\ H_*<H(y)\le T-d}}
                      \frac{\psi_{d,K}(y)}y
 \le\sum_{\substack{z\ge 2^M\\H(z)\le T}}\frac1z\le2^{-20}.}\tag{1318}
$$
因为 $\psi_{d,K}\le f_d$，移到实际 $d$ 步逆源后 $z\ge y/2^d\ge2^M$。末项用 (1219)。此处不付 $2^d$ 倍的例外权。这样即使分子长到数百步，(1317) 及 (1318) 仍给出有限的两端误差。
