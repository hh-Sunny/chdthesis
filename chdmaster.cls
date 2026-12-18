% Derived from xiaoleeza/chdthesis (0cfa786), chdthesis.cls.
% Copyright (C) 2015-2024 by chd TeX Users Group <https://github.com/chdtug>
% Modified 2026 by hh-Sunny. Master's layout, review mode and front pages.
% Distributed under LPPL 1.3c or later. See LICENSE and README.md.
\NeedsTeXFormat{LaTeX2e}[2021/06/01]
\ProvidesClass{chdmaster}[2026/12/18 v1.1 Unofficial CHD master's thesis]
\RequirePackage{iftex}
\RequireXeTeX
\newif\ifprofessional
\newif\ifreview
\newif\ifcommittee
\newif\ifchdwindows
\DeclareOption{windows}{\chdwindowstrue}
\DeclareOption{academic}{\professionalfalse}
\DeclareOption{professional}{\professionaltrue}
\DeclareOption{review}{\reviewtrue}
\ProcessOptions\relax
\ifchdwindows
  \PassOptionsToClass{fontset=windows}{ctexbook}
\else
  \PassOptionsToClass{fontset=fandol}{ctexbook}
\fi
\LoadClass[UTF8,a4paper,zihao=-4,twoside,openany]{ctexbook}

\RequirePackage{amsmath,graphicx,booktabs,array,caption,fancyhdr}
\SetSymbolFont{largesymbols}{normal}{OMX}{lmex}{m}{n}
\SetSymbolFont{largesymbols}{bold}{OMX}{lmex}{m}{n}
\RequirePackage{pdfpages,gbt7714}
\RequirePackage[top=25mm,bottom=25mm,left=30mm,right=20mm,asymmetric,
  headheight=6mm,headsep=4mm,footskip=10mm]{geometry}
\RequirePackage[unicode,hidelinks,bookmarksnumbered]{hyperref}

% 字体使用本机已安装的字库或 TeX Live 自带的替代字库。
\IfFontExistsTF{Times New Roman}{\setmainfont{Times New Roman}}{%
  \setmainfont{texgyretermes}[Extension=.otf,UprightFont=*-regular,
    BoldFont=*-bold,ItalicFont=*-italic,BoldItalicFont=*-bolditalic]}
\newcommand{\coverfont}{\bfseries}
\ifchdwindows
  \IfFontExistsTF{STZhongsong}{%
    \setCJKfamilyfont{chdcover}{STZhongsong}
    \renewcommand{\coverfont}{\CJKfamily{chdcover}}%
  }{}
\fi
\newcommand{\chdsize}[2]{\linespread{1}\fontsize{#1bp}{#2bp}\selectfont}
\newcommand{\chdsmall}{\chdsize{10.5}{16}}
% 页下注释按章编号，超过 10 条时回退为普通数字。
\newfontfamily\chdnotefont{FandolSong-Regular.otf}
\renewcommand{\thefootnote}{%
  \ifnum\value{footnote}>10 \arabic{footnote}\else
    {\chdnotefont\symbol{\numexpr"245F+\value{footnote}\relax}}\fi}
\renewcommand{\footnoterule}{\kern-3pt\hrule width .25\columnwidth\kern2.6pt}
\AtBeginDocument{%
  \chdsize{12}{23.4}\setlength{\parskip}{0pt}\raggedbottom
  \hypersetup{pdftitle={\TitleCN},pdfauthor={},pdfsubject={长安大学硕士学位论文}}%
  \ifreview\else\hypersetup{pdfauthor={\AuthorCN}}\fi}
\ctexset{
  autoindent=2, contentsname={目\quad 录}, bibname={参考文献},
  chapter={name={第,章},number=\chinese{chapter},pagestyle=plain,
    format=\centering\heiti\chdsize{16}{21},aftername=\quad,
    beforeskip=10.5bp,afterskip=10.5bp,fixskip=true},
  section={format=\raggedright\heiti\chdsize{14}{18},
    beforeskip=9bp,afterskip=9bp,aftername=\quad},
  subsection={format=\raggedright\heiti\chdsize{12}{16},
    beforeskip=8bp,afterskip=8bp,aftername=\quad}}
\renewcommand{\tableofcontents}{%
  \begingroup
  \ctexset{chapter/format=\centering\heiti\bfseries\chdsize{18}{24}}
  \chapter*{\contentsname}\pdfbookmark[0]{目录}{contents}
  \@starttoc{toc}\endgroup}
\setcounter{tocdepth}{2}
\setcounter{secnumdepth}{2}
\setlength{\heavyrulewidth}{1.5bp}
\setlength{\lightrulewidth}{1bp}
\DeclareCaptionFont{chdfont}{\chdsmall\bfseries}
\captionsetup{font=chdfont,labelsep=quad,justification=centering}
\captionsetup[table]{position=above}
\AddToHook{cmd/@floatboxreset/after}{\chdsmall}

% 封面至名单不编号。正文和附录共用一套连续页码。
\newif\ifchdheaders
\fancypagestyle{plain}{%
  \fancyhf{}\fancyfoot[C]{\chdsmall\thepage}%
  \ifchdheaders
    \fancyhead[CO]{\chdsmall\nouppercase{\leftmark}}%
    \fancyhead[CE]{\chdsmall 长安大学硕士学位论文}%
    \renewcommand{\headrulewidth}{0.5pt}%
  \else
    \renewcommand{\headrulewidth}{0pt}%
  \fi}
\renewcommand{\chaptermark}[1]{\markboth{\CTEXthechapter\quad #1}{}}
\renewcommand{\sectionmark}[1]{}
\renewcommand{\frontmatter}{%
  \clearpage\@mainmatterfalse\chdheadersfalse
  \pagenumbering{roman}\pagestyle{plain}\hypersetup{pageanchor=true}}
\renewcommand{\mainmatter}{%
  \clearpage\@mainmattertrue\chdheaderstrue
  \pagenumbering{arabic}\pagestyle{plain}}
\renewcommand{\backmatter}{\clearpage\@mainmatterfalse}
\newcommand{\extraheading}[1]{%
  \chapter*{#1}\markboth{#1}{}\addcontentsline{toc}{chapter}{#1}}
\renewcommand{\bibsection}{\extraheading{参考文献}}
\renewcommand{\bibfont}{\chdsmall}
\g@addto@macro\appendix{\renewcommand{\theequation}{\Alph{chapter}\arabic{equation}}}

% 中英文封面。匿名时不展开身份字段，避免其进入正文与书签。
\newcommand{\identityfield}[1]{\ifreview\strut\else#1\fi}
\newcommand{\chddegree}{%
  \ifprofessional 专业硕士学位论文\else 硕\hspace{.28em}士\hspace{.28em}学\hspace{.28em}位\hspace{.28em}论\hspace{.28em}文\fi}
\newcommand{\chdmajor}{%
  \ifprofessional\raisebox{-.5em}{\shortstack{\chdsmall 专业学位类别\\\chdsmall 及领域名称}}%
  \else 学科专业名称\fi}
\newcolumntype{C}[1]{>{\centering\arraybackslash}m{#1}}
\newcommand{\chdcoverinfo}{%
  \chdsize{14}{18}\setlength{\tabcolsep}{0pt}%
  \renewcommand{\arraystretch}{2.05}%
  \begin{tabular}{@{}C{34mm}C{46mm}C{34mm}C{46mm}@{}}
    导师姓名职称 & \multicolumn{3}{c}{\identityfield{\SupervisorCN}}\\
    \cline{2-4}
    申请学位类别 & \DegreeName & \chdmajor & \MajorName\\
    \cline{2-2}\cline{4-4}
    论文提交日期 & \SubmitDate & 论文答辩日期 & \DefenseDate\\
    \cline{2-2}\cline{4-4}
    学位授予单位 & \multicolumn{3}{c}{长安大学}\\
    \cline{2-4}
  \end{tabular}\par}
\renewcommand{\maketitle}{%
  \pagestyle{empty}\hypersetup{pageanchor=false}%
  \newgeometry{top=22mm,bottom=25mm,left=25mm,right=25mm}%
  \pdfbookmark[0]{封面}{cover}
  \begingroup
    \centering\chdsize{14}{26}
    \makebox[\linewidth][r]{\strut\CoverNote}\par
    \noindent\begin{minipage}[c]{.76\linewidth}
      分类号：\ClassNumber\par
      \identityfield{10710-\StudentID}
    \end{minipage}\hfill
    \begin{minipage}[c]{.17\linewidth}\raggedleft
      \includegraphics[height=18mm]{figures/chd-blacklogo.pdf}
    \end{minipage}\par
    \vspace{12mm}
    \includegraphics[width=54mm]{figures/chd-name.pdf}\par
    \vspace{6mm}
    {\coverfont\chdsize{45}{55}\chddegree\par}
    \vspace{14mm}
    \begin{minipage}[c][35mm][c]{\linewidth}
      \centering\chdsize{22}{32}\TitleCN
    \end{minipage}\par
    \vspace{4mm}\identityfield{\AuthorCN}\par
    \vfill\chdcoverinfo\vspace*{10mm}
    \clearpage
    \pdfbookmark[0]{英文扉页}{title-en}
    \vspace*{30mm}
    {\bfseries\chdsize{18}{25}\TitleEN\par}
    \vspace{23mm}
    A Thesis Submitted for the Degree of Master\par
    \vspace{34mm}
    {\chdsize{15}{23}\begin{tabular}{@{}l@{\quad}l@{}}
      Candidate: & \identityfield{\AuthorEN}\\[12mm]
      Supervisor: & \identityfield{\SupervisorEN}
    \end{tabular}\par}
    \vfill
    {\chdsize{15}{22}Chang'an University, Xi'an, China\par}
    \vspace*{32mm}\clearpage
  \endgroup
  \restoregeometry}
% 定义原创性声明
\newcommand\chd@originality{%
  \fontsize{12bp}{23.4bp}\selectfont 本人声明：本人所呈交的学位论文是在导师的指导下，独立进行研究工作所取%
  得的成果。除论文中已经注明引用的内容外，对论文的研究做出重要贡献的个%
  人和集体，均已在文中以明确方式标明。本论文中不包含任何未加明确注明的%
  其他个人或集体已经公开发表的成果。\par
  本声明的法律责任由本人承担。}
\newcommand\chd@authorization{%
  \fontsize{12bp}{23.4bp}\selectfont 本人在导师指导下所完成的论文及相关的职务作品，知识产权归属学校。学校%
  享有以任何方式发表、复制、公开阅览、借阅以及申请专利等权利。本人离校%
  后发表或使用学位论文或与该论文直接相关的学术论文或成果时，署名单位仍%
  然为长安大学。\\
  （涉密论文在解密后应遵守此规定）}%


\newcommand{\StatementFile}{}
\newcommand{\CommitteeFile}{}
\newcommand{\chdfronttitle}[1]{%
  {\centering\coverfont\chdsize{18}{32}#1\par}\vspace{6mm}}
\newcommand{\chdsignature}[1]{%
  \par\noindent\hspace{10mm}\makebox[30mm][l]{#1}%
  \hfill 年\hspace{9mm}月\hspace{9mm}日\hspace{12mm}\par}
\newcommand{\statementpage}{%
  \pdfbookmark[0]{论文独创性声明和论文知识产权权属声明}{statement}
  \ifx\StatementFile\@empty
    \chdfronttitle{论文独创性声明}
    \chd@originality\par\vspace{10mm}
    \chdsignature{论文作者签名：}
    \vspace{20mm}
    \chdfronttitle{论文知识产权权属声明}
    \chd@authorization\par\vspace{14mm}
    \chdsignature{论文作者签名：}\vspace{6mm}
    \chdsignature{导\hspace{.33em}师\hspace{.33em}签\hspace{.33em}名：}
    \clearpage
  \else
    \includepdf[pages=1]{\StatementFile}
  \fi}
\newcommand{\committeepage}{%
  \pdfbookmark[0]{答辩委员会名单}{committee}
  \ifx\CommitteeFile\@empty
    \chdfronttitle{答辩委员会名单}
    \begingroup\input{chapters/committee}\par\endgroup\clearpage
  \else
    \includepdf[pages=1]{\CommitteeFile}
  \fi}
\endinput
