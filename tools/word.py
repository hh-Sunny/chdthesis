"""Export a local, editable reading copy of the template's chapters, not a submission."""
import re
import subprocess
import shutil
from pathlib import Path

import pymupdf
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Mm, Pt, RGBColor

PDF = Path("build/thesis")
OUT = Path("build/word")


def read(path):
    return Path(path).read_text(encoding="utf-8")


def expand(source, stack=()):
    """Expand only project-local chapter inputs, never the preamble or signed pages."""
    def load(match):
        file = Path(match[1])
        if not file.suffix:
            file = file.with_suffix(".tex")
        file = file.resolve()
        if file in stack or not file.is_relative_to(Path.cwd()):
            raise ValueError(f"循环引用或项目外路径 {match[1]}")
        return expand(read(file), stack + (file,))

    source = re.sub(r"(?<!\\)%[^\n]*", "", source)
    return re.sub(r"\\(?:input|include)\{([^{}]+)\}", load, source)


def tikz_image(match):
    """Render the same vector source for Word without enabling shell escape."""
    stem = OUT / f"plot-{match.start()}"
    wrapper = r"""\documentclass[UTF8,zihao=5,fontset=fandol]{ctexart}
\usepackage{tikz}
\usepackage[margin=25mm]{geometry}
\pagestyle{empty}
\begin{document}
\noindent
""" + match[0] + "\n" + r"\end{document}"
    stem.with_suffix(".tex").write_text(wrapper, encoding="utf-8")
    subprocess.run(["xelatex", "-no-shell-escape", "-halt-on-error", "-interaction=batchmode",
                    f"-output-directory={OUT.as_posix()}", stem.with_suffix(".tex").as_posix()], check=True)
    with pymupdf.open(stem.with_suffix(".pdf")) as doc:
        page = doc[0]
        box = pymupdf.Rect()
        for block in page.get_text("blocks"):
            box |= pymupdf.Rect(block[:4])
        for path in page.get_drawings():
            box |= path["rect"] + (-1, -1, 1, 1)
        if box.is_empty or len(doc) != 1:
            raise ValueError("图形未能放入单页，请改用 PNG。")
        page.get_pixmap(clip=box + (-4, -4, 4, 4), dpi=300).save(stem.with_suffix(".png"))
    return r"\includegraphics[width=13cm]{" + stem.as_posix() + ".png}"


def references(numbers):
    """Reuse BibTeX's selected entries and their exact order."""
    body = read(PDF / "main.bbl").split(r"\end{thebibliography}")[0]
    parts = re.split(r"\\bibitem(?:\[.*?\])?\{([^}]+)\}", body)
    result = [r"\chapter*{参考文献}"]
    for key, entry in zip(parts[1::2], parts[2::2]):
        entry = entry.replace(r"\newblock", "").replace(r"\allowbreak", "")
        entry = re.sub(r"\\doi\{([^}]+)\}", r"\\url{\1}", entry)
        result.append(f"[{numbers[key]}] " + " ".join(entry.split()))
    if len(result) == 1:
        raise ValueError("无法解析参考文献，请检查 main.bbl。")
    return "\n\n".join(result)


def convert():
    # Read the compiled title and reference numbers, including private overrides.
    aux = read(PDF / "main.aux")
    labels = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux))
    numbers = dict(re.findall(r"\\bibcite\{([^}]+)\}\{\{(\d+)\}", aux))
    source = read("main.tex").split(r"\frontmatter", 1)[1].split(r"\backmatter", 1)[0]
    source = expand(source)
    source = re.sub(r"\\(?:tableofcontents|listoftables|listoffigures|mainmatter|appendix)\b", "", source)
    source = re.sub(r"\\pdfbookmark\[.*?\]\{.*?\}\{.*?\}", "", source)
    source = source.replace(r"\extraheading", r"\chapter*")
    source = re.sub(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", tikz_image, source, flags=re.S)
    source = re.sub(r"第~\\ref\{([^}]+)\}\s*章", lambda m: "第"+labels[m[1]]+"章", source)
    source = re.sub(r"\\(eqref|ref)\{([^}]+)\}",
                    lambda m: f"({labels[m[2]]})" if m[1] == "eqref" else labels[m[2]], source)
    source = re.sub(r"\\cite\{([^}]+)\}", lambda m: r"\textsuperscript{[" +
                    ", ".join(numbers[k.strip()] for k in m[1].split(",")) + "]}", source)
    source = re.sub(r"\\bibliography\{[^}]+\}", lambda _: references(numbers), source)

    def numbered(match):
        kind, block = match[1], match[2]
        key = re.search(r"\\label\{([^}]+)\}", block)
        n = labels[key[1]] if key else ""
        block = re.sub(r"\\label\{[^}]+\}", "", block)
        if kind == "equation":
            suffix = r"\qquad\text{　(" + n + ")}" if n else ""
            return "\n\\[" + block.strip() + suffix + "\\]\n"
        prefix = ("图" if kind == "figure" else "表") + n
        return match[0].replace(match[2], block.replace(r"\caption{", r"\caption{" + prefix + " "))

    source = re.sub(r"\\begin\{(figure|table|equation)\}(.*?)\\end\{\1\}", numbered, source, flags=re.S)
    # Use the compiled heading labels (including Chinese chapter numbers and appendix letters).
    toc = read(PDF / "main.toc").replace(r"\hspace {.3em}", "")
    headings = iter(re.findall(r"\\numberline \{([^{}]+)\}", toc))
    source = re.sub(r"\\(chapter|section|subsection)\{", lambda m: m[0] + next(headings) + " ", source)
    source = re.sub(r"(?<=[\u3000-\u9fff\uff00-\uffef])\n(?=[\u3000-\u9fff\uff00-\uffef])", "", source)
    if re.search(r"\\(?:ifreview|ifprofessional|ifdefined|ifthenelse)\b", source):
        raise ValueError("批注稿章节中有条件分支，请先明确要导出的内容。")
    (OUT / "body.tex").write_text(source, encoding="utf-8")
    pandoc = shutil.which("pandoc")
    if not pandoc:
        from pypandoc import get_pandoc_path
        pandoc = get_pandoc_path()
    subprocess.run([pandoc, "-f", "latex", "-t", "docx", "--fail-if-warnings",
                    "-o", str(OUT / "body.docx"), str(OUT / "body.tex")], check=True)
    return source


def style_copy(source):
    doc = Document(OUT / "body.docx")
    section = doc.sections[0]
    section.page_width, section.page_height = Mm(210), Mm(297)
    section.top_margin = section.bottom_margin = Mm(25)
    section.left_margin, section.right_margin = Mm(30), Mm(20)
    with pymupdf.open(PDF / "main.pdf") as original:
        title = original.metadata["title"]
    doc.core_properties.title = title
    doc.core_properties.author = doc.core_properties.last_modified_by = ""
    doc.paragraphs[0].insert_paragraph_before(title, "Title")
    for name, size in [("Normal", 12), ("Title", 18), ("Heading 1", 16),
                       ("Heading 2", 14), ("Heading 3", 12), ("Caption", 10.5)]:
        st = next(st for st in doc.styles if st.name == name)
        st.font.name = "Times New Roman"
        st.font.size = Pt(size)
        st.font.color.rgb = RGBColor(0, 0, 0)
        fonts = st.element.get_or_add_rPr().rFonts
        for k in list(fonts.attrib):
            if "theme" in k.lower():
                del fonts.attrib[k]
        fonts.set(qn("w:eastAsia"), "黑体" if "Heading" in name else "宋体")
    for p in doc.paragraphs:
        fmt = p.paragraph_format
        name = p.style.name
        fmt.space_before, fmt.space_after = Pt(0), Pt(4)
        if name.startswith("Heading") or name == "Title":
            fmt.keep_with_next = True
            if name == "Heading 1" and (p.text.startswith(("第", "附录")) or
                                        p.text in ("Abstract", "结论", "参考文献")):
                fmt.page_break_before = True
            fmt.space_before = Pt(8)
            p.alignment = Align.CENTER if name in ("Title", "Heading 1") else Align.LEFT
        elif "Caption" in name or p._p.xpath(".//w:drawing|.//m:oMathPara"):
            p.alignment = Align.CENTER
            fmt.keep_with_next = "Table" in name or bool(p._p.xpath(".//w:drawing"))
        else:
            fmt.line_spacing = 1.5
            if re.match(r"[\u4e00-\u9fff]", p.text) and not p.text.startswith("关键词"):
                fmt.first_line_indent = Pt(24)
    for table in doc.tables:
        table.autofit = False
        count = len(table.columns)
        for col in table.columns:
            col.width = Mm(160/count)
        for index, row in enumerate(table.rows):
            if index == 0:
                row._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            for cell in row.cells:
                cell.width = Mm(160/count)
                edges = OxmlElement("w:tcBorders")
                for side in ("top", "bottom", "left", "right"):
                    width = 12 if (side == "top" and not index) or (side == "bottom" and index == len(table.rows)-1) else 0
                    if index == 0 and side == "bottom":
                        width = 8
                    rule = OxmlElement("w:" + side)
                    rule.set(qn("w:val"), "single" if width else "nil")
                    rule.set(qn("w:sz"), str(width))
                    edges.append(rule)
                cell._tc.get_or_add_tcPr().append(edges)
                for p in cell.paragraphs:
                    p.alignment = Align.CENTER
                    for r in p.runs:
                        r.font.size = Pt(10.5)
    footer = section.footer.paragraphs[0]
    footer.alignment = Align.CENTER
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    if (len(doc.tables) < source.count(r"\begin{table}") or
        len(doc.inline_shapes) < source.count(r"\includegraphics") or
        len(doc.element.xpath("//m:oMathPara")) < source.count(r"\[")):
        raise ValueError("图、表或公式数量不符，请核对 build/word/body.tex。")
    doc.save(OUT / "draft.docx")
    print("已导出 build/word/draft.docx，仅用于批注，请按 PDF 复核。")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    style_copy(convert())
