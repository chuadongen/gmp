"""Steps 2 and 3, SPLIT and INDEX.

Usage: rag/.venv/Scripts/python rag/build_index.py
Run it again whenever the website changes.
"""
import json

import numpy as np

from load import load_all
from model import load_model
from settings import INDEX, MAX_WORDS


def split(source):
    """One passage per section. Long sections are cut between paragraphs."""
    passages = []
    for heading, paragraphs in source["sections"]:
        block = []
        for paragraph in paragraphs + [None]:   # None marks the end
            words = sum(len(p.split()) for p in block)
            if block and (paragraph is None or words + len(paragraph.split()) > MAX_WORDS):
                passages.append({
                    **{k: v for k, v in source.items() if k != "sections"},
                    "heading": heading, "text": "\n".join(block),
                })
                block = []
            if paragraph:
                block.append(paragraph)
    return passages


def text_to_embed(passage):
    """The title and heading go in too: 'up to $5,000' means little without them."""
    return "\n".join(filter(None, [passage["title"], passage["heading"], passage["text"]]))


def main():
    sources = load_all()
    passages = [p for source in sources for p in split(source)]
    model = load_model()
    vectors = model.encode([text_to_embed(p) for p in passages], normalize_embeddings=True)
    INDEX.mkdir(exist_ok=True)
    (INDEX / "passages.json").write_text(
        json.dumps(passages, ensure_ascii=False, indent=1), encoding="utf-8")
    np.save(INDEX / "vectors.npy", vectors)
    print(f"Indexed {len(passages)} passages from {len(sources)} sources.")


if __name__ == "__main__":
    main()
