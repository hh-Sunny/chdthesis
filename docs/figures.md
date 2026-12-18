# 图、表与公式

[研究生院撰写规范](https://graduate.chd.edu.cn/xwgz/2014/0709/c10039a215016/page.htm)第 3.5、3.6 节给出了排版要求。正文先提图表，再放图表，尽量放在本页或下一页。图题在下，表题在上。按章编号，题注用五号加粗，图表内文字用五号。避免把表格截图当成表格。

## 先跑通一个可复算的例子

示例包含六个虚构时段，每个时段为五分钟。修改 [traffic.csv](../examples/traffic.csv)，在仓库根目录运行以下命令。

```sh
python thesis.py example
python thesis.py thesis
```

[生成脚本](../examples/traffic.py)用同一份数据生成 [TikZ 折线图](../examples/flow.tex) 和 [三线表](../examples/rows.tex)，由[方法章](../chapters/method.tex)直接载入。示例专门演示六个时段和三期移动平均，只接受顺序编号的六个非负整数。以第六时段为例，前三次观测为 126、144、138，预测均值为 136，观测为 150，绝对误差为 14。

`example` 会覆盖这两个生成文件。要改画法或算法，请改脚本，自己的图表请另建文件。**改动数据后要重新核对摘要、论述、结论和附录。** 这条命令不会代写或更新论文结论。只用 Git 时，可以直接编辑自己的图表源码，不依赖该脚本。若改了示例 CSV，请将重新生成的两个文件一起提交。

## 如何选图

| 研究问题 | 建议图形 | 重点 |
| --- | --- | --- |
| 指标随时间怎样变化 | 折线图 | 保持时间间距，缺测处说明处理方法，不把缺失值当作零 |
| 各组差异有多大 | 条形图或点图 | 条形图基线通常从零开始，说明样本量与误差线含义 |
| 两个连续变量是否相关 | 散点图 | 标明单位、样本范围和异常值处理方式，谨慎解释因果 |
| 方法包含哪些步骤 | 流程图 | 写清输入、处理与输出，箭头方向一致，保留可编辑源文件 |
| 需要读者复核准确数值 | 三线表 | 单位统一、精度一致，区分零值、未测和不适用 |

坐标轴标明量、符号及单位。用线型、点形区分系列，按最终打印尺寸检查灰度效果。导入已有图时，优先使用自己绘制或已获授权的图。记录数据出处、制图步骤、代码版本和图号。矢量图适合 PDF，兼顾 Word 批注稿时可用足够清晰的 PNG。

## 插入图片

先把图片放到 `figures/result.png`，再把下面代码放到章节文件。`\label` 紧跟 `\caption`，引用不会因插入新图而错位。

```tex
图~\ref{fig:result} 给出了各时段的预测值。
\begin{figure}[htbp]
  \centering
  \includegraphics[width=.8\linewidth]{figures/result.png}
  \caption{各时段交通流量预测值与观测值}
  \label{fig:result}
\end{figure}
```

## 三线表

模板已设上下线 1.5 磅、中线 1 磅。使用 `tabular*` 撑满版心，数字列右对齐。跨页表用 `longtable`，在主文件加载同名宏包，并在续页重复表头、单位和带“（续）”的表题。跨页表转 Word 后要逐页复核。

```tex
表~\ref{tab:mae} 汇总两种方法的误差。
\begin{table}[htbp]
  \centering
  \caption{三次预测的平均绝对误差}
  \label{tab:mae}
  \begin{tabular*}{\linewidth}{@{\extracolsep{\fill}}lrr@{}}
    \toprule
    方法 & 评价时段数 & 平均绝对误差（辆） \\
    \midrule
    上一时段观测值 & 3 & 12.0 \\
    三期移动平均   & 3 & 12.0 \\
    \bottomrule
  \end{tabular*}
\end{table}
```

## 公式

正文引用用 `\eqref`，不手动编号。先定义符号、量纲与下标，写完后用一个小样本复算。

```tex
记第 $t$ 个时段的观测值为 $q_t$，预测值为 $\hat q_t$，
按式~\eqref{eq:absolute} 计算绝对误差。
\begin{equation}\label{eq:absolute}
  e_t = \lvert q_t - \hat q_t \rvert .
\end{equation}
```
