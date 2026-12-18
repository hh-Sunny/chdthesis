# 长安大学硕士学位论文 LaTeX 模板

默认学硕，可切换专硕。Windows、Linux 和 macOS 都可以写。只用 Git 同步时，GitHub Actions 会自动生成正式 PDF、匿名 PDF 和 Word 批注稿。

**[用模板创建私有仓库](https://github.com/hh-Sunny/chdthesis/generate)**　·　[下载 ZIP](https://github.com/hh-Sunny/chdthesis/archive/refs/heads/main.zip)　·　[分步图解和可复制代码](docs/start.md)　·　[封面预览](docs/cover.png)　·　[目录预览](docs/contents.png)　·　[第二章](docs/method.png)　·　[第三章](docs/results.png)

## 正文分几章，分别写在哪？

这篇短样稿有 **四章正文和单列的结论**。打开 [chapters/](chapters) 就能逐章写作。[main.tex](main.tex) 中的 `\input` 决定阅读顺序。四章是演示用的安排，按需要增减即可。

**第一次试写**　用 [Use this template](https://github.com/hh-Sunny/chdthesis/generate) 创建自己的 **Private** 仓库。打开 [intro.tex](chapters/intro.tex)，在 `\section{研究背景}` 下写一句话，保存并推送，再到 [Actions 下载 PDF](docs/build.md)。材料不允许上云时，请下载 ZIP 在本机使用。

[看样稿目录](docs/contents.png)　·　[跟着五步图解练习](docs/start.md)　·　[看 32 秒完整演示](docs/quickstart.gif)　·　[Windows 和 Linux 使用说明](docs/build.md)

### 一章一个文件

点击文件名查看源码，点击动图可以放大。示例中的文字、数据、图表和结论都需要换成自己的内容。

| 论文部分与文件 | 在这里写什么 | 操作动图 |
| --- | --- | --- |
| **第一章　绪论**<br>[intro.tex](chapters/intro.tex) | 交代背景和研究问题。在小节标题下直接写中文，空一行开始下一段。 | <a href="docs/howto/intro.gif"><img src="docs/howto/intro.gif" alt="在绪论标题下编辑中文并用空行分段" width="360"></a> |
| **第二章　数据与预测方法**<br>[method.tex](chapters/method.tex) | 写数据来源、单位、方法和评价指标。每个步骤可以用 `\section` 另起一节。 | <a href="docs/howto/method.gif"><img src="docs/howto/method.gif" alt="用 section 新增 2.2 滚动预测" width="360"></a> |
| **第三章　预测结果与误差分析**<br>[results.tex](chapters/results.tex) | 先列出结果，再分小节解释。这里演示怎样写出 3.2.1 和 3.2.2。 | <a href="docs/howto/results.gif"><img src="docs/howto/results.gif" alt="用 subsection 生成 3.2.1 和 3.2.2" width="360"></a> |
| **第四章　评价权重的影响**<br>[discussion.tex](chapters/discussion.tex) | 引用第三章的表 3.1，讨论改变一个条件后，前面的结论是否仍然成立。 | <a href="docs/howto/discussion.gif"><img src="docs/howto/discussion.gif" alt="在第四章用 ref 引用第三章的表 3.1" width="360"></a> |
| **结论**<br>[conclusion.tex](chapters/conclusion.tex) | 回答研究问题，交代局限。保留 `\extraheading{结论}`，单列且不编章号。 | <a href="docs/howto/conclusion.gif"><img src="docs/howto/conclusion.gif" alt="在结论中分别写结论和研究局限" width="360"></a> |
| **可选练习　加第五章**<br>[main.tex](main.tex) · [完整代码](docs/start.md) | 新建 `chapters/validation.tex`。在第四章与结论之间加入 `\input{chapters/validation}`。 | <a href="docs/howto/add.gif"><img src="docs/howto/add.gif" alt="创建 validation.tex，加入 main.tex 并检查第五章" width="360"></a> |

**章和节怎么区分？** 以 [第三章源码](chapters/results.tex) 为例，LaTeX 自动按层级生成[目录](docs/contents.png)。不用在标题里手写数字。

```tex
\chapter{预测结果与误差分析}      % 第三章，另起一页
\section{逐时段预测结果}          % 3.1
\section{流量转折时的差异}        % 3.2
\subsection{第五时段的回落}       % 3.2.1
这里写对第五时段的分析。

\subsection{第六时段的回升}       % 3.2.2
这里写对第六时段的分析。
```

只想加一节时，在当前章里加 `\section{标题}` 就够了。想调整整章顺序时，移动 [main.tex](main.tex) 里的对应 `\input` 行。上面的代码展示标题层级，实际编辑时保留原有的 `\label` 标签，让其他章节能继续引用。

### 封面、摘要和尾页

| 论文部分与文件 | 操作要点 | 操作动图 |
| --- | --- | --- |
| **学硕与专硕**<br>[main.tex](main.tex) | 默认 `academic`。专硕改成 `professional`，再到 [chdsetup.tex](chdsetup.tex) 核对专业字段。 | <a href="docs/howto/degree.gif"><img src="docs/howto/degree.gif" alt="在 main.tex 将学硕切换为专硕" width="360"></a> |
| **题目、作者、导师和日期**<br>[chdsetup.tex](chdsetup.tex) | 修改第二对花括号里的文字。中英文题目分别填写。学号不用加校码 `10710-`。 | <a href="docs/howto/setup.gif"><img src="docs/howto/setup.gif" alt="填写封面中英文题目和作者、导师" width="360"></a> |
| **摘要和关键词**<br>[abstract.tex](chapters/abstract.tex) | 先写问题和方法，再写主要结果。中英文两段都要改，逐项核对数字和单位。 | <a href="docs/howto/abstract.gif"><img src="docs/howto/abstract.gif" alt="撰写中英文摘要并核对数据和关键词" width="360"></a> |
| **附录**<br>[appendix.tex](chapters/appendix.tex) | 放补充材料或复算步骤。这里的 `\chapter` 会自动排成附录 A。 | <a href="docs/howto/appendix.gif"><img src="docs/howto/appendix.gif" alt="在附录中写复算步骤，查看附录 A" width="360"></a> |
| **研究成果**<br>[publications.tex](chapters/publications.tex) | 正式稿和匿名稿分开写，只填真实成果。按学院要求核对可保留的信息。 | <a href="docs/howto/publications.gif"><img src="docs/howto/publications.gif" alt="分别填写正式与匿名版本的研究成果" width="360"></a> |
| **致谢**<br>[acknowledgements.tex](chapters/acknowledgements.tex) | 在标题下写实际得到的帮助。模板在匿名稿中跳过这一页。 | <a href="docs/howto/thanks.gif"><img src="docs/howto/thanks.gif" alt="撰写致谢并确认匿名稿跳过该页" width="360"></a> |

### 插图、表格、公式和引用

| 要做什么 | 操作要点 | 操作动图 |
| --- | --- | --- |
| **插入图片**<br>[figures/](figures) · [第二章](chapters/method.tex) | 图片放进 `figures/`，在章节里用 `\includegraphics`。图题在下方，图片与章节一起提交。 | <a href="docs/howto/image.gif"><img src="docs/howto/image.gif" alt="上传图片至 figures 并用 includegraphics 插图" width="360"></a> |
| **三线表**<br>[第四章](chapters/discussion.tex) · [完整代码](docs/figures.md) | 表题放在表格上方，用 `&` 分列，用 `\\` 换行。第三章还有[从 CSV 生成的表格](examples/rows.tex)。 | <a href="docs/howto/table.gif"><img src="docs/howto/table.gif" alt="在第四章三线表中用分列符录入一行数据" width="360"></a> |
| **编号公式**<br>[第二章](chapters/method.tex) | 把公式放在 `equation` 环境里，用 `\label` 命名，在文中用 `\eqref` 引用。 | <a href="docs/howto/equation.gif"><img src="docs/howto/equation.gif" alt="在 equation 公式上加标签并用 eqref 引用" width="360"></a> |
| **参考文献**<br>[bib/chd.bib](bib/chd.bib) · [绪论](chapters/intro.tex) | 核对 BibTeX 条目，再把文献键写进正文，如 `\cite{hyndman2021}`。文末列表自动生成。 | <a href="docs/howto/cite.gif"><img src="docs/howto/cite.gif" alt="复制 BibTeX 文献键并在绪论引用" width="360"></a> |
| **下载 PDF 和 Word**<br>[构建说明](docs/build.md) | 在自己仓库中选中本次成功运行，从 **Artifacts** 下载并解压。 | <a href="docs/howto/download.gif"><img src="docs/howto/download.gif" alt="在 Actions 中下载并解压 PDF 和 Word" width="360"></a> |

### 第一次换图

仓库里已有 [figures/result.png](figures/result.png)。打开 [chapters/method.tex](chapters/method.tex)，只把 `\input{examples/flow}` 那一行换成下面的代码。

```tex
\includegraphics[width=.8\linewidth]{figures/result.png}
```

换自己的图时，更新路径、图题和正文描述。图片和章节要一起提交。路径从 `main.tex` 所在目录写起，Windows 也用 `/`，大小写要和文件名一致。

### 改完怎么看结果

提交并推送到自己私有仓库的 `main` 或 `master`。打开 **Actions → Build thesis → 本次成功运行 → Artifacts**。首次可手动点 **Run workflow**。Windows 也可以使用下列下载包。

| 下载包 | 解压后打开 | 用途 |
| --- | --- | --- |
| `pdf-Linux` | `thesis/main.pdf` | 查看正式稿、封面和目录 |
| `pdf-Linux` | `review/main.pdf` | 匿名稿，送审前人工复核并按学院要求命名 |
| `word-Linux` | `draft.docx` | 可编辑的导师批注稿，不含学校封面、自动目录、签字页和尾页 |

## 更多功能与写作指南

![演示学位类型切换、用 CSV 生成图表、核对匿名稿、导出 Word 批注稿](docs/overview.gif)

> **非官方模板。** 这篇四章短样稿使用 AI 辅助编写，用于测试排版、章节引用和导出。 《城市道路短时交通流量预测方法研究》是本版为演示排版自拟的题目。专业、人物字段、日期、六组模拟车辆计数及其分析都要替换。请按本人学院、专业和毕业批次的要求核对格式。

| 现在要做什么 | 直接查看 |
| --- | --- |
| 两台电脑同步、下载构建结果、本地编译或导出 Word | [Windows、Linux、macOS 与 Git 使用指南](docs/build.md) |
| 搭框架、写摘要、加章节、整理引用、查提交清单 | [从研究问题写到定稿](docs/writing.md) |
| 用 CSV 制图、插入图片、写三线表、引用公式 | [图表与公式示例](docs/figures.md) |
| 判断 AI 能否使用、记录过程、准备披露 | [AI 使用指南](docs/ai.md) · [记录表](examples/journal.md) · [可选说明](examples/ai-statement.tex) |

## 选择论文类型

自动构建时主文件使用正式稿配置，程序会另编译一份匿名稿。手动只生成匿名稿时才加 `review`。

| 稿件 | `main.tex` 中的文档类声明 |
| --- | --- |
| 学硕正式稿 | `\documentclass[academic]{chdmaster}` |
| 专硕正式稿 | `\documentclass[professional]{chdmaster}` |
| 学硕匿名稿 | `\documentclass[academic,review]{chdmaster}` |
| 专硕匿名稿 | `\documentclass[professional,review]{chdmaster}` |

专硕会切换为“专业硕士学位论文”和“专业学位类别及领域名称”。`\DegreeName` 与 `\MajorName` 由两套示例分别给出，请按实际录取信息填写。提交日期指送审评阅时间，与答辩日期分开填写。

### 编译环境

如只使用 GitHub 自动构建，可以跳过本节。以下是本地方式。

建议使用更新后的 TeX Live 2026 或 MacTeX。用 XeLaTeX 排版，BibTeX 处理文献，latexmk 自动执行所需轮次。没有 latexmk 时按以下顺序运行。

```sh
xelatex main.tex
bibtex main
xelatex main.tex
xelatex main.tex
```

- 精简安装需有 `ctex`、`xecjk`、`fandol`、`tex-gyre`、`lm`、`amsmath`、`geometry`、`fancyhdr`、`booktabs`、`caption`、`pdfpages`、`gbt7714`、`natbib`、`hyperref`、`pgf` 和 `latexmk` 等包。示例折线图使用 TikZ，可换成自己的图片。
- 默认使用 Fandol 宋体和黑体，西文字体优先用 Times New Roman，缺少时用 TeX Gyre Termes。安装了中易宋体、黑体、楷体等 Windows 字库后，可加 `windows` 选项，例如 `[academic,windows]`。此时封面学位标题优先用华文中宋。仓库不分发系统字体，定稿前请在实际提交环境核对字形和分页。
- 参考文献采用顺序编码，上标引用写作 `\cite{hyndman2021}`。新版 gbt7714 使用 [GB/T 7714—2025](https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=C6CE52E55AC09B9C79A20AEA77CEDD14) 的 `gbt7714-2025-numeric` 样式。旧包回退到 `gbt7714-numerical`，具体版本取决于安装的宏包。若学院指定 2015 版，在新版宏包下把 `chdsetup.tex` 末尾的样式选择块换成 `\bibliographystyle{gbt7714-2015-numeric}`。
- 装好[可选 Python 工具](docs/build.md)后，运行 `python thesis.py daily` 生成双稿，`python thesis.py preflight` 排查示例残留，`python thesis.py word` 生成 Word 批注稿。若还有 GNU Make，可在原始学硕配置下运行 `make all` 对照四版，PDF 分别位于 `build/{thesis,professional,review,professional-review}/main.pdf`。日常用 `make thesis` 按当前配置编译，或用 `make review` 为当前学位类型生成匿名稿。各目标分开存放辅助文件。

### 页面排版

日常写作通常无需改动 [chdmaster.cls](chdmaster.cls)。封面、声明、标题、图表、页眉页脚和书签等排版定义集中在这里。正文为 A4，上下页边距 25 mm、左 30 mm、右 20 mm。前置页不显示页码，摘要和目录使用小写罗马数字。正文从 1 开始，奇数页显示章序及章名，偶数页显示“长安大学硕士学位论文”。图、表、公式分章编号。

## 匿名评审与签字页

**匿名稿** 跳过中英文姓名、学号、导师、声明页、委员会名单及致谢，并将 PDF 作者字段留空。[成果页](chapters/publications.tex) 单独提供匿名分支，只保留已发表论文题目、刊名、卷、期。请人工复查正文、自引、图片、附件、书签、文件属性和文件名，模板无法识别手动写入的身份信息。匿名评审稿的页序仍需按学院要求确认。

**正式稿** 默认在声明与摘要之间插入不编号的[委员会名单示例](chapters/committee.tex)。此页仅示意排版，职务、人数和表格请依学院附件核准。无需此页时用 `\committeefalse`。用已签字的声明或正式名单替换时，在项目根目录新建 `private/`，放入单页 A4 PDF，在 `private/info.tex` 中写入所需设置。

```tex
% 仅保留实际需要的设置。使用示例以外的文件名时同步修改路径。
\renewcommand{\AuthorCN}{作者姓名}
\renewcommand{\AuthorEN}{Student Name}
\renewcommand{\StudentID}{0000000000}
\renewcommand{\StatementFile}{private/statement.pdf}
\renewcommand{\CommitteeFile}{private/committee.pdf}
```

`private/`、生成的论文 PDF 和编译辅助文件已列入 Git 忽略规则。源文件中的正文和图片仍可被 Git 跟踪。需要暂缓公开或涉密标注时，按批准的文字填写 `\CoverNote`。打印时请按要求分段设置单双面，电子稿不自动插入空白背页。

## 提交前核对

以下链接于 2026 年 12 月核对。各类文件的适用范围不同。

- [研究生院《长安大学研究生学位论文撰写规范》及 Word 附件](https://graduate.chd.edu.cn/xwgz/2014/0709/c10039a215016/page.htm)（长大研〔2014〕58 号）列出封面、声明、页边距、摘要和图表等要求。硕士中文摘要一般为 500–800 字，关键词一般为 3–8 个。示例为缩短的排版样稿。
- [研究生院 2026 年春季匿名评审通知](https://graduate.chd.edu.cn/xwgz/2026/0319/c10038a259377/page.htm) 说明送审稿隐名及成果列示要求。提交前检查本批次通知。
- [研究生院规章制度](https://graduate.chd.edu.cn/xwgz/gzzd/list.htm) 包括分专业的补充文件。工程类专硕还应核对 [2026 年发布的基本要求（试行）](https://graduate.chd.edu.cn/xwgz/2026/1028/c10039a263252/page.htm)，尤其是成果类型和论文内容要求。
- [公路学院 2026 届秋季硕士提交通知](https://highway.chd.edu.cn/info/1014/24635.htm) 对该批次的名单页、签字扫描件、日期和 Word 整合另有规定。请先确认自己学院是否要求完整 Word 文档，导出的批注稿不能直接代替归档稿。

## 来源与改动

本项目由 hh-Sunny 维护，基于 [xiaoleeza/chdthesis 的原始版本](https://github.com/xiaoleeza/chdthesis/tree/0cfa7862a0f5806fd9152a44181bda61a8730794) 改编，可[下载未修改的原始 ZIP](https://github.com/xiaoleeza/chdthesis/archive/0cfa7862a0f5806fd9152a44181bda61a8730794.zip)。代码按 [LPPL 1.3c 或更高版本](LICENSE) 分发，保留上游版权声明。校徽和校名图样沿用原项目文件，相关标识权利归原权利人。

- 将原文档类改写为硕士专用的 `chdmaster.cls`，沿用校徽、校名图样及声明，拆分封面日期，新增学位类型、匿名稿、名单和签字页配置，调整字体、标题、页码及图表。
- 重写入口、配置、章节和文献示例。采用发行版维护的文献样式，精简编译配置，不再附带本科和博士示例、重复图样、旧构建脚本及未使用的样式文件。
- 新增跨平台编译、图表复算、Word 导出和本地匿名检查工具。本版使用 TeX Live 2026 验证了默认字体下的学硕、专硕及各自匿名稿。若毕业批次通知或专业要求有变化，欢迎在[本项目 Issues](https://github.com/hh-Sunny/chdthesis/issues) 提供脱敏示例和公开依据。
