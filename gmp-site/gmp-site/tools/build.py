"""Build the GMP website into dist/. Python standard library only.

Usage, from the folder that holds CLAUDE.md: python tools/build.py

Reads content/, public/documents/ and site-src/. Titles and dates of the
linked documents come from the front matter in documents-src/; their text is
never turned into web pages. Page wording is rendered exactly as written.
"""
import html
import json
import re
import shutil
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DOCS = ROOT / "public" / "documents"
SRC = ROOT / "site-src"
OUT = ROOT / "dist"

FICTION = ("This is a fictional website made for a private learning project. "
           "GMP and the Goodlands do not exist. Nothing here is financial advice.")
SECTIONS = [
    ("Starting out", "starting-out", "Your LearnFuture Account and how to use it."),
    ("My work changed", "my-work-changed", "Income support between jobs."),
    ("Building for later", "building-for-later", "Your Central Reserve, contributions and interest."),
    ("Owning a home", "owning-a-home", "Using your savings to buy and pay for a home."),
    ("Paying for healthcare", "paying-for-healthcare", "Hospital bills, outpatient care and national health insurance."),
    ("Nearing retirement", "nearing-retirement", "Turning 55, withdrawals and income for life."),
    ("Looking after your people", "looking-after-your-people", "Nominations and what happens when a member dies."),
    ("Moving on", "moving-on", "Leaving the Goodlands."),
    ("For employers", "for-employers", "Contributing for your employees and paying on time."),
    ("Rules & Numbers", "rules-and-numbers", "How our rules work, the Policy Rules Register, and key terms."),
    ("Ask GMP", "ask-gmp", "Common questions, contact details and appeals."),
    ("News", "news", "Announcements from GMP."),
    ("Archive", "archive", "Rules that no longer apply, kept for reference."),
]
# The menu's first row holds the sections people choose by situation, the second the rest.
FIRST_ROW = 9
DATE_LABELS = [("effective", "Effective from"), ("published", "Published"), ("recorded", "Recorded")]
DOC_KINDS = {"PDF": "PDF", "Transcript": "Transcript", "Infographic": "Infographic"}
# Pages that name the current register in their text: the first mention links to the PDF.
REGISTER_MENTIONS = {"H02", "H12", "H29"}
esc = html.escape


def read(path):
    """Return (front matter dict, body) of a Markdown file."""
    _, front, body = path.read_text(encoding="utf-8").split("---\n", 2)
    meta = {}
    for line in front.strip().splitlines():
        key, value = line.split(":", 1)
        meta[key.strip()] = value.strip().strip('"')
    return meta, body.strip()


def slugify(text):
    return re.sub(r"[^a-z0-9]+", "-", re.sub(r"['’]", "", text.lower())).strip("-")


# ---------------------------------------------------------------- Markdown

def inline(text, link):
    text = esc(text, quote=False)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)",
                  lambda m: f'<a href="{esc(link(m[2]))}">{m[1]}</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", text)


def table(lines, fmt):
    rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in lines]
    head = "".join(f'<th scope="col">{fmt(c)}</th>' if c else "<td></td>" for c in rows[0])
    body = "".join(
        f'<tr><th scope="row">{fmt(r[0])}</th>' + "".join(f"<td>{fmt(c)}</td>" for c in r[1:]) + "</tr>\n"
        for r in rows[2:])
    return (f'<div class="table-wrap"><table>\n<thead><tr>{head}</tr></thead>\n'
            f"<tbody>\n{body}</tbody></table></div>")


def markdown(body, link, faq=False):
    """Render the small Markdown subset that content/ uses. Fails on anything else."""
    fmt = lambda s: inline(s, link)
    out = []
    for block in re.split(r"\n\s*\n", body):
        lines = block.strip("\n").splitlines()
        first = lines[0]
        question = re.fullmatch(r"\*\*(.+?)\*\*", first)
        if m := re.match(r"(#{1,3}) (.+)", first):
            assert len(lines) == 1, block
            n = len(m[1])
            out.append(f'<h{n} id="{slugify(m[2])}">{fmt(m[2])}</h{n}>')
        elif first.startswith("|"):
            out.append(table(lines, fmt))
        elif first.startswith("> "):
            out.append("<blockquote><p>" + fmt(" ".join(l.lstrip("> ") for l in lines)) + "</p></blockquote>")
        elif re.match(r"- |\d+\. ", first):
            tag = "ul" if first.startswith("- ") else "ol"
            marker = r"- " if tag == "ul" else r"\d+\. "
            assert all(re.match(marker, l) for l in lines), block
            items = "\n".join(f"<li>{fmt(re.sub('^' + marker, '', l))}</li>" for l in lines)
            out.append(f"<{tag}>\n{items}\n</{tag}>")
        elif faq and question:
            out.append(f'<h2 class="question" id="{slugify(question[1])}">{fmt(question[1])}</h2>\n'
                       f"<p>{fmt(' '.join(lines[1:]))}</p>")
        else:
            out.append(f"<p>{fmt(' '.join(lines))}</p>")
    return "\n".join(out)


# ---------------------------------------------------------------- Site model

def load():
    slugs = {name: slug for name, slug, _ in SECTIONS}
    pages, docs = {}, {}
    for path in sorted(CONTENT.glob("*/[A-Z][0-9]*.md")):
        meta, body = read(path)
        aid, stem = path.stem.split("_", 1)
        home = path.parent.name == "home"
        assert home or slugs[meta["section"]] == path.parent.name, path
        url = "index.html" if home else f"{path.parent.name}/{stem.replace('_', '-')}.html"
        pages[aid] = {"meta": meta, "body": body, "url": url, "home": home}
    for path in sorted((ROOT / "documents-src").glob("[A-Z][0-9]*.md")):
        meta, _ = read(path)
        aid = meta["asset_id"]
        files = [f for f in sorted(DOCS.glob(f"{aid}_*")) if not f.stem.endswith(("_alt", "_ocr"))]
        assert len(files) == 1, (aid, files)
        docs[aid] = {"meta": meta, "url": f"documents/{files[0].name}", "file": files[0]}
    return pages, docs


def date_line(meta):
    return next((f"{label} {meta[key]}" for key, label in DATE_LABELS if key in meta), "")


def section_pages(pages, name):
    """Guides and articles first, then FAQs. News runs newest first."""
    found = [p for p in pages.values() if p["meta"]["section"] == name]
    if name == "News":
        return sorted(found, key=lambda p: datetime.strptime(p["meta"]["published"], "%d %b %Y"), reverse=True)
    return sorted(found, key=lambda p: (p["meta"]["type"] == "FAQ", p["meta"]["asset_id"]))


# ---------------------------------------------------------------- Templates

MARK = ('<svg class="mark" viewBox="0 0 40 40" aria-hidden="true" focusable="false">'
        '<circle cx="20" cy="14" r="7" fill="#e3b04b"/>'
        '<path d="M0 25Q20 13 40 25V40H0Z" fill="#fff"/>'
        '<path d="M20 20V40M12 21Q9 30 3 40M28 21Q31 30 37 40" stroke="#0f4a3c" stroke-width="2.2" fill="none"/></svg>')


def layout(title, metas, root, current, main, aside="", body_class="", scripts=""):
    brand, nav_names, tools = (CONTENT / "_shared/header.md").read_text(encoding="utf-8").strip().splitlines()
    search, signin = tools.split(" | ")
    # The brief's section list leads. header.md may lag behind it, but must agree on names and order.
    listed = nav_names.split(" · ")
    assert [name for name, _, _ in SECTIONS if name in listed] == listed, listed
    short, long = brand.split(" | ")
    items = [
        f'<li><a href="{root}{slug}/index.html"{" aria-current=" + chr(34) + "true" + chr(34) if name == current else ""}>{esc(name)}</a></li>'
        for name, slug, _ in SECTIONS]
    nav = "\n".join("<ul>\n" + "\n".join(row) + "\n</ul>" for row in (items[:FIRST_ROW], items[FIRST_ROW:]))
    footer = "\n".join(f"<p>{esc(line, quote=False)}</p>" for line in
                       (CONTENT / "_shared/footer.md").read_text(encoding="utf-8").strip().splitlines()
                       if line != "---")  # a Markdown divider, not wording
    meta_tags = "\n".join(f'<meta name="gmp:{esc(k)}" content="{esc(v)}">' for k, v in metas.items())
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title, quote=False)} | GMP</title>
{meta_tags}
<link rel="icon" href="{root}assets/icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{root}assets/style.css">
<script src="{root}assets/site.js" defer></script>{scripts}
</head>
<body{f' class="{body_class}"' if body_class else ''}>
<a class="skip" href="#main">Skip to main content</a>
<div class="fiction" role="note"><p>{FICTION}</p></div>
<header class="site-header">
<div class="bar">
<a class="brand" href="{root}index.html">{MARK}<span><b>{esc(short)}</b><span class="sep"> | </span><span class="long">{esc(long)}</span></span></a>
<form class="search" role="search" action="{root}search.html">
<input type="search" name="q" aria-label="{esc(search)}" placeholder="{esc(search)}">
<button type="submit" aria-label="{esc(search)}"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="8.5" cy="8.5" r="5.5"/><path d="M13 13l5 5"/></svg></button>
</form>
<button class="signin" type="button">{esc(signin)}</button>
<button class="menu" type="button" aria-expanded="false" aria-controls="site-nav" hidden>Menu</button>
</div>
<nav id="site-nav" class="site-nav" aria-label="Main">
{nav}
</nav>
</header>
<div class="page">
<main id="main" tabindex="-1">
{main}
</main>
{aside}
</div>
<footer class="site-footer">
<div class="footer-inner">
{footer}
</div>
</footer>
</body>
</html>
"""


def crumbs(root, name=None, slug=None):
    trail = f'<a href="{root}index.html">Home</a>'
    if name:
        trail += f' <span aria-hidden="true">›</span> <a href="{root}{slug}/index.html">{esc(name)}</a>'
    return f'<nav class="crumbs" aria-label="Breadcrumb">{trail}</nav>'


def with_date(rendered, meta):
    line = date_line(meta)
    return rendered.replace("</h1>", f'</h1>\n<p class="date">{esc(line)}</p>', 1) if line else rendered


def build_home(page, link):
    rendered = with_date(markdown(page["body"], link), page["meta"])
    for name, slug, _ in SECTIONS:  # each life moment's name leads to its section
        rendered = rendered.replace(f"<li><strong>{name}.</strong>",
                                    f'<li><strong><a href="{slug}/index.html">{name}.</a></strong>')
    parts = re.split(r"(?=<h2)", rendered)
    names = ["intro", "moments", "popular"]
    assert len(parts) == len(names)
    return "\n".join(f'<section class="{n}"><div class="inner">\n{p.strip()}\n</div></section>'
                     for n, p in zip(names, parts))


def build_section(name, intro, pages, docs):
    def item(entry, extra=""):
        date = date_line(entry["meta"])
        note = " · ".join(x for x in (extra, date) if x)
        return (f'<li><a href="../{entry["url"]}">{esc(entry["meta"]["title"], quote=False)}</a>'
                + (f'<span class="note">{esc(note)}</span>' if note else "") + "</li>")

    out = [crumbs("../"), f"<h1>{esc(name)}</h1>", f'<p class="lead">{esc(intro)}</p>',
           '<ul class="listing">', *[item(p) for p in section_pages(pages, name)], "</ul>"]
    here = [d for d in docs.values() if d["meta"]["section"] == name]
    if here:
        out += ["<h2>Documents</h2>", '<ul class="listing documents">',
                *[item(d, DOC_KINDS[d["meta"]["type"]]) for d in here], "</ul>"]
    for d in here:
        if d["meta"]["type"] == "Infographic":
            ocr = d["file"].with_name(d["file"].stem + "_ocr.txt")
            out.append(f'<figure><a href="../{d["url"]}"><img src="../{d["url"]}" width="600" height="400" '
                       f'alt="{esc(d["meta"]["alt"])}"></a>'
                       f'<figcaption><a href="../documents/{ocr.name}">Text file of this image</a></figcaption></figure>')
    return "\n".join(out)


def build():
    pages, docs = load()
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    shutil.copytree(DOCS, OUT / "documents")
    for f in SRC.iterdir():
        shutil.copy(f, OUT / "assets" / f.name)

    def write(url, text):
        path = OUT / url
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    slugs = {name: slug for name, slug, _ in SECTIONS}
    for aid, page in pages.items():
        meta, root = page["meta"], "" if page["home"] else "../"
        link = lambda target: root + (pages.get(target) or docs[target])["url"]
        if page["home"]:
            write(page["url"], layout(meta["title"], meta, root, None, build_home(page, link), body_class="home"))
            continue
        name, slug = meta["section"], slugs[meta["section"]]
        rendered = with_date(markdown(page["body"], link, faq=meta["type"] == "FAQ"), meta)
        if aid in REGISTER_MENTIONS:
            assert "Policy Rules Register" in rendered, aid
            rendered = rendered.replace("Policy Rules Register",
                                        f'<a href="{link("P01")}">Policy Rules Register</a>', 1)
        siblings = "\n".join(
            f'<li><a href="{root}{p["url"]}"{" aria-current=" + chr(34) + "page" + chr(34) if p is page else ""}>'
            f'{esc(p["meta"]["title"], quote=False)}</a></li>' for p in section_pages(pages, name))
        aside = (f'<nav class="siblings" aria-labelledby="siblings-title">\n<p id="siblings-title">{esc(name)}</p>\n'
                 f"<ul>\n{siblings}\n</ul>\n</nav>")
        main = f"{crumbs(root, name, slug)}\n<article>\n{rendered}\n</article>"
        write(page["url"], layout(meta["title"], meta, root, name, main, aside))

    for name, slug, intro in SECTIONS:
        metas = {"section": name, "type": "Section index"}
        write(f"{slug}/index.html", layout(name, metas, "../", name, build_section(name, intro, pages, docs),
                                           body_class="section"))

    listing = [{"url": p["url"], "title": p["meta"]["title"], "section": p["meta"]["section"]} for p in pages.values()]
    data = json.dumps(listing, ensure_ascii=False).replace("<", "\\u003c")
    main = ('<h1>Search</h1>\n<p id="search-status" role="status">Type a word in the search box above.</p>\n'
            '<ol id="search-results" class="listing"></ol>\n'
            f'<script type="application/json" id="search-pages">{data}</script>')
    write("search.html", layout("Search", {"type": "Search"}, "", None, main, body_class="section",
                                scripts='\n<meta name="robots" content="noindex">\n<script src="assets/search.js" defer></script>'))
    print(f"Built {len(pages)} pages, {len(SECTIONS)} section pages and {len(docs)} documents into {OUT}")


if __name__ == "__main__":
    build()
