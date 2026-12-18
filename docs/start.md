# 第一次写论文，跟着做五步

[返回首页](../README.md) · [分章视频与练习](tutorial.md) · [复制 AI 启动提示词](../README.md#让-ai-帮我启动) · [在本机编译](build.md)

先在自己的副本里练习。允许把材料存到 GitHub 时，点 [Use this template](https://github.com/hh-Sunny/chdthesis/generate)，选 **Private**。如果要在本机离线写作，先[下载 ZIP](https://github.com/hh-Sunny/chdthesis/archive/refs/heads/main.zip) 并解压。**看到 `main.tex` 的那一层就是项目根目录。**

先看[编译后的目录](contents.png)。每个编号目录是一章，正文都放在该目录的 `text.tex` 中。样稿的四个文件依次是 [ch01/text.tex](../data/ch01/text.tex)、[ch02/text.tex](../data/ch02/text.tex)、[ch03/text.tex](../data/ch03/text.tex)、[ch04/text.tex](../data/ch04/text.tex)。图中的左栏是简化的文件列表，右栏是文件内容。点击下面的文件链接可以看示例。实际编辑时，请确认打开的是自己的副本。

**你可以自己决定每一章写什么。** 例如，把第二章改为文献综述，只需修改 `data/ch02/text.tex` 里的 `\chapter{文献综述}` 和正文。调换顺序则移动 `main.tex` 中对应的 `\input` 行。目录名只负责收纳文件，编号按引入顺序生成。样稿中的图表、标签和跨章引用也要随内容调整。

## 1　打开绪论，写两段话

打开 [data/ch01/text.tex](../data/ch01/text.tex)，找到 `\section{研究背景}`。在它下面、原来的段落前面插入两段文字。用 GitHub 网页写时，打开文件后点铅笔图标，写完点 **Commit changes**。在电脑上写时，用文本编辑器打开文件夹，按 UTF-8 保存。

![打开 data/ch01/text.tex，在研究背景标题后直接写两段中文，两段之间空一行](steps/01-intro.png)

```tex
这段文字介绍研究背景。

下一段说明要解决的问题。

```

在下一段原文前也空一行。`\chapter{绪论}` 决定章名，`\section{研究背景}` 决定小节名，`\subsection{比较范围}` 再往下分一级。保留命令和花括号，修改括号里的文字即可。编号、首行缩进和目录由模板处理。

- 第二章的方法写在 [ch02/text.tex](../data/ch02/text.tex)，第三章的结果写在 [ch03/text.tex](../data/ch03/text.tex)，第四章的讨论写在 [ch04/text.tex](../data/ch04/text.tex)。[结论](../data/conclusion.tex) 单列，标题不编号。
- 一行以 `%` 开头时，这一行只是注释。正文里的百分号写成 `\%`，例如 `80\%`。

## 2　把图片放进对应章节

打开 [data/ch02/figures](../data/ch02/figures)，里面已有一张 [result.png](../data/ch02/figures/result.png)。第一次练习直接用它。自己的图片可以另存为 `experiment.png`，根目录的 `figures/` 留给校名和校徽。其他章节有图片时，可以在对应章下新建 `figures/`。

![在第二章 ch02 下新建 figures 文件夹，示例图完整路径为 data/ch02/figures/result.png](steps/02-files.png)

在 GitHub 网页上，先进入自己仓库的 `data/ch02/figures` 文件夹，再点 **Add file → Upload files**，选图并提交。用本地 Git 时把图片复制到 `data/ch02/figures/`，和章节一起提交。`docs/` 只放使用说明和演示图。

## 3　在第二章换一张图

打开 [data/ch02/text.tex](../data/ch02/text.tex)，找到第一张图里的 `\input{data/ch02/figures/flow}`。**只把这一行换成下面的命令**。上方以 `%` 开头的提示行可以保留。

```tex
  \includegraphics[width=.8\linewidth]{data/ch02/figures/result.png}
```

![替换后，includegraphics 这一行读取 data/ch02/figures/result.png，图题和标签保留在下面](steps/03-figure.png)

`.8\linewidth` 表示行宽的 80%。示例 PNG 与原图画的是同一组模拟数据。想确认是否替换成功，可以将 `.8` 改成 `.6` 再看 PDF，图会变窄。

换成自己的图时，把路径改为 `data/ch02/figures/experiment.png`，同时改 `\caption{...}` 里的图题和图前的说明。`\ref{fig:counts}` 与 `\label{fig:counts}` 要成对出现。要再插入一张图，请看[完整插图代码及三线表示例](figures.md)。

## 4　加一个第五章

**先建文件。** 在 `data/` 里建 `ch05/`，再在里面建 `text.tex`。如果用 GitHub 网页，在仓库根目录点 **Add file → Create new file**，文件名输入 `data/ch05/text.tex`。

![在 data/ch05 中新建 text.tex，第一行用 chapter 定义章标题](steps/04-chapter.png)

```tex
\chapter{结果复核}\label{chap:05}
\section{核对数据}
\subsection{平均误差}
按式~\eqref{eq:mae} 复算表~\ref{tab:errors} 中的两列绝对误差。
两种方法的平均绝对误差均为十二辆。
```

**再安排顺序。** 在 [main.tex](../main.tex) 找到 `\input{data/ch04/text}`，在它与 `\input{data/conclusion}` 之间插入下面这一行。

```tex
\input{data/ch05/text}
```

![在 main.tex 中在第四章与结论之间加一行，引入第五章](steps/04-main.png)

重新编译后，目录里会出现“第五章　结果复核”“5.1　核对数据”和“5.1.1　平均误差”。公式引用应显示为式 (2.2)，表格引用应显示为表 3.1。只想在现有章里加一节，直接写 `\section{小节名称}` 即可，无需新建文件。

## 5　看这一次生成的 PDF

把改动提交到自己私有仓库的 `main` 或 `master` 分支。本地编辑还要推送。打开 **Actions → Build thesis**，选与这次提交对应的成功运行，在 **Artifacts** 下下载 `pdf-Linux`。Windows 电脑也下载这个文件。

![在构建页面下载 pdf-Linux 并解压，打开 thesis/main.pdf，检查图 2.1 的图片及图题](steps/05-pdf.png)

解压后打开 **`thesis/main.pdf`**。先看第一章有没有新增的两段，再看第二章的图和图题。如果做了第 4 步，再看目录里是否有第五章。预览图不会随着自己的提交更新。

- **要匿名送审**，打开 `review/main.pdf`，再人工检查正文、图片、文件属性和文件名中的身份信息。
- **要给导师批注**，同一页面下载 `word-Linux`，解压打开 `draft.docx`。完整封面和签字页等仍以 PDF 为准。
- **在本机写作**，按[跨平台指南](build.md)装好依赖后，运行 `python thesis.py daily`，打开 `build/thesis/main.pdf`。

## 改了却没生效时

| 现象 | 先查什么 |
| --- | --- |
| PDF 仍是示例正文 | 是否在自己的仓库编辑，是否推送，下载的运行记录是否对应最新提交 |
| PDF 只剩数字，中文不显示 | 试用最新 Actions 产物，或用装有 PyMuPDF 的环境运行 `python thesis.py daily`。见[中文映射说明](build.md) |
| 新章节没有出现 | `data/ch05/text.tex` 和 `main.tex` 是否都已提交，`\input` 前有没有 `%` |
| 云端提示找不到图片 | 在自己仓库里打开图片，逐字对照大小写和扩展名。Windows 也用 `/`。新 PDF 图片默认被忽略，见[插图说明](figures.md) |
| 只改说明，没看到新运行 | 只改 Markdown 或 `docs/` 不会触发编译。到 **Actions → Build thesis → Run workflow** 手动运行 |

下一步可以读[论文怎么写](writing.md)、[如何画图和做表](figures.md)、[如何记录 AI 使用情况](ai.md)。
