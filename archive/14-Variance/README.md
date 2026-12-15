# XIV　同前缀的末段奇数步数差与正负号分叉

2026 年 12 月 13 日　[双轨清单](../TRACKS.md) · 本轮审阅原件（审阅底稿留存本地） · [T28 式 (21)](../13-Branching/clocks.md) · [资产索引](../LIBRARY.md)

**本轮给出一个直接控制原始方差的上界。尚未证明它趋零。** 仍按正号快捷步 $T_+(x)=x/2$（偶）或 $(3x+1)/2$（奇）计算，下半区 $1\le x\le2^{i-1}$，共同前缀长度 $k_i=\lfloor13i/25\rfloor+\lfloor\sqrt i\rfloor$。每次先均匀取前缀，再在该类内独立均匀抽两个起点 $x,x'$。

令 $\beta=2/\log_2(4/3)$，$b=\lfloor\beta i\rfloor$，$h=5i-b$。$L_i(x)$ 计第 $b$ 到第 $5i-1$ 步的 **$h$ 个输入**中有几个奇数。采用 S、A 后，[式 (33)](bit.md) 给
$$
 2 I_i^{\rm raw}(5i)
 \le \Pr\!\left(|L_i(x)-L_i(x')|\ge \lceil h/8\rceil\right)+o(1).
$$
在 $L$ 与 $\lfloor0.89L\rfloor$ 的同一列上控制右端就足够。两次各自找到有利子列不够。式中左端的 2 来自两个不同的配对方向。

## 1　真正用到符号的地方

奇后再奇等价于当前整数在正号下模 4 为 3，在负号下为 1。偶后再偶始终对应余数 0。令 $D_i^\sigma$ 为末段中前一种事件的频率减去后一种频率，再对所有下半区起点平均。逐点配上对数高度改变量，得到[有限不等式 (26)–(27)](mod4.md)。正号只需单独核对 3 至 31 的奇数，负号则无须排除任何低点。

[临界高度估计](height.md)把初始高度除以窗口长度后的平均误差控制到 $o(1)$。采用 S，
$$
 I_i^{\rm raw}(5i)\le \Pr(K_+>5i)\le 4D_i^++o(1),
 \qquad
 \liminf_i D_i^-\ge 2/\log_2 3-1.
$$
正号一旦进入 $1\leftrightarrow2$，两种余数都不再产生贡献。负号到达 1 后每一步都产生正贡献。这个区别让[末段二值标签](bit.md)能在 S、A 下替换正号的原始超时标签，却无法替换负号的标签。它不排除正号有其他循环或逃逸轨道。任何这样的轨道都必须在证明消失上界时受到控制。

| 编号 | 本轮结果 | 外部输入与限制 |
|---|---|---|
| T29 | [可变门槛](windows.md)及两类超时的分子拆解 | S、F、P。也可用 S、A、P 去掉不低于 $5i$ 的门槛间增量限制。 |
| T30 | [临界时刻平均对数高度](height.md)为 $o(i)$ | S。合流时保留实际共同状态。 |
| T31–T33 | [模 4 逐点界、永久质量比较与超线性窗口](mod4.md) | 逐点部分无外部输入。原始窗口用 S，永久质量比较再用 A。超线性全程均值若消失，仅用 P 即可排除反例。 |
| T34 | [完整前缀上的 2、3 倍缩放方程](scaling.md) | S。给出满足近似方程但方差趋于 $1/4$ 的二值表。 |
| T35–T36 | [有符号标签替换与两点末段差值](bit.md) | S、A。T36 的尾概率上界待证。用它排除反例再用 P。 |

## 2　新增审阅中的判断

- **门槛推广通过。** $5i,8i,12i,i^2$ 可用同一判据。单纯增大时限会删去有限迟到，方差本身未必单调。高斯近似中约 2141 的尺度只对应一步标准差比较，不能当成渐近转折点或联合律证明。
- **固定倍率的联合约束有用但有局限。** 类均值方程在平均意义成立。把符号引起的平移丢进误差后，可以构造近似满足两个方程、每个前缀都接近五五分的反例族。不能靠这些约束单独证明集中。
- **不重复段的无条件收窄确实成立。** [XIII 不重复段界](../13-Branching/sign.md)取 $h_0\uparrow\log_3 2$ 与任意 $v>H_2(\log_3 2)$，可选中间指数 $v'<v$。每个二幂档的坏点和轨道状态数均为 $O(2^{v'j})$。代入 [XII 第 2 节的最小分支标签计数](../12-Diagnostics/escape.md)，好点在 $j$ 步内首次下穿，时钟组合及起点短区间只带来多项式因子，可由 $2^{(v-v')j}$ 吸收。再取 $v<q$ 即有倒数幂和收敛。无条件门槛为 $H_2(\log_3 2)=0.949955527\ldots$，仍高于带 B 的 $0.947106524\ldots$。本轮按轨二任务范围保留此审阅说明，未改轨一编号或启动形式化。T18 暂缓停时优化，分支质量问题仍然开放。

## 3　精确计算到第 30 档

[时钟及吸引域表](checks/windows.csv)和[模 4 逐点表](checks/residues.csv)以 `sign,i,rule` 对应。每张表 168 行，涵盖两个符号、21 个尺度和四种时限。第 30 档每个符号完整覆盖 536,870,912 个起点。下表给出原始有向方差，正号上界按 (27) 逐类截平。末段从 $b$ 算到本行时限之前。

| $i$ | 时限 | 正号实测 | 正号有限上界 | 负号实测 |
|---:|---:|---:|---:|---:|
| 28 | 140 | 19.21070% | 20.13270% | 20.18078% |
| 28 | 224 | 1.52803% | 1.97498% | 21.86593% |
| 28 | 336 | 0.01462% | 0.02248% | 21.92566% |
| 28 | 784 | 0 | 0 | 21.92601% |
| 30 | 150 | 19.29264% | 20.21411% | 20.11534% |
| 30 | 240 | 1.40981% | 1.84348% | 21.90548% |
| 30 | 360 | 0.01187% | 0.01890% | 21.96228% |
| 30 | 900 | 0 | 0 | 21.96256% |

**防止误读。** 正号第 30 档中最长有限时钟为 602，最早取到它的起点为 268,549,803。$i^2=900$ 时为零只能确认这个有限区间。负号第 30 档确认 174,354,092 个起点进入 5 循环，187,036,866 个进入 17 循环，其余 175,479,954 个到 1。按原始标签，第 30 档的 $i^2$ 方差为 21.96256%。此时末段新标签却全部为 1，方差为零。只有正号下的误报控制成立。

在第 28 档的 $5i$ 门槛，$h=6$，正号 $D_i^+=-0.00885534\ldots$。若删掉初始高度项，有限上界甚至会变成负数。以 $1/8$ 直接切分新标签，正号漏判 23,381,854 个，占全部起点 17.42%。因此小尺度务必使用 (27) 的完整有限界。[同前缀对表](checks/gap.csv)另给出 76 组末段奇数步数差分解。式 (33) 的消失误差不能在这些尺度直接设为零。

## 4　复算与计数口径

```sh
python -B 14-Variance/checks/verify.py
python -B 14-Variance/checks/verify.py --direct 18
```

[Python 校验](checks/verify.py)只使用标准库。默认对两种符号到第 15 档逐步重算，本轮已跑到 18。全部 168 行均核对两套程序的原始超时数与方差分子，$i\le28$ 的 $5i$ 同时与 XIII 的 [lower.csv](../13-Branching/checks/lower.csv) 对照。临界步数用 $4^b\le4^i3^b$ 和下一整数的反向不等式逐行核实。

- [windows.cpp](checks/windows.cpp) 先按首次降到已知点计算时钟，超过预设的路径长度或整数范围立即报错。负号只有真正命中已核实的循环才记作永久不达。`rule` 依次为 $5i,8i,12i,i^2$。`within`、`permanent`、`late_fast`、`basin_fast`、`basin_late`、`v5`、`v17` 均除以 `den`。`mixed` 数混合前缀类，`minority` 数少数标签起点。
- [residues.cpp](checks/residues.cpp) 按 11 步一块复算，用最低 12 位确定块内每个输入的模 4 余数，另按实际终点独立判定超时。`hit` 与 `zero` 分别累计指定余数和余数 0。`budget` 为式 (26) 右端总和，`eligible` 为通过必要条件的点数。`variance_cap`、`raw_within`、`alarm_within` 用前一表同档 `den` 作分母。`alarm` 按 $8S_x\ge h$，`missed`、`false_alarm` 是与真实超时比较的两个方向的误差个数，除以 `M` 得总体比例。
- [gap.cpp](checks/gap.cpp) 使用相同的分块递推，对 10–28 档的 $5i,12i$ 收集同前缀内的有序对。`split` 是真分流数，`large_gap` 是计数差达标数，`both` 是交集，`same_large` 和 `split_small` 分别对应两个差集，分母都是 `den`。Python 直接复算还逐对检查两者的交集。
- 注意 `end_le2` 记录时限末状态不超过 2 的个数，和首次到 1 的计数含义不同。正号按第 $t-1$ 步的状态是否属于 $\{1,2\}$ 判定 $K\le t$，负号按第 $t$ 步是否为 1。

从项目根目录，在 MSVC 开发者 PowerShell 重建两份大表时可使用以下命令。生成在临时目录的表仅供比对。

```powershell
New-Item -ItemType Directory -Force -Path tmp | Out-Null
cl.exe /nologo /std:c++17 /EHsc /O2 /Fo:tmp\windows.obj /Fe:tmp\windows.exe 14-Variance\checks\windows.cpp
.\tmp\windows.exe | Set-Content -Encoding ascii -LiteralPath tmp\windows.csv
cl.exe /nologo /std:c++17 /EHsc /O2 /Fo:tmp\residues.obj /Fe:tmp\residues.exe 14-Variance\checks\residues.cpp
.\tmp\residues.exe | Set-Content -Encoding ascii -LiteralPath tmp\residues.csv
cl.exe /nologo /std:c++17 /EHsc /O2 /Fo:tmp\gap.obj /Fe:tmp\gap.exe 14-Variance\checks\gap.cpp
.\tmp\gap.exe | Set-Content -Encoding ascii -LiteralPath tmp\gap.csv
python -B 14-Variance/checks/verify.py --direct 18 --windows tmp/windows.csv --residues tmp/residues.csv --gap tmp/gap.csv
```
