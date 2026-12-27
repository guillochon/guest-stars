"""Read a page image or PDF pages by machine, with the RapidOCR that is installed with bibctl.

    python research/ocr_page.py FILE [FIRST[-LAST]] [--json]

FILE is an image or a PDF; pages of a PDF count from 1. Each line is printed as: left top right bottom, score, text (in pixels of the
image; a PDF page is read at 3 pixels to a point). --json prints a list of pages instead: {"page", "width", "height", "lines": [[box, score, text]]}.

Any Python can start it: it goes on with bibctl's own, so that no other needs RapidOCR. The model reads Chinese, Japanese, Latin and Greek
letters, not Hangul, Cyrillic or Arabic. The text is a help to find a passage: check the words against the page before you use them.
"""
import json
import os
import subprocess
import sys
from pathlib import Path


def bibctl_python() -> Path:
    root = Path(subprocess.run(["uv", "tool", "dir"], capture_output=True, text=True, check=True).stdout.strip()) / "bibctl"
    return next(p for p in (root / "Scripts/python.exe", root / "bin/python") if p.exists())


def pages(path: Path, span: str):
    """(number, image) of every page asked for."""
    from PIL import Image
    if path.suffix.lower() != ".pdf":
        yield 1, Image.open(path).convert("RGB")
        return
    import pypdfium2
    doc = pypdfium2.PdfDocument(path)
    first, _, last = (span or f"1-{len(doc)}").partition("-")
    for n in range(int(first), int(last or first) + 1):
        yield n, doc[n - 1].render(scale=3).to_pil().convert("RGB")


def main(argv: list[str]) -> None:
    import numpy
    import onnxruntime
    from rapidocr import RapidOCR
    args = [a for a in argv if a != "--json"]
    gpu = "DmlExecutionProvider" in onnxruntime.get_available_providers()
    read = RapidOCR(params={"Global.log_level": "error", "EngineConfig.onnxruntime.use_dml": gpu})
    out = []
    for n, image in pages(Path(args[0]), args[1] if len(args) > 1 else ""):
        r = read(numpy.asarray(image)[:, :, ::-1])  # it expects blue first, as OpenCV does
        found = [] if r.boxes is None else zip(r.boxes.tolist(), r.scores, r.txts)
        lines = [[[round(f(p[i] for p in b)) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))], round(float(s), 2), t] for b, s, t in found]
        out.append({"page": n, "width": image.width, "height": image.height, "lines": lines})
        if "--json" not in argv:
            print(f"## page {n}, {image.width} x {image.height}")
            for box, score, text in lines:
                print(*box, score, text)
    if "--json" in argv:
        print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if not os.environ.get("OCR_PAGE_CHILD"):
        env = {**os.environ, "OCR_PAGE_CHILD": "1", "PYTHONUTF8": "1"}
        calm = getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0)
        sys.exit(subprocess.run([str(bibctl_python()), __file__, *sys.argv[1:]], env=env, creationflags=calm).returncode)
    main(sys.argv[1:])
