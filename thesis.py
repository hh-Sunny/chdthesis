"""Cross-platform local entry point. Run python thesis.py --help."""
import argparse
import importlib.util
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

from tools.portable_pdf import embed_mapping, missing_fonts

ROOT = Path(__file__).resolve().parent
PROFILES = {
    "thesis": "",
    "review": "review",
    "professional": "professional",
    "professional-review": "professional,review",
}


def doctor():
    missing = []
    for exe in ("xelatex", "bibtex", "latexmk", "kpsewhich", "pandoc"):
        path = shutil.which(exe)
        if exe == "pandoc" and not path and importlib.util.find_spec("pypandoc"):
            from pypandoc import get_pandoc_path
            path = get_pandoc_path()
        print(exe, "OK" if path else "未找到")
        if not path and exe != "pandoc":
            missing.append(exe)
    if shutil.which("kpsewhich"):
        for name in ("ctexbook.cls", "xeCJK.sty", "FandolSong-Regular.otf", "tikz.sty",
                     "gbt7714.sty", "pdfpages.sty", "caption.sty", "fancyhdr.sty"):
            if subprocess.run(["kpsewhich", name], stdout=subprocess.DEVNULL).returncode:
                missing.append(name)
    for lib in ("pymupdf", "docx"):
        print(lib, "OK" if importlib.util.find_spec(lib) else "未安装，见 requirements.txt")
    if missing:
        raise SystemExit("请补齐 TeX 工具或宏包 " + ", ".join(missing))
    print("PDF 基础环境检查通过。Word 另需 Pandoc、python-docx 和 PyMuPDF。")


def init():
    target = Path("private")
    target.mkdir(exist_ok=True)
    for name in ("info.tex", "ai-statement.tex", "journal.md"):
        path = target / name
        if path.exists():
            print("保留已有文件", path)
        else:
            with path.open("x", encoding="utf-8") as out:
                out.write(Path("examples", name).read_text(encoding="utf-8"))
            print("已创建", path)


def build(profile):
    folder = Path("build", profile)
    folder.mkdir(parents=True, exist_ok=True)
    args = ["latexmk", "-xelatex", "-halt-on-error", "-file-line-error",
            "-interaction=nonstopmode", f"-outdir={folder.as_posix()}"]
    if PROFILES[profile]:
        args.append(r"-usepretex=\PassOptionsToClass{" + PROFILES[profile] + "}{chdmaster}")
    print("正在编译", profile, flush=True)
    log = folder / "build.txt"
    with log.open("wb") as output:
        result = subprocess.run(args + ["main.tex"], stdout=output, stderr=subprocess.STDOUT)
    if result.returncode or not (folder / "main.pdf").is_file():
        lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
        # Avoid printing manuscript excerpts or names to shared logs.
        if not os.environ.get("GITHUB_ACTIONS"):
            print("\n".join(lines[-28:]))
        raise SystemExit(f"编译失败，请本地检查 {log} 和 {folder / 'main.log'}。")
    path = folder / "main.pdf"
    if importlib.util.find_spec("pymupdf"):
        embed_mapping(path)
    else:
        print("未安装 PyMuPDF，跳过中文映射补全。请参阅 docs/build.md。")
    print(path)


def compact(text):
    return re.sub(r"\s+", "", text).casefold()


def identity_terms():
    """Simple text fields only. Never echo a matched value to a build log."""
    fields = {}
    for name in ("chdsetup.tex", "private/info.tex"):
        file = Path(name)
        if not file.is_file():
            continue
        source = re.sub(r"(?<!\\)%[^\n]*", "", file.read_text(encoding="utf-8"))
        for key, value in re.findall(
            r"\\(?:re)?newcommand\{\\(AuthorCN|AuthorEN|StudentID|SupervisorCN|SupervisorEN)\}\{([^{}]+)\}",
            source,
        ):
            fields[key] = compact(value.replace(r"\quad", ""))
    terms = set(fields.values())
    if "SupervisorCN" in fields:
        terms.add(re.sub(r"(?:副?教授|讲师|研究员)$", "", fields["SupervisorCN"]))
    if "SupervisorEN" in fields:
        terms.add(re.sub(r"^(?:prof|dr)\.?", "", fields["SupervisorEN"]))
    extra = Path("private/deny.txt")
    if extra.is_file():
        terms.update(compact(t) for t in extra.read_text(encoding="utf-8").splitlines())
    return {t for t in terms if len(t) >= 2}


def check(profile, strict=False):
    import pymupdf

    folder = Path("build", profile)
    issues = []
    log = (folder / "main.log").read_text(encoding="utf-8", errors="replace")
    if re.search(r"undefined (?:references|citations)|(?:Citation|Reference).*undefined|"
                 r"multiply defined|Missing character|Overfull \\[hv]box|LaTeX Error", log, re.I):
        issues.append("请检查日志中的引用、缺字或排版越界")
    blg = folder / "main.blg"
    if blg.exists() and re.search(r"Warning--|error message", blg.read_text(encoding="utf-8", errors="replace")):
        issues.append("参考文献警告，请核对 main.blg")
    with pymupdf.open(folder / "main.pdf") as pdf:
        if any(missing_fonts(pdf)):
            issues.append("缺少中文 ToUnicode 映射，部分阅读器可能不显示中文")
        text = compact("\n".join(p.get_text() for p in pdf))
        contents = compact(str(pdf.get_toc()) + str(pdf.metadata) + pdf.get_xml_metadata())
        if not text or "??" in text:
            issues.append("空文档或未解析的交叉引用")
        if any(abs(p.rect.width-595.28) > 2 or abs(p.rect.height-841.89) > 2 for p in pdf):
            issues.append("存在非 A4 页面")
        if "review" in profile:
            if pdf.metadata.get("author") or pdf.embfile_count():
                issues.append("匿名稿的作者字段或附件不为空")
            for bad in ("10710-", "论文作者签名", "答辩委员会名单", "致谢"):
                if bad in text + contents:
                    issues.append("匿名稿疑似含有编号或实名页面，请人工核查")
                    break
            # Do not match the fixed label “导师姓名职称” as an example name.
            searchable = text.replace("导师姓名职称", "") + contents
            if any(term in searchable for term in identity_terms()):
                issues.append("匿名稿可能残留姓名、学号或自定义敏感词")
        elif strict:
            samples = ["0000000000", "作者姓名", "待填写", "studentname", "论文题目，期刊名称",
                       "城市道路短时交通流量预测方法研究", "仅用于演示计算过程", "待补充", "todo"]
            if any(sample in text for sample in samples):
                issues.append("仍有模板示例或待填项，请核对封面、名单、摘要及成果页")
            if "论文独创性声明" not in contents or not pdf.metadata.get("author"):
                issues.append("未识别正式稿，请检查 main.tex 是否仍选用了 review")
        print(profile, len(pdf), "页", "；".join(issues) if issues else "基础检查通过")
    return not issues


def main():
    os.chdir(ROOT)
    parser = argparse.ArgumentParser(description="长安大学硕士论文工具，所有文件在本机处理")
    parser.add_argument("command", choices=[*PROFILES, "init", "doctor", "all", "check",
                                          "preflight", "example", "word", "daily"])
    cmd = parser.parse_args().command
    if cmd == "doctor":
        return doctor()
    if cmd == "init":
        return init()
    if cmd == "example":
        return subprocess.run([sys.executable, "examples/traffic.py"], check=True)
    if cmd == "word":
        build("thesis")
        return subprocess.run([sys.executable, "tools/word.py"], check=True)
    if cmd in PROFILES:
        return build(cmd)
    profiles = PROFILES if cmd in ("all", "check") else ("thesis", "review")
    for profile in profiles:
        build(profile)
    if cmd != "all":
        passed = [check(p, cmd == "preflight") for p in profiles]
        if not all(passed):
            raise SystemExit(1)
        print("仍需人工复查图像、隐名、数据、引用及学院的提交要求。")


if __name__ == "__main__":
    try:
        main()
    except (ModuleNotFoundError, FileNotFoundError, subprocess.CalledProcessError) as error:
        sys.exit(f"{error}\n请运行 python thesis.py doctor 并查看 docs/build.md。")
