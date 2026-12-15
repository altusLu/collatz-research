# XXIV　T489　不读无限图，只查最初的下降，就能在有限高度扣掉共同常数

[总览](README.md) · [旧近似式](height-defect.md) · [中间长度](height-late.md) · [双重检验](qualified-roots.md) · [对原量的应用](qualified-time.md)

记 $m=\lfloor\log_2 x\rfloor,\ L_m=m+\lfloor8m/15\rfloor$，令
$$
 \mathcal A_b=\{x:\ (x,|b|)=1,\quad T_b^i x\ge x\quad(1\le i\le L_m)\},
 \qquad
 \Gamma_b(B;X)=\sum_{\substack{x\le X\\ x\in\mathcal A_b\cap\mathcal M_b(B)}}1/x ,
 \qquad \Gamma_b(B)=\Gamma_b(B;B).
$$
检验最初的 $L_m$ 步时可以超出 $B$。按 (1287) 的计数，$\mathcal A_b$ 中超过 $X$ 的倒数和为 $O_b(X^{-g_*})$。这只查有没有降到起点以下，不要求查其他逆路。记 $R(B)=B^{-g_0}\exp(-c(\ln B)^{1/3})$，$c>0$ 取足够小。任意固定 $\epsilon>0$ 以及 $1\le X\le B$ 都有
$$
 \boxed{\begin{aligned}
 -O_b(R(B))\ \le\ \Omega_b(B)-\kappa_b\mathscr C-\Gamma_b(B)
      &\le O_{b,\epsilon}(B^{-g_0+\epsilon}),\\
 \Omega_b(B)-\kappa_b\mathscr C
      &=\Gamma_b(B;X)+O_{b,\epsilon}(X^{-g_*}+B^{-g_0+\epsilon}).
 \end{aligned}}\tag{1301}
$$
第二行里不再有 (1256) 的 $X/B$。用于比较的样本增加了一个确定性的短下降检验。这里的 $B^{-g_0+\epsilon}$ 项是有限图的边界误差，不能拿来估计到无穷图的误差。

## 1　多收的项

置 $l=\lfloor\log_2 B\rfloor$。按 (1242) 先从 $\Omega_b(B)$ 减 $Q_{b,l}(B)$。分量最小元 $x\notin\mathcal A_b$ 时，若 $q_B(x)>L_m$，则小于 $x$ 的点已出现在同一图内分量，矛盾。因此 $q_B(x)\le L_m$。当 $q_B(x)\le l+1$，到出口的距离至多 $l$，该分量的正负两笔相等。其余未扣完的总量由 (1298) 控制。把 $Q_{b,l}$ 换成 $\kappa_b\mathscr C$ 用 (1253)。

## 2　少收的项

对于 $x\in\mathcal A_b\cap\mathcal M_b(B)$，只需估计分量中扣掉的短路权。取 $1\le Y\le B$。按相应短路最小源 $m_l(y)$ 是否超过 $Y$ 分开，(1258) 及 (1287) 的同一计数给出
$$
 \boxed{\displaystyle
 \sum_{\substack{y\in\mathcal S_b(B)\\\min C_y\in\mathcal A_b}}
       1/m_l(y)
   \ll_b R(B)+Y/B+Y^{-g_*}.}\tag{1302}
$$
确实 $m_l(y)\le Y$ 的全部贡献由 (1258) 控制。$m_l(y)>Y$ 且 $\min C_y\le Y$ 的部分至多收 $O_b(Y^{1-g_*})$ 笔，每笔不到 $1/Y$。$\min C_y>Y$ 则直接按 $\mathcal A_b$ 的倒数尾。取 $Y=B^{1/(1+g_*)}$，因 $g_* /(1+g_*)>0.058>g_0$，后两项均被 $R(B)$ 吸收。得第一行下界。把 $\Gamma_b(B)$ 截在 $X$ 时再用一次倒数尾即得第二行。

## 3　用于控制平方和

在正号下 $S_1\subseteq\mathcal A_1$，故 (1291) 还能取
$$
 \boxed{\displaystyle
 K(B)=\frac1B+\Gamma_1(B)-1,\qquad
 \lim_{B\to\infty}\Gamma_b(B)=\sum_{m\in\mathcal M_b(\infty)}1/m.}\tag{1303}
$$
极限由 (1301)、(1256) 或对 $\mathcal A_b$ 的可和级数逐项取极限得到。把 $K$ 换成 (1303) 时，时限仍可用 (1289)，只要在那里选 $t=L_{\lceil\log_2 x\rceil}$。这里也看出， $\mathcal A_b$ 的检验虽能控制边界，却不能检验一个通过的固定小源以后会不会永远未合并。
