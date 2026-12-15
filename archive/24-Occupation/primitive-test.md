# XXIV　T506　速率筛查的幂次节省超过 0.06603

[总览](README.md) · [按频率分层](primitive.md) · [整数环](primitive-ring.md) · [四块的两端](primitive-cut.md) · [复核](checks/primitive.py) · [代入式 (221)](primitive-energy.md)

取 $p=5/8$。用 (1346)–(1348) 对下表给出的数值作整数比较。$P_h$ 只取在第 $h$ 层出现的单位频率，$d$ 是 (1345) 的可用指数。
$$
 \boxed{\begin{array}{c|r|r|c|c}
 q&h&\sum v&P_h\text{ 的严格上界}&d\\ \hline
 2&22&9007199252093149&0.0000034075&0.999995\\
 3&17&9007199164339343&0.00242873&0.997872
 \end{array}}\tag{1352}
$$
注意表中 $P_h$ 已向上放宽。检验 (1345) 时程序使用 (1346) 原来的有理上界。令 $t=(1-d)\ln q>0$，用向下取整的 $\ln q$ 算 $1+t+t^2/2+t^3/6\le c$，即可向下估计 $(c-1)c^{h-1}$。程序还把可取 $d$ 从小到大二分至 $10^{-9}$。

## 1　短小的一侧也保留完整字

由 (1349)，此时
$$
 \boxed{\begin{aligned}
 d_*&=0.99840275,\qquad h_p<0.950064,\qquad\gamma_p<0.464974,\\
 1-(4h_p-d_*)/3 &>0.0660489,\\
 1-(4h_p-d_*)/3-(\gamma_p+1/4)\frac4{3\cdot65536}
       &>0.0660343.
 \end{aligned}}\tag{1353}
$$
后两行直接用对数的有理区间检验，保留未取整的 $h_p,\gamma_p$。最后完整的 $k$ 位只查低位，用二进制指数；若四块都用两个指数中较小者，会损失最后一块带来的节省。

取 $L_m=m+\lfloor m/3\rfloor$，$\mu=1/65536$。对 (1349) 的四种偏移、任何 $|I|\le2^m$，有
$$
 \boxed{\displaystyle
 \#\{x\in I\cap\mathbb N:\lambda A_i(x)-i\ge-D,\quad0\le i\le L_m\}
   \ll\begin{cases}
       2^{(1-0.06603)m},&0\le D\le\mu L_m+2,\\
       2^{(1-0.066048)m},&D\ge0,\quad D=o(m).
   \end{cases}}\tag{1354}
$$
第二行对各个给定的次线性容差包络成立，阈值可以依赖于包络。由 (1353) 的严格余量吸收 $o(m)$。若多读至 (1122) 的 $m+\lfloor8m/15\rfloor$ 位，只需先用较短的前缀；若同时把 $D$ 放宽到较长时限对应的数值，须把 (1353) 中 $4/3$ 换成 $23/15$ 重新比较，仍大于 $0.06603$。读得短时成立的计数界可用于读得更长的必要条件，反向一般不行。

## 2　重算范围

大表为 [二进制 22 位](checks/primitive2_22.csv) 与 [三进制 17 位](checks/primitive3_17.csv)。[二进制 8 位](checks/primitive2_8.csv)、[三进制 6 位](checks/primitive3_6.csv) 另用两重循环逐项卷积，核对四个模数下的结果与完整整数。默认核验并不重建大表。全量重算先按总览编译 [primitive.cpp](checks/primitive.cpp)，然后运行

~~~powershell
python -B -X utf8 24-Occupation/checks/primitive.py --report --replay tmp\primitive.exe --threads 6
~~~

本页的有限表只用于证明四重碰撞的指数。间距部分仍有依赖 (409) 的非显式门槛，不从 (1354) 推断在某个已给定的整数区间上例外数小于 1。
