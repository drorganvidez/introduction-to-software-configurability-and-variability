"""One-page PDF written by hand, with no dependencies.

The Helvetica font with WinAnsiEncoding supports the characters in
cp1252, which includes accented letters, the ñ and the euro sign.
Characters that are not in cp1252 are written as ?.
"""


def _bytes(text):
    return text.encode("cp1252", errors="replace")


def _escape(text):
    text = text.replace("\\", "\\\\")
    return text.replace("(", "\\(").replace(")", "\\)")


def export(tasks, path):
    lines = [f"[{'x' if t.done else ' '}] {t.id} {t.title}"
             for t in tasks]
    stream = "BT /F1 11 Tf 56 780 Td 14 TL\n"
    stream += "".join(f"({_escape(x)}) '\n" for x in lines)
    stream += "ET"
    objects = [
        "<< /Type /Catalog /Pages 2 0 R >>",
        "<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        "<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842]"
        " /Contents 4 0 R /Resources << /Font << /F1 5 0 R >>"
        " >> >>",
        f"<< /Length {len(_bytes(stream))} >>\n"
        f"stream\n{stream}\nendstream",
        "<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica"
        " /Encoding /WinAnsiEncoding >>",
    ]
    output = b"%PDF-1.4\n"
    offsets = []
    for n, obj in enumerate(objects, 1):
        offsets.append(len(output))
        output += _bytes(f"{n} 0 obj\n{obj}\nendobj\n")
    xref = len(output)
    output += f"xref\n0 {len(objects) + 1}\n".encode()
    output += b"0000000000 65535 f \n"
    for p in offsets:
        output += f"{p:010d} 00000 n \n".encode()
    output += (f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R"
               f" >>\nstartxref\n{xref}\n%%EOF\n").encode()
    with open(path, "wb") as f:
        f.write(output)
