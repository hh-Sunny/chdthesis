# 长安大学硕士学位论文 LaTeX 模板

默认学硕，可切换专硕。一份正文生成正式 PDF、匿名 PDF 和 Word 批注稿。

[下载视频 3:13](https://raw.githubusercontent.com/hh-Sunny/chdthesis/main/docs/tutorial.mp4) · [分章讲解](docs/tutorial.md) · [AI 启动提示词](#让-ai-帮我启动)

## 写出第一份 PDF

材料获准上云时，可直接用浏览器写作。离线请[下载 ZIP](https://github.com/hh-Sunny/chdthesis/archive/refs/heads/main.zip)，在[本机编译](docs/build.md)。

1. **创建副本**　打开[模板创建页](https://github.com/hh-Sunny/chdthesis/generate)，选择自己的账号，给仓库取名，设为 **Private**。
2. **写第一段**　在自己的仓库打开 `data/ch01/text.tex`，点铅笔。在 `\section{研究背景}` 下写“每五分钟记录一次车辆数。”，和原文之间空一行。点 **Commit changes** 提交到主分支。
3. **下载 PDF**　在 **Actions → Build thesis** 选本次提交。成功后，在 **Artifacts** 下载 `pdf-Linux`。解压并打开 `thesis/main.pdf`，核对第一章的新句子。

## 操作速查

点击预览图或标题，查看对应的操作动图。

<table>
  <tr>
    <td align="center" width="285"><a href="docs/howto/create.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/create.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/create.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/create.png">
        <img src="docs/previews/create.png" width="100%" alt="仓库名和 Private 选项">
      </picture><br>创建副本</a></td>
    <td align="center" width="285"><a href="docs/howto/intro.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/intro.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/intro.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/intro.png">
        <img src="docs/previews/intro.png" width="100%" alt="第一章研究背景中的新段落">
      </picture><br>写第一段</a></td>
    <td align="center" width="285"><a href="docs/howto/download.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/download.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/download.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/download.png">
        <img src="docs/previews/download.png" width="100%" alt="构建结果中的 pdf-Linux 下载项">
      </picture><br>下载 PDF</a></td>
  </tr>
  <tr>
    <td align="center" width="285"><a href="docs/howto/setup.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/setup.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/setup.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/setup.png">
        <img src="docs/previews/setup.png" width="100%" alt="中文封面上的校名和论文题目">
      </picture><br>修改封面</a></td>
    <td align="center" width="285"><a href="docs/howto/degree.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/degree.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/degree.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/degree.png">
        <img src="docs/previews/degree.png" width="100%" alt="专硕选项与对应的封面标题">
      </picture><br>切换专硕</a></td>
    <td align="center" width="285"><a href="docs/howto/add.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/add.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/add.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/add.png">
        <img src="docs/previews/add.png" width="100%" alt="第五章及两级小节的目录">
      </picture><br>新增章节</a></td>
  </tr>
  <tr>
    <td align="center" width="285"><a href="docs/howto/image.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/image.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/image.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/image.png">
        <img src="docs/previews/image.png" width="100%" alt="六个时段的模拟车辆数折线图">
      </picture><br>插入图片</a></td>
    <td align="center" width="285"><a href="docs/howto/table.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/table.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/table.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/table.png">
        <img src="docs/previews/table.png" width="100%" alt="不同权重下的预测误差三线表">
      </picture><br>写三线表</a></td>
    <td align="center" width="285"><a href="docs/howto/equation.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/equation.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/equation.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/equation.png">
        <img src="docs/previews/equation.png" width="100%" alt="移动平均公式和编号（2.1）">
      </picture><br>引用公式</a></td>
  </tr>
  <tr>
    <td align="center" width="285"><a href="docs/howto/cite.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/cite.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/cite.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/cite.png">
        <img src="docs/previews/cite.png" width="100%" alt="正文上标与对应的文献条目">
      </picture><br>引用文献</a></td>
    <td align="center" width="285"><a href="docs/howto/review.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/review.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/review.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/review.png">
        <img src="docs/previews/review.png" width="100%" alt="正式稿保留作者姓名，匿名稿留空">
      </picture><br>匿名检查</a></td>
    <td align="center" width="285"><a href="docs/howto/word.gif">
      <picture>
        <source media="(max-width: 540px) and (prefers-color-scheme: dark)" srcset="docs/previews/compact/dark/word.png">
        <source media="(max-width: 540px)" srcset="docs/previews/compact/word.png">
        <source media="(prefers-color-scheme: dark)" srcset="docs/previews/dark/word.png">
        <img src="docs/previews/word.png" width="100%" alt="draft.docx 和选中文本的批注示意">
      </picture><br>导出 Word</a></td>
  </tr>
</table>

[五步图解](docs/start.md) · [样稿目录](docs/contents.png) · [正文示例](docs/results.png)

## 让 AI 帮我启动

用能运行本地命令的 AI 助手打开示例文件夹，确认能看到 `main.tex`，再复制下面的提示词。只用全新示例练习，先确认[学院允许的使用范围](docs/ai.md)。

<details>
<summary>展开启动提示词</summary>

```text
我是第一次用 LaTeX。请带我在本机跑通这份长安大学硕士论文样稿。
先读 README.md、AGENTS.md、docs/build.md 和 main.tex。识别系统和可用的 Python 环境。
不要读取 private/ 中的文件。若该目录存在或发现真实论文材料，请停止编译，提示我改用新的示例副本。
只操作示例，允许生成编译产物。不要安装软件、改源文件、删除、上传、提交或推送。
不要运行 init 或 example，不代写论文，不编造数据和引用。

1. 在项目根目录用合适的 Python 运行 python thesis.py doctor，检查 PDF 和 Word 依赖。
2. 条件具备就运行 python thesis.py daily，保留当前学位设置。Word 依赖齐全再运行 python thesis.py word。
3. 检查正式稿和匿名稿的封面差异、目录中文及第一章。列出实际生成的文件路径和核验结果。
4. 用新手能懂的话告诉我，题目、第一章、第二章图片各在哪改，修改后怎样重新编译并确认生效。

缺工具时只给适合当前系统的最少补装步骤。若不能访问文件或执行命令，请明确说明，
改为带我走私有仓库的 Actions 流程。分开列出已完成、失败和未验证的内容。
```

</details>

预期能打开 `build/thesis/main.pdf` 和 `build/review/main.pdf`，Word 批注稿在 `build/word/draft.docx`。只用网页或需要排查报错时，见[另外两段提示词](docs/ai.md#第一次使用模板)。

## 正文和图片放哪里？

```text
main.tex                        选择学位类型，安排章节顺序
chdsetup.tex                    填写中英文题目、专业、作者和日期
data/
├── abstract.tex                中英文摘要与关键词
├── ch01/text.tex               第一个文件夹，章名自定
├── ch02/
│   ├── text.tex                本章正文、插图命令和公式
│   └── figures/result.png      本章配图示例
├── ch03/
│   ├── text.tex                本章正文
│   └── tables/rows.tex         本章三线表示例
├── ch04/text.tex               继续按需增减章节
└── conclusion.tex              不编号的结论
bib/chd.bib                     参考文献
```

例如，第二章想写“文献综述”，直接修改 [ch02/text.tex](data/ch02/text.tex) 里的标题和正文。把章、节和小节写成下面这样，编号就会按它在主文件中的位置生成。

```tex
\chapter{文献综述}\label{chap:02}
\section{研究现状}
\subsection{已有方法}
这里写对已有研究的分析。

这里开始下一段。
```

- **另加一章**　新建 `data/ch05/text.tex`，在 [main.tex](main.tex) 的结论之前加 `\input{data/ch05/text}`。[查看完整操作](docs/start.md)
- **拆分长章节**　可以另建 `data/ch02/s01.tex`，从该章的 `text.tex` 引入 `\input{data/ch02/s01}`。小节文件用 `\section` 开头。
- **更换样稿内容**　四章仅作排版示例。调整标题时记得核对原有的图表、标签、正文引用和附录。[写作与尾页指南](docs/writing.md)
- **查看 PDF**　打开正式稿 `thesis/main.pdf`。若旧稿在某些阅读器里只剩数字，请用最新的云端构建，或装好依赖运行 `python thesis.py daily`，为中文补上字符映射。[本地编译说明](docs/build.md)

### 第一次换图

仓库里已有 [data/ch02/figures/result.png](data/ch02/figures/result.png)。打开 [data/ch02/text.tex](data/ch02/text.tex)，只把 `\input{data/ch02/figures/flow}` 那一行换成下面的代码。

```tex
\includegraphics[width=.8\linewidth]{data/ch02/figures/result.png}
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

自动构建会为默认中文字体补上字符映射。在本地，推荐按[跨平台指南](docs/build.md)安装依赖，运行 `python thesis.py daily`。下面的纯 TeX 方式不执行映射补全。

<details>
<summary>查看 TeX 命令、宏包和字体设置</summary>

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

</details>

### 页面排版

日常写作通常无需改动 [chdmaster.cls](chdmaster.cls)。封面、声明、标题、图表、页眉页脚和书签等排版定义集中在这里。正文为 A4，上下页边距 25 mm、左 30 mm、右 20 mm。前置页不显示页码，摘要和目录使用小写罗马数字。正文从 1 开始，奇数页显示章序及章名，偶数页显示“长安大学硕士学位论文”。图、表、公式分章编号。

## 匿名评审与签字页

**匿名稿** 跳过中英文姓名、学号、导师、声明页、委员会名单及致谢，并将 PDF 作者字段留空。[成果页](data/publications.tex) 单独提供匿名分支，只保留已发表论文题目、刊名、卷、期。请人工复查正文、自引、图片、附件、书签、文件属性和文件名，模板无法识别手动写入的身份信息。匿名评审稿的页序仍需按学院要求确认。

**正式稿** 默认在声明与摘要之间插入不编号的[委员会名单示例](data/committee.tex)。此页仅示意排版，职务、人数和表格请依学院附件核准。无需此页时用 `\committeefalse`。用已签字的声明或正式名单替换时，在项目根目录新建 `private/`，放入单页 A4 PDF，在 `private/info.tex` 中写入所需设置。

<details>
<summary>查看签字页和名单配置示例</summary>

```tex
% 仅保留实际需要的设置。使用示例以外的文件名时同步修改路径。
\renewcommand{\AuthorCN}{作者姓名}
\renewcommand{\AuthorEN}{Student Name}
\renewcommand{\StudentID}{0000000000}
\renewcommand{\StatementFile}{private/statement.pdf}
\renewcommand{\CommitteeFile}{private/committee.pdf}
```

</details>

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
