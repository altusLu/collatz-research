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

- [kernel.py](assets/22-Balance/checks/kernel.py)　有限核、平移和首次命中。
- [energy.py](assets/22-Balance/checks/energy.py)　13 层占有能量表与截断误差。
- [window.py](assets/22-Balance/checks/window.py)　有限窗口与核验表。
- [cycles.py](assets/24-Occupation/checks/cycles.py)　40 位和 48 位覆盖表、样本轨道与环长算术。
- [clock42.py](assets/24-Occupation/checks/clock42.py)　两段低区归纳表，未重扫整个低区。
- [clock48.py](assets/24-Occupation/checks/clock48.py)　高段计数、93 个门槛和小样本直算。
- [moments.py](assets/24-Occupation/checks/moments.py)　低区修正上界与 62 层首次到达摘要。
- [dual.py](assets/24-Occupation/checks/dual.py)　53 位归纳、双表和有理算术，未重跑全域扫描。
- [history.py](assets/24-Occupation/checks/history.py)　三进制势差直方图、余项及实修正常数。
- [extra.py](assets/extra.py)　本次补充的小规模精确检查，细目见函数注释。

## 归档与重算

下列生成器保留原文。仅提供源码，不捆绑二进制。默认命令不会编译、启动或续跑穷举。原文中的相对命令从 `assets` 解释，示例所用的缓存或可执行文件应另备。辅助模块随附是为了被上述检查导入，不保证它们与本库无关的独立命令行模式。

- [24-Occupation/checks/clock42.cpp](assets/24-Occupation/checks/clock42.cpp)
- [24-Occupation/checks/clock48.cpp](assets/24-Occupation/checks/clock48.cpp)
- [24-Occupation/checks/clock_count.cpp](assets/24-Occupation/checks/clock_count.cpp)
- [24-Occupation/checks/descent.cpp](assets/24-Occupation/checks/descent.cpp)
- [24-Occupation/checks/dual.cpp](assets/24-Occupation/checks/dual.cpp)
- [24-Occupation/checks/dual_count.cpp](assets/24-Occupation/checks/dual_count.cpp)
- [24-Occupation/checks/extend.cpp](assets/24-Occupation/checks/extend.cpp)
- [24-Occupation/checks/history.cpp](assets/24-Occupation/checks/history.cpp)
- [24-Occupation/checks/moments.cpp](assets/24-Occupation/checks/moments.cpp)
- [24-Occupation/checks/primary.cpp](assets/24-Occupation/checks/primary.cpp)
- [24-Occupation/checks/sieve.cpp](assets/24-Occupation/checks/sieve.cpp)

## 证据边界

检查通过只表示文件与登记内容相符、列出的有限证书可复核。各研究稿的渐近论证仍需数学审阅。原页导航已移除。未随库提供的历史引用保留文字和原路径，见来源表。本文没有引入新外部假设。
