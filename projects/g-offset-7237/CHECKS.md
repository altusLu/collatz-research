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

- [certify.py](assets/18-Front/checks/certify.py)　环表、低区轨道及从 1 出发的入口。
- [locks.py](assets/19-Alternation/checks/locks.py)　7237 单位奇数低区证书、记分与模流量。
- [prefix.py](assets/24-Occupation/checks/prefix.py)　116 行对照摘要中的 48 行独立分类配对，另核查表结构与范围。
- [extra.py](assets/extra.py)　本次补充的小规模精确检查，细目见函数注释。

## 归档与重算

下列生成器保留原文。仅提供源码，不捆绑二进制。默认命令不会编译、启动或续跑穷举。原文中的相对命令从 `assets` 解释，示例所用的缓存或可执行文件应另备。辅助模块随附是为了被上述检查导入，不保证它们与本库无关的独立命令行模式。

- [24-Occupation/checks/prefix.cpp](assets/24-Occupation/checks/prefix.cpp)

## 证据边界

检查通过只表示文件与登记内容相符、列出的有限证书可复核。各研究稿的渐近论证仍需数学审阅。原页导航已移除。未随库提供的历史引用保留文字和原路径，见来源表。本文没有引入新外部假设。
