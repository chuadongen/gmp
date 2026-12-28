"""Step 1, LOAD: read the built website and its documents.

Each source becomes a dictionary: its title, address and labels, plus a list of
sections. A section is (heading, [paragraphs]). Nothing outside dist/ is read.
"""
import re

import pdfplumber
from bs4 import BeautifulSoup

from settings import SITE

BANNER = "This is a fictional website made for a private learning project."
SKIP_TYPES = {"Search", "Section index"}   # lists of links, no content of their own


def clean(text):
    text = text.replace("-\n", "-")   # a hyphenated word wrapped over two lines
    return re.sub(r"\s+", " ", text).strip()


def table_lines(rows):
    """Write each table row as 'Column: value; Column: value', so that a figure
    never gets separated from the heading that says what it means."""
    rows = [[clean(c or "") for c in row] for row in rows]
    header = rows.pop(0)
    # A two-row header has gaps in its first row; fill them from the second.
    if "" in header[1:] and rows and rows[0][0] == "":
        second = rows.pop(0)
        group = next(c for c in header[1:] if c)
        header = [header[0]] + [f"{c}, {group}" for c in second[1:]]
    if header == ["Item", "Rule"]:
        return [f"{item}: {rule}" for item, rule in rows]
    return ["; ".join(f"{h}: {c}" if h else c for h, c in zip(header, row)) for row in rows]


# ------------------------------------------------------------------ web pages

def load_page(path):
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    labels = {m["name"][4:]: m["content"]
              for m in soup.find_all("meta", attrs={"name": re.compile("^gmp:")})}
    if labels.get("type") in SKIP_TYPES:
        return None
    main = soup.find("main")
    # Remove menus and buttons, and the visible date (kept as a label instead).
    for junk in main.select(".crumbs, .tabs, .page-tools, p.date"):
        junk.decompose()

    sections, parent = [("", [])], ""
    for tag in main.find_all(["h1", "h2", "h3", "p", "li", "table"]):
        if tag.name != "table" and tag.find_parent("table") or tag.name == "p" and tag.find_parent("li"):
            continue   # already included with its table or list item
        if tag.name == "h1":
            continue   # the page title, kept separately
        if tag.name == "h2":
            parent = clean(tag.get_text())
            sections.append((parent, []))
        elif tag.name == "h3":         # keep the heading (or tab) it sits under
            sections.append((" > ".join(filter(None, [parent, clean(tag.get_text())])), []))
        elif tag.name == "table":
            rows = [[c.get_text(" ") for c in tr.find_all(["th", "td"])] for tr in tag.find_all("tr")]
            sections[-1][1].extend(table_lines(rows))
        else:
            sections[-1][1].append(clean(tag.get_text(" " if tag.find("p") else "")))
    return {
        "id": labels["asset_id"], "title": labels["title"], "kind": labels["type"],
        "url": path.relative_to(SITE).as_posix(), "register_year": None,
        "labels": {k: labels[k] for k in ("status", "effective", "published") if k in labels},
        "sections": sections,
    }


# ------------------------------------------------------------------ documents

def pdf_sections(path):
    """Read a register in page order. Bold 11-point lines are its headings.
    Anything above the first heading is the cover text, which is left out."""
    sections = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            tables = page.find_tables()
            items = [(t.bbox[1], "table", t.extract()) for t in tables]
            for line in page.extract_text_lines():
                if any(t.bbox[1] <= line["top"] <= t.bbox[3] for t in tables):
                    continue
                first = line["chars"][0]
                heading = "Bold" in first["fontname"] and first["size"] < 13
                items.append((line["top"], "heading" if heading else "text", line["text"]))
            for _, kind, value in sorted(items, key=lambda item: item[0]):
                if kind == "heading":
                    if not value.endswith("(continued)"):
                        sections.append((value, []))
                        after_table = False
                elif not sections:
                    continue
                elif kind == "table":
                    sections[-1][1].extend(table_lines(value))
                    after_table = True
                else:
                    body = sections[-1][1]
                    # A line that starts a numbered rule or footnote is a new paragraph.
                    if not body or after_table or re.match(r"(\d+\.\d+|[a-d]\.|[*^†‡]) ", value) or body[-1].endswith("."):
                        body.append(value)
                    else:
                        body[-1] += " " + value
                    after_table = False
    return sections


def text_sections(path):
    """Read a transcript. Each question or 'Section:' line starts a new section.
    The title lines above the first [00:00] are left out."""
    lines = [line.strip() for line in path.read_text(encoding="utf-8").splitlines()]
    spoken = [line for line in lines if re.match(r"\[\d", line)]
    sections = [("", [])]
    for line in spoken or lines:       # the infographic's text has no times
        if not line or BANNER in line:
            continue
        if re.match(r"\[[\d:]+\] (Host\b|Section:)", line):
            sections.append(("", []))
        sections[-1][1].append(line)
    return sections


def load_documents():
    """Documents carry no labels themselves. Their titles and dates are the ones
    shown beside their links on the website's section pages."""
    sources, seen = [], set()
    for index_page in sorted(SITE.glob("*/index.html")):
        soup = BeautifulSoup(index_page.read_text(encoding="utf-8"), "html.parser")
        for item in soup.select("main ul.documents li"):
            link = item.find("a")
            path = (index_page.parent / link["href"]).resolve()
            if path in seen:
                continue
            seen.add(path)
            kind, _, date = item.select_one(".note").get_text().partition(" · ")
            title = link.get_text()
            year = re.match(r"Policy Rules Register (\d{4})", title)
            if path.suffix == ".pdf":
                sections = pdf_sections(path)
            elif path.suffix == ".svg":   # a picture: read the text file beside it
                sections = text_sections(path.with_name(path.stem + "_ocr.txt"))
            else:
                sections = text_sections(path)
            sources.append({
                "id": path.name.split("_")[0], "title": title, "kind": kind,
                "url": path.relative_to(SITE).as_posix(),
                "register_year": int(year[1]) if year else None,
                "labels": {"date": date}, "sections": sections,
            })
    return sources


def load_all():
    if not SITE.is_dir():
        raise SystemExit("The website has not been built yet. Run: python tools/build.py")
    pages = [load_page(p) for p in sorted(SITE.rglob("*.html"))]
    return [p for p in pages if p] + load_documents()
