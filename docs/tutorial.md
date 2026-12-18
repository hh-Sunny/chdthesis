# 跟着视频写出第一份 PDF

[下载中文视频 MP4](https://raw.githubusercontent.com/hh-Sunny/chdthesis/main/docs/tutorial.mp4) · [返回首页](../README.md) · [只看静态图解](start.md) · [本机编译](build.md)

视频长 3 分 13 秒。只想把项目跑起来，跟到 **01:10** 就可以了。下载了[完整项目 ZIP](https://github.com/hh-Sunny/chdthesis/archive/refs/heads/main.zip) 的同学，解压后双击 `docs/watch.html` 即可离线按章节播放。请保留旁边的 `tutorial.mp4`。在 GitHub 网页上打开 HTML 只会看到源码。

## 先跑通一次

| 时间 | 跟着做 | 怎样知道做对了 |
| --- | --- | --- |
| 00:00 | 认识正式稿、匿名稿和批注稿 | 一份正文生成三份稿件 |
| 00:09 | 点 [Use this template](https://github.com/hh-Sunny/chdthesis/generate)，起名后选 **Private** | 仓库属于自己，名称旁显示 Private |
| 00:24 | 打开自己仓库的 [data/ch01/text.tex](../data/ch01/text.tex)，点铅笔 | 第一章里能看到 `\section{研究背景}` |
| 00:44 | 加入下面的练习句，点 **Commit changes**，确认提交到主分支 | 回到文件，能看到新句子和后面的空行 |
| 00:49 | 点 **Actions → Build thesis → 刚才的提交**。成功后在 **Artifacts** 下载 `pdf-Linux` | 解压后打开 `thesis/main.pdf`，在第一章 1.1 节找到新句子 |

在“研究背景”这一行下面、第一段原文前插入下面这句话和一个空行。不要把引号、章号或缩进一起打进去。

```tex
每五分钟记录一次车辆数。

```

**没看到新句子？** 先看这次修改是否在自己的 `main` 或 `master` 分支上，再核对下载的构建记录是否对应这次提交。仅修改说明或 `docs/` 不会触发构建，可以在 **Build thesis** 里点 **Run workflow**。若只看到数字，请按[中文显示排查步骤](build.md)重新编译并打开新文件。

不能上传的材料请在获准的本地环境处理。装好依赖后运行 `python thesis.py daily`，直接看 `build/thesis/main.pdf`。不需要创建远程仓库。

## 再做三个练习

以下内容都在演示副本完成。原始样稿保留四章和原题目。每做完一个练习就按上面的办法重新编译，对照新 PDF。

### 01:10　换题目，01:21　切换学位

在 [chdsetup.tex](../chdsetup.tex) 里找到原来的两行，替换第二对花括号里的内容。不要重复定义命令。

```tex
\newcommand{\TitleCN}{城市道路交通流量预测}
\newcommand{\TitleEN}{Urban Traffic Flow Forecasting}
```

学硕保留默认设置。专硕把 [main.tex](../main.tex) 的 `[academic]` 换成 `[professional]`，再核对中英文封面、学位类别和领域名称。作者、导师和日期要分别填写。

### 01:32　增加第五章

在 `data` 下面新建 `ch05` 文件夹，里面新建 `text.tex`。用 GitHub 网页时，也可以在根目录点 **Add file → Create new file**，在文件名处一次输入 `data/ch05/text.tex`。

```tex
\chapter{结果复核}\label{chap:05}
\section{核对数据}
\subsection{平均误差}
按式~\eqref{eq:mae} 复算表~\ref{tab:errors} 中的两列绝对误差。
两种方法的平均绝对误差均为十二辆。
```

回到 [main.tex](../main.tex)，在 `\input{data/ch04/text}` 和 `\input{data/conclusion}` 之间新增下面一行。不要写在 `%` 后面。

```tex
\input{data/ch05/text}
```

目录应出现“第五章　结果复核”“5.1　核对数据”和“5.1.1　平均误差”。章名和章节数量都可以自己决定。顺序由 `main.tex` 决定。例子里的标签和数字只对应原始模拟算例。

### 01:55　把第二章的绘图命令换成图片

先用自带的 [result.png](../data/ch02/figures/result.png)。在 [data/ch02/text.tex](../data/ch02/text.tex) 里找到 `\input{data/ch02/figures/flow}`，将它和紧跟着的整行图题替换为下面两行。保留上下的 `figure` 环境。

```tex
\includegraphics[width=.8\linewidth]{data/ch02/figures/result.png}
\caption{六个时段的模拟车辆数}\label{fig:counts}
```

检查第二章的折线图、横纵轴和图下方的新图题。改用自己的图时，保留适用的引用标签，同时更新图题、单位和正文描述。

## 表格、公式和交稿

| 时间 | 操作 | 核对结果 |
| --- | --- | --- |
| 02:12 | [第四章](../data/ch04/text.tex) 中找到 `\midrule`，看下一行里的 `&` 和行末的 `\\` | 表 4.1 每行四列，表题在上方 |
| 02:20 | [第二章](../data/ch02/text.tex) 中用 `\label{eq:mean}` 标记公式，正文用 `\eqref{eq:mean}` | 式号与正文一致，没有问号 |
| 02:26 | 从 [bib/chd.bib](../bib/chd.bib) 取键，在第一章写 `\cite{hyndman2021}` | “基准方法”后有文献上标，文末有对应条目 |
| 02:33 | 并排打开 `thesis/main.pdf` 和 `review/main.pdf` | 检查封面、正文、自引、图中身份信息、文件属性和文件名 |
| 02:45 | 在同一次构建里下载 `word-Linux`，解压打开 `draft.docx` | 可编辑、可批注。将采纳的意见改回源文件，送审和归档要求另行确认 |
| 02:56 | 在全新的示例副本中使用[首页启动提示词](../README.md#让-ai-帮我启动) | 让助手说明实际运行的命令、生成的文件和未核验项 |

视频中的 GitHub 界面和编辑器均为放大的操作示意，PDF 和 Word 画面取自演示副本编译和导出的文件。中文旁白使用 [MeloTTS Chinese](https://huggingface.co/myshell-ai/MeloTTS-Chinese) 和 [sherpa-onnx](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html) 在本地合成。
