# GMP chatbot: the search half

RAG stands for retrieval-augmented generation. Before a language model (LLM) answers, a
search step finds the passages that matter and hands them over, so the model answers from
GMP's own pages and not from memory.

This folder holds the search step only. It shows the passages it finds. The answer-writing
step comes later, once an LLM is chosen.

## How it works

| Step | File | What happens |
|---|---|---|
| 1. Load | `load.py` | Reads the built website and documents in `dist/`, and nothing else. Menus and footers are dropped. Table rows are written as "Column: value" so a figure keeps its meaning. |
| 2. Split | `build_index.py` | Cuts each source into passages, one per heading or FAQ question. Each keeps its title, address and dates. |
| 3. Index | `build_index.py`, `model.py` | A small model on this computer turns each passage into 384 numbers. Passages with similar meanings get similar numbers. |
| 4. Search | `search.py` | Turns the question into numbers the same way and finds the closest passages. |

## Use it

Run these from the folder that holds `CLAUDE.md`. Set up once:

```
python -m venv rag/.venv
rag/.venv/Scripts/python -m pip install -r rag/requirements.txt
```

After the website changes, rebuild it and the index:

```
python tools/build.py
rag/.venv/Scripts/python rag/build_index.py
```

Ask questions:

```
rag/.venv/Scripts/python rag/search.py
```

The number in brackets, such as `[0.62]`, is closeness in meaning. Use it to compare results
for one question. It is not a percentage or a measure of truth. Something always comes back,
even when GMP has no page on the topic, so the LLM step will need a rule for saying "I don't know".

## The rules built in

- **The 2026 Policy Rules Register decides.** Its passages are searched and shown separately, so
  web pages can never crowd them out.
- **Web pages, FAQs, transcripts and the infographic explain.** Search does not compare them with
  the register. Spotting a mismatch is a job for the LLM step, which will see both groups.
- **Outdated material is held back** unless the question names its year (or says "last year").
  It is then marked OUTDATED.

## What to tune

All of it is in `settings.py`.

- `USE_PAGE_LABELS`: whether the chatbot may use each page's status and date labels. With `False`,
  the labels disappear from results and outdated web pages are no longer held back. The 2025
  register still is, because its year is in its title. To try it for one run, add `--no-labels`
  to the search command.
- `REGISTER_RESULTS` and `OTHER_RESULTS`: how many passages come back. Too few can miss the
  answer; too many bury it.
- `MAX_WORDS`: the longest a passage may be. Rebuild the index after changing it.
- `CURRENT_REGISTER_YEAR`: change it when a new register is published.

## Check it

`rag/.venv/Scripts/python rag/check_rag.py` confirms that the index is up to date and complete, and
that the rules above hold. It does not test answer quality. Write your own questions for that,
with the answer you expect, before you look at what the search returns.
