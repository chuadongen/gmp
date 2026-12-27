"""Check the built site in dist/ against content/ and the brief.

Usage: python tools/check_site.py (run tools/build.py first)
Checks that page wording and metadata match the source exactly, the banner,
header and footer are on every page, every local link works, documents are
unchanged, no real-world names appear, and nothing from design/ is present.
"""
import re
import sys
from collections import Counter
from html.parser import HTMLParser

from build import CONTENT, DOCS, FICTION, OUT, ROOT, SECTIONS, date_line, load
from validate import BANNED

VOID = {"meta", "link", "input", "img", "br"}


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.stack, self.all, self.body, self.links, self.ids, self.meta = [], [], [], [], Counter(), {}
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in VOID:
            self.stack.append((tag, a.get("class")))
        self.links += [a[k] for k in ("href", "src", "action") if a.get(k)]
        if "id" in a:
            self.ids[a["id"]] += 1
        if a.get("name", "").startswith("gmp:"):
            self.meta[a["name"][4:]] = a["content"]

    def handle_endtag(self, tag):
        assert self.stack and self.stack.pop()[0] == tag, f"unbalanced </{tag}>"

    def handle_data(self, data):
        self.all.append(data)
        tags = [t for t, _ in self.stack]
        if "main" in tags and ("p", "date") not in self.stack and ("nav", "crumbs") not in self.stack:
            self.body.append(data)


def squash(text):
    return re.sub(r"[\s·]+", "", text)  # "·" only separates items, and buttons or tabs replace it


def source_text(body):
    body = re.sub(r"^\|[-| ]+\|$", "", body, flags=re.M)
    body = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", body)
    body = re.sub(r"^## Tab: ", "", body, flags=re.M)
    body = re.sub(r"^(#+ |- |\d+\. |> )", "", body, flags=re.M)
    return squash(re.sub(r"[*|]", "", body))


def main():
    errors, pages, docs = [], *load()
    shared = [squash(l) for f in ("header.md", "footer.md")
              for l in (CONTENT / "_shared" / f).read_text(encoding="utf-8").strip().splitlines() if l != "---"]
    shared = [shared[0], squash("".join(name for name, _, _ in SECTIONS))] + shared[3:]  # line 3 is the search box and button
    built = {f.relative_to(OUT).as_posix(): f for f in OUT.rglob("*") if f.is_file()}
    parsed = {u: Page(f.read_text(encoding="utf-8")) for u, f in built.items() if u.endswith(".html")}

    for aid, page in pages.items():
        got = parsed[page["url"]]
        if squash("".join(got.body)) != source_text(page["body"]):
            errors.append(f"{page['url']}: wording differs from {aid}")
        if got.meta != page["meta"]:
            errors.append(f"{page['url']}: metadata differs from {aid}")
        if date_line(page["meta"]) not in "".join(got.all):
            errors.append(f"{page['url']}: date line missing")
    for url, page in parsed.items():
        errors += [f"{url}: id {i} used {n} times" for i, n in page.ids.items() if n > 1]
        text = squash("".join(page.all))
        for want in [squash(FICTION), *shared]:
            if want not in text:
                errors.append(f"{url}: missing '{want[:40]}'")
        for link in page.links:
            target, _, anchor = link.partition("#")
            path = (OUT / url).parent / target if target else OUT / url
            if not path.is_file():
                errors.append(f"{url}: broken link {link}")
            elif anchor and anchor not in parsed[path.resolve().relative_to(OUT).as_posix()].ids:
                errors.append(f"{url}: missing anchor {link}")
    linked = {((OUT / u).parent / l).resolve() for u, p in parsed.items() for l in p.links}
    for entry in [*pages.values(), *docs.values()]:
        if (OUT / entry["url"]).resolve() not in linked:
            errors.append(f"{entry['url']}: nothing links here")
    for f in DOCS.iterdir():
        if (OUT / "documents" / f.name).read_bytes() != f.read_bytes():
            errors.append(f"documents/{f.name}: changed")
    design = {f.name for f in (ROOT / "design").iterdir()}
    for url, f in built.items():
        if f.name in design:
            errors.append(f"{url}: design file in site")
        if f.suffix in {".html", ".css", ".js", ".txt"}:
            text = f.read_text(encoding="utf-8")
            errors += [f"{url}: real-world term {p}" for p in BANNED if re.search(p, text)]
            errors += [f"{url}: mentions {n}" for n in design if n in text]
    if errors:
        sys.exit("FAILED\n" + "\n".join(errors))
    print(f"OK: {len(parsed)} HTML pages checked")


if __name__ == "__main__":
    main()
