# 如何复核

[研究导读](README.md) · [文件清单](library/files.json) · [原件对照](library/sources.csv) · [未附历史引文](library/references.csv)

## 一键检查

将整个目录复制到本地。仅需 Python 3.10 或以上版本及其标准库，在包含本文件的目录运行。

~~~text
python -B -X utf8 verify.py --integrity
python -B -X utf8 verify.py
~~~

第一行核对清单、SHA-256、原件映射、主线编号和文内链接。第二行再执行下列有限检查。请勿启用 Python 的 -O 模式。清单不包含自身。来源表的原件指纹来自归档前的研究截面，公开副本的指纹对应本目录的文件。

## 这份快照实际执行的脚本

- [core.py](assets/11-Foundations/checks/core.py)　C01–C08 的整数与分数检查，另附早期追溯用材料。
- [certify.py](assets/18-Front/checks/certify.py)　环表、低区轨道及从 1 出发的入口。
- [locks.py](assets/19-Alternation/checks/locks.py)　7237 单位奇数低区证书、记分与模流量。
- [kernel.py](assets/22-Balance/checks/kernel.py)　有限核、平移和首次命中。
- [energy.py](assets/22-Balance/checks/energy.py)　13 层占有能量表与截断误差。
- [window.py](assets/22-Balance/checks/window.py)　有限窗口与核验表。
- [prefix.py](assets/24-Occupation/checks/prefix.py)　116 行对照摘要中的 48 行独立分类配对，另核查表结构与范围。
- [primitive.py](assets/24-Occupation/checks/primitive.py)　本原频率短阶与大阶摘要。
- [cycles.py](assets/24-Occupation/checks/cycles.py)　40 位和 48 位覆盖表、样本轨道与环长算术。
- [clock42.py](assets/24-Occupation/checks/clock42.py)　两段低区归纳表，未重扫整个低区。
- [clock48.py](assets/24-Occupation/checks/clock48.py)　高段计数、93 个门槛和小样本直算。
- [moments.py](assets/24-Occupation/checks/moments.py)　低区修正上界与 62 层首次到达摘要。
- [dual.py](assets/24-Occupation/checks/dual.py)　53 位归纳、双表和有理算术，未重跑全域扫描。
- [history.py](assets/24-Occupation/checks/history.py)　三进制势差直方图、余项及实修正常数。
- [topic.py](assets/25-Inverse/checks/topic.py)　按本库主题摘取的 XXV 有限检查，来源表逐函数记录行段。
- [extra.py](assets/extra.py)　本次补充的小规模精确检查，细目见函数注释。

## 选做的形式化检查

安装独立 Lean 4.19.0 后执行 `python -B -X utf8 verify.py --lean lean`。也可将最后的 lean 换成可执行文件的完整路径。随附 [Tree.lean](assets/25-Inverse/checks/Tree.lean) 为共享原文件，含其他专题的有限命题。核对 28 个公理报告，区分无公理与仅使用标准逻辑公理的结论。该检查不覆盖解析估计、总变差极限或大规模扫描。

## 归档与重算

下列生成器保留原文。仅提供源码，不捆绑二进制。默认命令不会编译、启动或续跑穷举。原文中的相对命令从 `assets` 解释，示例所用的缓存或可执行文件应另备。辅助模块随附是为了被上述检查导入，不保证它们与本库无关的独立命令行模式。

- [08-Coalescence/checks/windows.cpp](assets/08-Coalescence/checks/windows.cpp)
- [11-Foundations/checks/band.cpp](assets/11-Foundations/checks/band.cpp)
- [24-Occupation/checks/clock42.cpp](assets/24-Occupation/checks/clock42.cpp)
- [24-Occupation/checks/clock48.cpp](assets/24-Occupation/checks/clock48.cpp)
- [24-Occupation/checks/clock_count.cpp](assets/24-Occupation/checks/clock_count.cpp)
- [24-Occupation/checks/descent.cpp](assets/24-Occupation/checks/descent.cpp)
- [24-Occupation/checks/dual.cpp](assets/24-Occupation/checks/dual.cpp)
- [24-Occupation/checks/dual_count.cpp](assets/24-Occupation/checks/dual_count.cpp)
- [24-Occupation/checks/extend.cpp](assets/24-Occupation/checks/extend.cpp)
- [24-Occupation/checks/history.cpp](assets/24-Occupation/checks/history.cpp)
- [24-Occupation/checks/moments.cpp](assets/24-Occupation/checks/moments.cpp)
- [24-Occupation/checks/prefix.cpp](assets/24-Occupation/checks/prefix.cpp)
- [24-Occupation/checks/primary.cpp](assets/24-Occupation/checks/primary.cpp)
- [24-Occupation/checks/primitive.cpp](assets/24-Occupation/checks/primitive.cpp)
- [24-Occupation/checks/sieve.cpp](assets/24-Occupation/checks/sieve.cpp)

## 证据边界

检查通过只表示文件与登记内容相符、列出的有限证书可复核。各研究稿的渐近论证仍需数学审阅。原页导航已移除。未随库提供的历史引用保留文字和原路径，见来源表。本文没有引入新外部假设。
