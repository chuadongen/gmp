"""Finds each passage in its original file, letter for letter, and highlights it there.

No language model is involved, and it does not reuse the reading code in load.py: PDFs are
read with a different library. So a mistake made while loading shows up here as a mismatch.

Usage: rag/.venv/Scripts/python rag/source_check.py    (checks every passage in the index)

Only spaces and line breaks are ignored. The index writes a table row as "Column: value;
Column: value", so for a row the values must follow one another in the original in the
same order, and every column name must appear there too.
"""
import base64
import html
import io
import json
from functools import lru_cache

import pypdfium2
import pypdfium2.raw as pdfium
from bs4 import BeautifulSoup
from bs4.element import Comment, Doctype

import settings

SCALE = 1.6       # size of PDF pages on screen


def strip(text):
    return "".join(text.split())


class Original:
    """The letters of a file in order, each with the place it came from."""

    def __init__(self, letters):
        letters = [(c, place) for c, place in letters if not c.isspace() and c not in "\0\ufeff"]
        self.text = "".join(c for c, _ in letters)
        self.places = [place for _, place in letters]


def text_nodes(soup):
    root = soup.find("main") or soup
    return [n for n in root.find_all(string=True)
            if not isinstance(n, (Comment, Doctype)) and n.parent.name not in ("script", "style")]


def text_file(path):
    """The file that holds a document's words. A picture's words are in the file beside it."""
    return path.with_name(path.stem + "_ocr.txt") if path.suffix == ".svg" else path


@lru_cache(maxsize=64)
def read_original(path, changed):     # `changed` is the file's date, so an edit is noticed
    if path.suffix == ".html":
        soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        return Original([(c, (n, i)) for n, node in enumerate(text_nodes(soup))
                         for i, c in enumerate(node)])
    if path.suffix == ".pdf":
        letters, document = [], pypdfium2.PdfDocument(path)
        for number, page in enumerate(document):
            words = page.get_textpage()
            for i in range(words.count_chars()):
                # This library writes a hyphen at the end of a line as character 2.
                letter = chr(pdfium.FPDFText_GetUnicode(words, i)).replace("\x02", "-")
                letters.append((letter, (number, i)))
        document.close()
        return Original(letters)
    return Original([(c, (0, i)) for i, c in enumerate(text_file(path).read_text(encoding="utf-8"))])


def original(passage):
    path = text_file(settings.SITE / passage["url"])
    return read_original(path, path.stat().st_mtime)


def find_line(text, line, start):
    """Where a line of a passage sits in the original: (position, length), or None."""
    def find(wanted):
        at = text.find(wanted, start)
        at = at if at >= 0 else text.find(wanted)
        return (at, len(wanted)) if wanted and at >= 0 else None

    # As written, or as "Item: rule" where the colon stands for a cell border.
    if found := find(strip(line)) or find(strip(line.replace(": ", "", 1))):
        return found
    cells = []                          # [column name, value] pairs
    for part in line.split("; "):
        name, colon, value = part.partition(": ")
        if colon and all(strip(n) in text for n in name.split(", ")):
            cells.append([name, value])
        elif cells:
            cells[-1][1] += "; " + part  # the "; " was inside a value
        else:
            cells.append(["", part])
    return find(strip("".join(value for _, value in cells))) if len(cells) > 1 else None


def locate(passage):
    """One (line, (position, length) or None) for each line of a passage."""
    text, start = original(passage).text, 0
    for part in filter(None, passage["heading"].split(" > ")):
        at = text.find(strip(part), start)
        start = at + len(strip(part)) if at >= 0 else start
    result = []
    for line in passage["text"].splitlines():
        found = find_line(text, line, start)
        result.append((line, found))
        start = sum(found) if found else start
    return result


def check(passage):
    """What the panel shows: does every line of this passage stand in its original?"""
    try:
        lines = locate(passage)
    except OSError:
        return {"exact": False, "missing": ["The original file could not be opened."]}
    missing = [line for line, found in lines if not found]
    return {"exact": not missing, "missing": missing}


# ------------------------------------------------- the original, highlighted

SCROLL = """<script>addEventListener("load", () => {
  const mark = document.querySelector("mark.found"); if (!mark) return;
  const panel = mark.closest("[role=tabpanel][hidden]");
  if (panel) document.getElementById("tab-" + panel.id).click();
  setTimeout(() => mark.scrollIntoView({block: "center"}), 60);
});</script><style>mark.found{background:#ffd84a!important;color:#101418!important}</style>"""


def highlighted(passage):
    """The original as a web page, with the passage marked in yellow."""
    path = settings.SITE / passage["url"]
    source, lines = original(passage), locate(passage)
    places = {source.places[i] for _, found in lines if found for i in range(found[0], sum(found))}
    if path.suffix == ".html":
        return mark_html(path, places)
    head = ("<!DOCTYPE html><meta charset=utf-8><style>body{margin:0;padding:16px;background:#e4e7ea;"
            "font:16px/1.6 system-ui,sans-serif;color:#101418}pre,.page{background:#fff;margin:0 auto 16px}"
            "pre{padding:20px;white-space:pre-wrap;font:inherit;max-width:75ch}.page{position:relative}"
            ".page img{display:block;width:100%}mark.box{position:absolute;mix-blend-mode:multiply}"
            "img.whole{display:block;width:100%;background:#fff;margin-bottom:16px}</style>" + SCROLL)
    if path.suffix == ".pdf":
        return head + mark_pdf(path, places)
    text = text_file(path).read_text(encoding="utf-8")
    picture = (f"<img class=whole src='/site/{html.escape(passage['url'])}' alt=''>"
               "<p>The search reads this picture's words from the text file beside it:</p>"
               if path.suffix == ".svg" else "")
    return head + picture + "<pre>" + marked(text, {i for _, i in places}) + "</pre>"


def runs(positions):
    """Group positions into (first, last), joining those with only a small gap."""
    groups = []
    for p in sorted(positions):
        if groups and p - groups[-1][1] <= 2:
            groups[-1][1] = p
        else:
            groups.append([p, p])
    return groups


def marked(text, positions):
    out, at = "", 0
    for first, last in runs(positions):
        out += html.escape(text[at:first]) + f"<mark class=found>{html.escape(text[first:last + 1])}</mark>"
        at = last + 1
    return out + html.escape(text[at:])


def mark_html(path, places):
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    for number, node in enumerate(text_nodes(soup)):
        positions = {i for n, i in places if n == number}
        if positions:
            node.replace_with(BeautifulSoup(marked(str(node), positions), "html.parser"))
    return str(soup).replace("</head>", SCROLL + "</head>", 1)


def mark_pdf(path, places):
    body, document = "", pypdfium2.PdfDocument(path)
    for number, page in enumerate(document):
        width, height = page.get_size()
        words, boxes = page.get_textpage(), []
        for i in sorted(i for n, i in places if n == number):
            left, bottom, right, top = words.get_charbox(i, loose=True)
            last = boxes[-1] if boxes else None
            if last and abs(last[1] - bottom) < 2 and -2 < left - last[2] < 8:
                last[2], last[3] = right, max(top, last[3])     # same line: widen the box
            else:
                boxes.append([left, bottom, right, top])
        image = io.BytesIO()
        page.render(scale=SCALE).to_pil().save(image, "PNG")
        marks = "".join(
            f"<mark class='found box' style='left:{100 * l / width:.2f}%;top:{100 * (height - t) / height:.2f}%;"
            f"width:{100 * (r - l) / width:.2f}%;height:{100 * (t - b) / height:.2f}%'></mark>"
            for l, b, r, t in boxes)
        body += (f"<div class=page><img alt='Page {number + 1}' src='data:image/png;base64,"
                 f"{base64.b64encode(image.getvalue()).decode()}'>{marks}</div>")
    document.close()
    return body


if __name__ == "__main__":
    passages = json.loads((settings.INDEX / "passages.json").read_text(encoding="utf-8"))
    bad = [(p, c["missing"]) for p in passages if not (c := check(p))["exact"]]
    for p, missing in bad:
        print(f"\n{p['title']} > {p['heading']} ({p['url']})")
        for line in missing:
            print("   not found word for word:", ascii(line)[:220])
    print(f"\n{len(passages) - len(bad)} of {len(passages)} passages match their original exactly.")
