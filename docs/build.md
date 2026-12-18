# Windows、Linux 和 macOS 使用指南

## 路线一　只维护 Git

1. 打开 [Use this template](https://github.com/hh-Sunny/chdthesis/generate)，选择自己的账号，建立 **Private** 仓库。确认仓库名称旁显示 Private。请勿把实际论文提交到公开模板或公开分支。
2. 在自己的仓库编辑 `main.tex`、`chdsetup.tex`、`data/` 和 `bib/chd.bib`。可以用 GitHub 网页编辑，也可以在 Windows 用 GitHub Desktop，或在 Linux 用 Git 命令行。文件保存为 UTF-8。只在允许将材料存放在 GitHub 的情况下使用云端路线。
3. 将改动推送至 `main` 或 `master`。打开自己仓库的 **Actions → Build thesis**，选择对应提交，在页面下方 **Artifacts** 下载 `pdf-Linux` 和 `word-Linux`。首次创建、只改说明或需要重试时，也可以在此页面点 **Run workflow**。如未看到入口，检查仓库是否启用 Actions，以及组织是否允许相关操作。
4. PDF 压缩包里 `thesis/main.pdf` 是按主文件配置生成的论文，`review/main.pdf` 是该学位的匿名稿。Word 压缩包里是 `draft.docx`。先打开封面和目录核对版本。构建产物请求保留 7 天，请自行保存关键版本，私有仓库的 Actions 用量和保留期受账号设置影响。[GitHub 下载说明](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)

模板仓库会在 Windows 和 Linux 上测试四种稿件。个人私有仓库日常只运行 Linux，避免重复构建。其他公开副本默认跳过这条流程。**公开副本中的源文件仍然是公开的。** 私有仓库读者也能看到构建产物。只上传论文 PDF 与 Word 批注稿，不上传编译缓存或本地记录。

### 哪些文件会同步

- 日常保留 `\documentclass[academic]{chdmaster}` 或 `\documentclass[professional]{chdmaster}`。云端会额外生成匿名稿。如果在主文件手动加了 `review`，两个目录都会是匿名稿。
- 云端仅能读取提交到仓库的内容。在获准使用的私有仓库中，把可同步的配置写入 `chdsetup.tex`。个人签名、未授权材料和 AI 交互记录请留在本地。`private/` 默认忽略，云端无法使用其中的覆盖项。
- 如需随仓库同步已获准使用的说明，可将脱敏版本另存为 `data/disclosure.tex`，并按学院要求在 `main.tex` 引用。不要在远程构建中引用仅存在于本地的文件。公开仓库中的 `docs/` 图和动图是固定样例，改论文后请打开自己生成的 PDF。
- 跨电脑时先在另一台机器拉取最新提交。文件路径用正斜杠，大小写必须一致。只在同步完成后换设备编辑同一个章节。私有模板副本独立维护，不会自动合并上游改动。

## PDF 只显示数字，中文消失怎么办？

先看[目录样图](contents.png)。部分阅读器没有随附 Adobe-GB1 字符映射表。即使 PDF 已经嵌入了中文字体，也可能漏掉整段中文。试用新版本的 Actions 下载包，或在本机装好下面的工具后运行 `python thesis.py daily`，打开 `build/thesis/main.pdf` 或 `build/review/main.pdf`。

[构建工具](../tools/portable_pdf.py)只为缺少 ToUnicode 的 Fandol 中文字体补写映射，保留正文、书签和目录链接。已有映射的字体保持原样。直接运行 `xelatex` 或 `latexmk` 不经过这一步。遇到旧版 PDF 无法重新编译时，可以先用系统自带的 PDF 阅读器试读。

## 路线二　本地编译

仅生成 PDF 可安装完整的 TeX Live 2026 或 MacTeX，在根目录运行 `latexmk -xelatex main.tex`。如果需要下面的辅助命令，推荐 Python 3.12。无需 Make。下述命令从含 `thesis.py` 的目录运行。

**Windows PowerShell**　安装 TeX Live 并勾选加入 PATH，安装 Python 后重新打开终端。下面直接调用虚拟环境，避免修改 PowerShell 的执行策略。

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe thesis.py doctor
.\.venv\Scripts\python.exe thesis.py daily
```

**Ubuntu / Debian**　如已安装完整 TeX Live，可跳过系统包中的 TeX 组件。发行版仓库的 TeX 版本可能较旧，使用新版国标样式时优先用更新后的 TeX Live。

```sh
sudo apt install python3-venv latexmk texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-bibtex-extra texlive-fonts-recommended texlive-pictures lmodern
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python thesis.py doctor
python thesis.py daily
```

**macOS**　安装 MacTeX 和 Python 之后，执行 Linux 示例中从 `python3 -m venv` 开始的命令。

| 命令（在 Python 环境内） | 输出或用途 |
| --- | --- |
| `python thesis.py doctor` | 查看本机引擎、关键宏包和 Word 依赖 |
| `python thesis.py init` | 在 `private/` 建立个人配置、研究记录、AI 声明草稿，保留同名已有文件 |
| `python thesis.py thesis` | 按主文件编译到 `build/thesis/main.pdf` |
| `python thesis.py review` | 匿名稿写入 `build/review/main.pdf` |
| `python thesis.py daily` | 编译当前配置和匿名稿，查看排版及隐名检查 |
| `python thesis.py check` | 从默认学硕配置编译检查四种组合，也可以用 `all` 只编译。主文件已选专硕时两个学位目标会重复 |
| `python thesis.py preflight` | 在 daily 基础上检查常见占位信息。原始示例应触发提醒，未通过时返回非零状态 |
| `python thesis.py example` | 重新生成交通算例的两个 TeX 文件，详见[图表说明](figures.md) |
| `python thesis.py word` | 先编译当前配置，再导出 `build/word/draft.docx` |

有 Make 时也可用 `make daily`、`make word` 等同名命令。Windows 上请将表中的 `python` 替换为 `.\.venv\Scripts\python.exe`。虚拟环境只需创建一次。

## Word 能保留哪些内容

[导出脚本](../tools/word.py)将中英文摘要、正文、参考文献和附录转换为可批注副本。表格和常用数学公式在示例中是可编辑的 Word 对象，TikZ 折线图转成 300 dpi 图片。章节、图表、带标签的公式和引用使用导出时的编号。文献根据 BibTeX 已编译条目写出，编号和文献均为静态文本。

- 封面、声明、名单、自动目录、成果页、致谢和原论文页眉页脚不随批注稿导出。批注稿也不自动隐名。如果学院要求完整 Word 文件，请预留套用官方封面、重建目录、调整分页和复核页码的时间。
- 以 LaTeX 源码为主，导师批注后逐条回填。再次导出会覆盖同名批注稿，请把带评语的版本另存。复杂宏、自定义条件、多栏表、外部 PDF 图片或跨页浮动体需要另行处理。图像优先使用本地 PNG 或 JPEG，常规引用优先使用 `\cite`、`\ref` 和 `\eqref`。
- 若 Word 失败，已成功上传的 PDF 仍可下载。查看 `build/word/body.tex` 和本地导出报错，核对 [Pandoc 支持范围](https://pandoc.org/MANUAL.html)。先用最复杂的一章试转，再决定交稿方式。

## 排查问题

1. **本机找不到命令。** 检查 `doctor`，重新打开终端，确认已进入安装依赖的 Python 环境。云端缺少新加的宏包时，按需补充 [工作流](../.github/workflows/thesis.yml) 中的 `tlmgr install` 列表。
2. **找不到图片或章节。** 检查名称大小写、文件是否已提交、是否只存在于 `private/`。默认忽略 PDF。如需上传已获准的论文插图 PDF，为其单独添加忽略例外。不要放开所有 PDF。
3. **有问号、缺字或越界。** 打开 `build/稿件目录/main.log`、`main.blg` 或 `build.txt`，从第一条报错开始。重点检查重复标签、缺失文献键、特殊字符和过宽的公式或表格。仅在本机使用已安装整套对应字体的 `windows` 选项，云端保留默认字体。
4. **匿名检查报警。** 检查稿件实际文字、书签和作者属性。可在本地 `private/deny.txt` 每行写一个至少两字符的待查词。检查会匹配普通文本配置中的姓名、学号和敏感词，可能误报或漏报，无法识别所有自定义宏、图片和扫描件。只把确认过的匿名 PDF 单独交给评审。
