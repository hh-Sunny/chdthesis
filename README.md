# 长安大学硕士学位论文 LaTeX 模板

一份源码，支持学硕和专硕。用 Git 同步章节，GitHub Actions 自动生成正式 PDF、匿名 PDF 和 Word 批注稿。Windows、Linux 和 macOS 也可离线写作。

**[用模板创建私有仓库](https://github.com/hh-Sunny/chdthesis/generate)**　·　[下载 ZIP](https://github.com/hh-Sunny/chdthesis/archive/refs/heads/main.zip)　·　[封面预览](docs/cover.png)　·　[正文预览](docs/method.png)

![演示学位类型切换、用 CSV 生成图表、核对匿名稿、导出 Word 批注稿](docs/overview.gif)

> **非官方模板。** 《城市道路短时交通流量预测方法研究》是本版为演示排版自拟的题目。专业、人物字段、日期、六组模拟车辆计数及其分析都要替换。请按本人学院、专业和毕业批次的要求核对格式。

## 第一次使用

1. 点 **Use this template → Create a new repository**，选择 **Private**。如研究材料不允许上云，下载 ZIP 在本机使用。
2. 在自己的仓库中打开 [main.tex](main.tex)，选 `academic` 或 `professional`。修改 [chdsetup.tex](chdsetup.tex) 中的题目、专业、导师和日期。学号不用加校码，模板自动补上 `10710-`。
3. 编辑 [章节](chapters) 与 [文献](bib/chd.bib)，推送到 `main` 或 `master`。打开自己仓库的 **Actions → Build thesis → 最新运行 → Artifacts**，下载 `pdf-Linux` 和 `word-Linux`。首次可手动运行 **Run workflow**。
4. 需要匿名送审时，只取 `review/main.pdf`，先人工复核，再按学院要求命名。Word 是供导师批注的可编辑副本，不含学校封面、自动目录、签字页和尾页。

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

## 论文结构

| 文件 | 主要内容 |
| --- | --- |
| [main.tex](main.tex) | 类型、章节顺序、可选图表清单 |
| [chdsetup.tex](chdsetup.tex) | 封面信息、名单开关、外部 PDF 和文献样式 |
| [chapters/abstract.tex](chapters/abstract.tex) | 中英文摘要和关键词 |
| [chapters/intro.tex](chapters/intro.tex)、[method.tex](chapters/method.tex)、[conclusion.tex](chapters/conclusion.tex) | 绪论、方法与结果、结论，含文献、交叉引用、公式、折线图和三线表 |
| [chapters/appendix.tex](chapters/appendix.tex)、[publications.tex](chapters/publications.tex)、[acknowledgements.tex](chapters/acknowledgements.tex) | 附录、研究成果、致谢 |
| [chdmaster.cls](chdmaster.cls) | 封面、声明、标题、图表、页眉页脚和书签等排版定义 |

正文为 A4，上下页边距 25 mm、左 30 mm、右 20 mm。前置页不显示页码，摘要和目录使用小写罗马数字。正文从 1 开始，奇数页显示章序及章名，偶数页显示“长安大学硕士学位论文”。图、表、公式分章编号。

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
