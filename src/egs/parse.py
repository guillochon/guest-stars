"""Read a Kanripo text file into one clean string.

Kanripo marks page breaks as <pb:...>, line ends as ¶, characters outside
Unicode as &KRnnnn;, and (in the Siku editions) interlinear commentary as
(…/…). The result keeps main text and commentary in reading order, with a mask
that says which characters are commentary, and the chapter headings.
"""
import re
from dataclasses import dataclass, field

# Variant forms in the Siku editions, mapped one-to-one so offsets survive.
VARIANTS = str.maketrans({
    "黄": "黃", "寜": "寧", "寕": "寧", "歴": "歷", "曆": "歷", "嵗": "歲", "歳": "歲",
    "髙": "高", "恵": "惠", "竒": "奇", "晝": "晝", "昼": "晝", "于": "于", "扵": "於",
    "荘": "莊", "僖": "僖", "隠": "隱", "恒": "恆", "眀": "明", "栢": "柏", "徴": "徵",
    "征": "徵", "憙": "嘉", "虗": "虛", "虚": "虛", "㫖": "旨", "逺": "遠", "録": "錄", "啓": "啟", "寳": "寶", "徳": "德", "熈": "熙", "鹹": "咸",
})

_TAG = re.compile(r"<pb:[^>]*>|¶|[\s　]+")
_ENT = re.compile(r"&[A-Za-z0-9\-]+;")
_HEADING = re.compile(r"^(?:\*+\s+|[A-Z]?\d+(?:\.\d+)*\s*《)(.*)$")
_PARNUM = re.compile(r"^[A-Z]?\d+(?:\.\d+)+")


@dataclass
class Doc:
    text: str = ""
    comm: bytearray = field(default_factory=bytearray)   # 1 where commentary
    heads: list = field(default_factory=list)            # (offset, heading)


def parse(raw):
    doc = Doc()
    out, mask = [], bytearray()
    in_comm = False
    lead = []            # first lines of a Siku file: title, juan, chapter name
    n_content = 0
    for line in raw.splitlines():
        if line.startswith("#"):
            continue
        m = _HEADING.match(line.strip())
        if m:
            doc.heads.append((len(mask), m.group(1).strip("》 ")))
            continue
        line = _ENT.sub("〓", _TAG.sub("", _PARNUM.sub("", line.strip())))
        if not line:
            continue
        n_content += 1
        if n_content <= 8:
            lead.append(line)
        for c in line:
            if c == "(":
                in_comm = True
            elif c == ")":
                in_comm = False
            elif c == "/" and in_comm:
                continue
            else:
                out.append(c)
                mask.append(1 if in_comm else 0)
    doc.text = "".join(out).translate(VARIANTS)
    doc.comm = mask
    if not doc.heads:
        doc.heads.append((0, "".join(lead).translate(VARIANTS)[:120]))
    return doc
