"""Step 4, SEARCH: find the passages closest in meaning to a question.

Usage: rag/.venv/Scripts/python rag/search.py "your question"
       rag/.venv/Scripts/python rag/search.py            (keeps asking)
Add --no-labels to ignore the status and date labels for this run.

This shows what was found. It does not write an answer: that is the LLM's job later.
"""
import json
import re
import sys
from functools import lru_cache

import numpy as np

import settings
from model import load_model


@lru_cache(maxsize=None)
def load_index():
    if not (settings.INDEX / "vectors.npy").exists():
        raise SystemExit("There is no index yet. Run build_index.py first.")
    passages = json.loads((settings.INDEX / "passages.json").read_text(encoding="utf-8"))
    return passages, np.load(settings.INDEX / "vectors.npy"), load_model()


def past_years(question):
    """The past years a question names, such as {2025}."""
    now = settings.CURRENT_REGISTER_YEAR
    years = {int(y) for y in re.findall(r"\b20\d\d\b", question)}
    if re.search(r"\blast year\b", question, re.I):
        years.add(now - 1)
    return {y for y in years if y < now}


def outdated_year(passage, use_labels):
    """The year an outdated passage belongs to, or None if it is not known to be
    outdated. An old register says so in its title. An old web page says so only
    in its labels, so with labels off it cannot be recognised."""
    if passage["register_year"] and passage["register_year"] < settings.CURRENT_REGISTER_YEAR:
        return passage["register_year"]
    if use_labels and passage["labels"].get("status") == "Superseded":
        return int(passage["labels"]["effective"][-4:])
    return None


def search(question, use_labels=None):
    """Return (register passages, other passages), each best match first."""
    use_labels = settings.USE_PAGE_LABELS if use_labels is None else use_labels
    passages, vectors, model = load_index()
    query = model.encode(settings.QUERY_PREFIX + question, normalize_embeddings=True)
    scores = vectors @ query            # closeness in meaning; higher is closer
    years = past_years(question)

    register, other = [], []
    for i in np.argsort(-scores):
        passage = passages[i]
        old = outdated_year(passage, use_labels)
        if old and old not in years:
            continue                    # outdated, and not a question about that year
        found = {**passage, "score": float(scores[i]), "outdated": old}
        if not use_labels:
            del found["labels"]
        is_current_register = passage["register_year"] == settings.CURRENT_REGISTER_YEAR
        (register if is_current_register else other).append(found)
    return register[:settings.REGISTER_RESULTS], other[:settings.OTHER_RESULTS]


def show(title, results):
    print(f"\n=== {title} ===")
    for n, r in enumerate(results, 1):
        print(f"\n{n}. {r['title']}" + (f" > {r['heading']}" if r["heading"] else ""))
        facts = [r["kind"], r["url"]] + [f"{k}: {v}" for k, v in r.get("labels", {}).items()]
        print(f"   [{r['score']:.2f}] " + " | ".join(facts))
        if r["outdated"]:
            print(f"   OUTDATED: applies to {r['outdated']} only")
        for line in r["text"].splitlines():
            print("   " + line)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    words = [a for a in sys.argv[1:] if a != "--no-labels"]
    use_labels = False if "--no-labels" in sys.argv else None

    def ask(question):
        register, other = search(question, use_labels)
        show("RULES: the current register, which decides", register)
        show("EXPLANATIONS: web pages, FAQs and other documents", other)

    if words:
        return ask(" ".join(words))
    while question := input("\nQuestion (Enter to stop): ").strip():
        ask(question)


if __name__ == "__main__":
    main()
