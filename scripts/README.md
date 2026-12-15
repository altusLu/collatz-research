# 复核与重建

[仓库首页](../README.md) · [安全范围](../SECURITY.md) · [历史档案](../archive/LIBRARY.md)

## 阅读和复算

解压后用浏览器打开仓库或任一项目的 `index.html`。离线页以 MathML 排版公式，不加载站外字体和脚本。文献链接只有在主动打开后才访问外部页面。若只读正文，也可直接使用 Markdown。

以下命令以仓库根目录为工作目录，使用 Python 3.10 或以上版本。数学复核只需标准库。请保持断言开启。

~~~sh
python -B -X utf8 scripts/check.py --integrity
python -B -X utf8 scripts/check.py
python -B -X utf8 scripts/check.py --lean lean
~~~

第一条校验归档、581 条记录、Markdown 和阅读器的本地文件链接，以及各项目声明的文件指纹。第二条另执行九库列出的有限程序。同一证明工具在独立库中允许重复运行。第三条为包含 Lean 的 A、C、D 和主线增加 [Lean 4.19.0](https://github.com/leanprover/lean4/releases/tag/v4.19.0) 的有限结构检查。若执行文件不在搜索路径上，可替换最后一个参数。没有重跑所有历史扫描，也没有形式化解析极限和原创性判断。

只复核 A、B、C 的新增程序时可运行

~~~sh
python -B -X utf8 projects/a-inverse-moments/independent.py
python -B -X utf8 projects/b-primitive-sieve/independent.py
python -B -X utf8 projects/c-ternary-carry/independent.py
~~~

每个独立目录的 `verify.py` 支持 `--integrity`。每个 `CHECKS.md` 列明证书、历史扫描和可选依赖的界限。各 `library/sources.csv` 保留来源行段、原件哈希与公开副本哈希，`library/files.json` 列出该项目的公开文件并排除自身。

## B 的大表重放

常规检查会重组四环余数、核对严格不等式并用朴素卷积交叉检查小表。要重新计算深度 22 的二进制表和深度 17 的三进制表，进入 [B 的检查目录](../projects/b-primitive-sieve/assets/24-Occupation/checks/primitive.cpp) 所在文件夹。使用支持 128 位无符号整数的 C++17 编译器，预留数 GiB 内存。下例为类 Unix 环境。

~~~sh
clang++ -O3 -std=c++17 -pthread primitive.cpp -o primitive
python -B -X utf8 primitive.py --report --replay ./primitive --threads 4
~~~

Windows 可使用支持该整数类型的 clang++，将输出和 `--replay` 参数改为 `primitive.exe`。程序用临时表与证书逐行比较，运行结束后清理自己的临时表。复查旧程序前请阅读其说明，部分历史命令会写入计算文件或依赖未发布的扫描断点。

## 生成便携包

~~~sh
python -B -X utf8 scripts/bundle.py
~~~

仅将各项目清单中的文件与清单自身打包。程序在 `local/downloads` 输出九个独立 ZIP 和一份 SHA-256 校验表，并重新读取、核对每个条目。目标已有同名文件时停止，避免覆盖先前的分发包。

## 重建页面

只在需要更新排版或正文时安装构建工具。使用 Node.js 22.12 以上、锁文件中的 KaTeX 和 Marked。依赖仅在构建时使用，发布包不带依赖目录。

~~~sh
npm ci --prefix scripts/reader --ignore-scripts --no-audit --no-fund
python -B -X utf8 scripts/rebuild.py
python -B -X utf8 scripts/catalog.py
~~~

默认只读并比对结果。确认文本、来源和代码变化后，在相应 Python 命令末尾加 `--write`，更新阅读器与公开文件哈希。项目的源文件清单和归档成员列表是显式的。添加或删除文件时同步修改对应清单，涉及来源时另核对 `sources.csv`，再重新运行完整性检查。构建脚本只用于已审查的本库文稿。

## 发布复查

安全扫描额外使用 pypdf，本次复核使用 6.21.4。运行方式和覆盖边界见[安全说明](../SECURITY.md)。重新生成的指纹只能检测记录以后的变化，无法判定数学结论或作者身份。
