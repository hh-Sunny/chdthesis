"""Make XeTeX's embedded Fandol fonts usable without a viewer's external CMaps."""
from pathlib import Path


def unicode_stream(mapping):
    rows = [f"<{cid:04X}> <{chr(u).encode('utf-16-be').hex().upper()}>"
            for cid, u in sorted(mapping.items())]
    lines = ["/CIDInit /ProcSet findresource begin", "12 dict begin", "begincmap",
             "/CIDSystemInfo << /Registry (Adobe) /Ordering (UCS) /Supplement 0 >> def",
             "/CMapName /CHD-GB1-UCS def", "/CMapType 2 def",
             "1 begincodespacerange", "<0000> <FFFF>", "endcodespacerange"]
    for start in range(0, len(rows), 100):
        group = rows[start:start + 100]
        lines.extend([f"{len(group)} beginbfchar", *group, "endbfchar"])
    lines.extend(["endcmap", "CMapName currentdict /CMap defineresource pop",
                  "end", "end", ""])
    return "\n".join(lines).encode("ascii")


def missing_fonts(doc):
    """Limit additions to Identity-H Fandol subsets from the Adobe-GB1 collection."""
    seen = set()
    for page in doc:
        for xref, ext, kind, name, _, encoding, *_ in page.get_fonts(full=True):
            if xref in seen or not xref:
                continue
            seen.add(xref)
            if (kind != "Type0" or ext != "cid" or encoding != "Identity-H"
                    or not name.split("+")[-1].startswith("Fandol")
                    or doc.xref_get_key(xref, "ToUnicode")[0] != "null"):
                continue
            refs = doc.xref_get_key(xref, "DescendantFonts")[1]
            descendant = int(refs.lstrip("[ ").split()[0])
            if doc.xref_get_key(descendant, "CIDSystemInfo/Ordering")[1] == "GB1":
                yield xref


def embed_mapping(path: Path):
    import pymupdf

    with pymupdf.open(path) as doc:
        fonts = list(missing_fonts(doc))
        if not fonts:
            return
        # MuPDF exposes CID values for these CID-keyed CFF fonts. Identity-H uses
        # that same 16-bit value in the content stream. Only keep used characters.
        mapping = {}
        for page in doc:
            for span in page.get_texttrace():
                if span["font"].startswith("Fandol"):
                    for code, cid, *_ in span["chars"]:
                        if 0 < cid <= 65535 and code not in (0, 0xFFFD):
                            mapping[cid] = code
        if not mapping:
            raise ValueError("未能读取 Fandol 的中文字形映射，请检查 PDF。")
        cmap = doc.get_new_xref()
        doc.update_object(cmap, "<<>>")
        doc.update_stream(cmap, unicode_stream(mapping))
        for font in fonts:
            doc.xref_set_key(font, "ToUnicode", f"{cmap} 0 R")
        doc.saveIncr()
    print(f"已内嵌中文映射，覆盖 {len(mapping)} 个字形。")
