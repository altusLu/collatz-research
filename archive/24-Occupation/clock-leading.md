# XXIV　T408　原负尾比例在有限长度必先亏掉的一项

[总览](README.md) · [原比例](negative-ratio.md) · [校准后的估计](clock-shift.md) · [式 (221) 上界](clock-energy.md)

记号同 (1064)，$q\equiv N\bmod2$，$t=h_+=N-\kappa q+O(1)$。对 $l\to\infty$，
$$
 \boxed{\begin{aligned}
 \frac{B(t,q)}{B(N,q)}
   &=1-\frac{\kappa q^3}{2N^2}+O(q/N),\\
 c\,U_M/M-C/M
   &\le 1-R_l-\frac{\kappa q^3}{2N^2}
           \le C(1+U_M)/M .
 \end{aligned}}\tag{1070}
$$
右侧的误差尺度 $M^{-1}\asymp q/N$。第一行纯属两个整数二项表的差。第二行才使用实际轨道。因此即使有 $p=1$，也不能预期未校准的 $R_l$ 在无穷多行达到 1。

## 1　只用相邻格，保留差值的符号

在 $t\le h\le N,\ h\equiv q\bmod2$，二步卷积及望远镜求和给
$$
 \boxed{\begin{aligned}
 B(h+2,q)-B(h,q)&=\tfrac14(p_h(q-2)-p_h(q))
                      =\frac{q-1}{2(h-q+2)}p_h(q),\\
 2\sum_{s\ge q}s\,p_h(s)&=(h+q)p_h(q).
 \end{aligned}}\tag{1071}
$$
次行只要将 $2s\,p_h(s)$ 写成 $(h+s)p_h(s)-(h+s+2)p_h(s+2)$。由 (1061) 第一行和向外的几何衰减，$\sum_{s\ge q}(s-q)p_h(s)\ll (h/q)B(h,q)$。因此
$$
 \frac{B(h+2,q)}{B(h,q)}-1
   =\frac{q-1}{(h-q+2)(h+q)}
                 (q+O(h/q))
   =\frac{q^2}{N^2}+O(1/N).
$$
这里 $q\asymp\sqrt{N\ln N}$，$|h-N|=O(q)$，故 $q^3/N^3=o(1/N)$。对数求和共 $(N-t)/2=\kappa q/2+O(1)$ 次，再取指数，二次误差 $O(q^6/N^4)=o(q/N)$。这就证明首式。

## 2　真实轨道上的结论

恒等式 $R_l=V_l B(t,q)/B(N,q)$ 给
$$
 1-R_l=1-B(t,q)/B(N,q)+(1-V_l) B(t,q)/B(N,q).
$$
比值正且趋于 1，(1064) 给 (1070)。特有
$$
 \boxed{\displaystyle
 \liminf_{l\to\infty}
 \frac{\sqrt N}{(\ln N)^{3/2}}\,(1-R_l)
        \ \ge\ \frac{\kappa}{2(\ln2)^{3/2}}>0.}\tag{1072}
$$
若 $U_M=o(\ln N)$ 则取极限且等号成立。反过来，若沿一列左侧的被取极限量趋于这个常数，(1070) 迫使同一列 $U_M=o(\ln N)$，特别地 $z=0$。没有推出 $p=1$ 必有这么快的收敛。

式 (1046) 的上极限等价命题仍然成立。这里排除的是用 $R_l\ge1$ 的无限多次有限验证来证明它的思路。实际缺额中，观察时长本身造成的正项比 $1/M$ 大一个对数因子。若要用一次计数直接代回平方和，可取 [式 (1069)](clock-energy.md) 的分母，或在 $1-R_l$ 中先减去本页的显式项再取正部。
