# 公开范围与发布检查

研究资料的公开版本由九个独立目录、历史数学档案、阅读器和复核脚本组成。[清单程序](scripts/check.py)从各库文件表、归档哈希表和少量入口文件重建应发布的路径集合。

## 文件边界

- 私人审阅底稿、对话与交接链接、原始压缩档、命令历史、扫描断点、可执行文件、软件安装目录和下载的第三方论文不属于公开清单。历史计算中仅含数值或验证摘要的少量记录按纯文本保存。
- 历史 PDF 以去除文档属性的公开副本分发。首次整理时逐页渲染比对了 10 份独立 PDF 共 82 页。部分项目复制同一份 PDF 以支持单独阅读。PDF 中保留经检查的学术引用链接。
- 读者打开离线 HTML 时无需向服务器请求数据。程序与样式在本地，页面限制脚本来源，出站引用使用外部文献地址。原始研究代码供读者自行检查与复算，旧的完整实验可能需要较多内存。
- 公开提交显示发布账号、GitHub 隐私邮箱及提交日期。账号的公开身份和公开研究内容本身不属于匿名信息。

## 如何复查

在根目录运行。文件扫描使用 Python 3.10 以上及 pypdf。扫描 Git 对象时还需要 Git。第三方密钥扫描器可以独立运行，无须上传材料。

~~~sh
python -B -X utf8 scripts/check.py --integrity
python -B -X utf8 scripts/safety.py
python -B -X utf8 scripts/safety.py --staged
python -B -X utf8 scripts/safety.py --commit HEAD
gitleaks git --redact=100 --max-target-megabytes 64 --max-decode-depth 2 .
~~~

[扫描程序](scripts/safety.py)在无参数时只读公开清单中的工作文件。`--staged` 和 `--commit` 分别从 Git 暂存区与指定提交的树读取真实字节，另要求路径集合完全相符。检查涵盖文件模式、软链接、大小、重复路径、完整性、个人标识模式、私有链接、常见凭据、磁盘路径、活跃单元格、网页网络行为和 PDF 元数据、链接、附件及脚本。指纹输出用于比对各个阶段的内容。新增外部域名须先核实来源，再更新清单。提交作者、提交说明、历史引用和远端地址还需分别核对。

初次发布采用从零创建的单条提交，并用 [Gitleaks 8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1) 补充本机扫描。构建器使用 KaTeX 0.19.1，关闭信任选项，避开[早期版本的相关公告](https://github.com/KaTeX/KaTeX/security/advisories/GHSA-238p-pmpm-9mq7)。复核方法见[维护说明](scripts/README.md)。

任何自动检查都有漏报可能。通过检查只表示该公开快照在列明范围内未发现泄露，不能为以后的新增文件提供保证。不要在公开问题描述或复现记录中粘贴密钥、私人路径或未遮盖的日志。
