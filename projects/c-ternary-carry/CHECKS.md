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

- [independent.py](independent.py)　审阅中另写的计算路径。检查范围见[独立审阅](REVIEW.md)。

- [topic.py](assets/25-Inverse/checks/topic.py)　按本库主题摘取的 XXV 有限检查，来源表逐函数记录行段。
- [extra.py](assets/extra.py)　本次补充的小规模精确检查，细目见函数注释。

## 选做的形式化检查

安装独立 Lean 4.19.0 后执行 `python -B -X utf8 verify.py --lean lean`。也可将最后的 lean 换成可执行文件的完整路径。随附 [Tree.lean](assets/25-Inverse/checks/Tree.lean) 为共享原文件，含其他专题的有限命题。核对 28 个公理报告，区分无公理与仅使用标准逻辑公理的结论。该检查不覆盖解析估计、总变差极限或大规模扫描。

## 证据边界

检查通过只表示文件与登记内容相符、列出的有限证书可复核。各研究稿的渐近论证仍需数学审阅。原页导航已移除。未随库提供的历史引用保留文字和原路径，见来源表。本文没有引入新外部假设。
