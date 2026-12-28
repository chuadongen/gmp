"""Checks that the search system works as designed. It does not judge how good the
answers are: that is what your own test questions are for.

Usage: rag/.venv/Scripts/python rag/check_rag.py
"""
import re
from collections import Counter

from bs4 import BeautifulSoup

from build_index import split
from load import load_all
from search import load_index, search
from settings import CURRENT_REGISTER_YEAR, SITE

def words(text):
    return Counter(re.findall(r"\w+", text))


def check(name, passed):
    print(("PASS  " if passed else "FAIL  ") + name)
    return passed


def missing_words(sources):
    """Words on a web page that did not make it into its passages."""
    lost = {}
    for source in sources:
        if not source["url"].endswith(".html"):
            continue
        main = BeautifulSoup((SITE / source["url"]).read_text(encoding="utf-8"), "html.parser").main
        for skipped in main.select(".crumbs, .tabs, .page-tools, p.date, h1"):
            skipped.decompose()
        kept = " ".join(p["heading"] + " " + p["text"] for p in split(source))
        # Table headings are repeated on every row, so only look for losses.
        gone = words(main.get_text(" ")) - words(kept)
        if gone:
            lost[source["url"]] = dict(gone)
    return lost


if __name__ == "__main__":
    sources = load_all()
    passages, vectors, model = load_index()
    lost = missing_words(sources)
    plain, dated = "contribution rates", f"contribution rates in {CURRENT_REGISTER_YEAR - 1}"
    register, other = search(plain, use_labels=True)
    _, other_unlabelled = search(plain, use_labels=False)
    register_dated, other_dated = search(dated, use_labels=True)
    results = [
        check("the index matches the website as it is now",
              [p for s in sources for p in split(s)] == passages and len(vectors) == len(passages)),
        check("every word of every web page is in the index", not lost),
        check("no two sources share an ID", len({s["id"] for s in sources}) == len(sources)),
        check("only the current register appears under RULES",
              all(r["register_year"] == CURRENT_REGISTER_YEAR for r in register + register_dated)),
        check("outdated material is held back from a question with no year",
              not any(r["outdated"] for r in other)),
        check("last year's material can appear for a question about last year",
              any(r["outdated"] == CURRENT_REGISTER_YEAR - 1 for r in other_dated)),
        check("with labels off, no result carries a label",
              not any("labels" in r for r in other_unlabelled)),
    ]
    if lost:
        print(lost)
    raise SystemExit(0 if all(results) else 1)
