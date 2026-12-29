# GMP chatbot

RAG stands for retrieval-augmented generation. Before a language model (LLM) answers, a
search step finds the passages that matter and hands them over, so the model answers from
GMP's own pages and not from memory.

`search.py` shows the passages found for a question. `answer.py` goes one step further and has
Claude write an answer from them.

## How it works

| Step | File | What happens |
|---|---|---|
| 1. Load | `load.py` | Reads the built website and documents in `dist/`, and nothing else. Menus and footers are dropped. Table rows are written as "Column: value" so a figure keeps its meaning. |
| 2. Split | `build_index.py` | Cuts each source into passages, one per heading or FAQ question. Each keeps its title, address and dates. |
| 3. Index | `build_index.py`, `model.py` | A small model on this computer turns each passage into 384 numbers. Passages with similar meanings get similar numbers. |
| 4. Search | `search.py` | Turns the question into numbers the same way and finds the closest passages. |
| 5. Answer | `answer.py`, `rules.txt` | Sends Claude the passages, the rules and the question, then shows the reply with its sources and rough cost. |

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

See what the search finds (free):

```
rag/.venv/Scripts/python rag/search.py
```

The number in brackets, such as `[0.62]`, is closeness in meaning. Use it to compare results
for one question. It is not a percentage or a measure of truth. Something always comes back,
even when GMP has no page on the topic, so `rules.txt` tells Claude to say "I don't know" when no
passage answers the question.

Use the chatbot as a web page (each question costs money, as below). Double-click
`Start chatbot.bat`, or run:

```
rag/.venv/Scripts/python rag/web.py
```

It opens http://localhost:8090. Close its window to stop it. Click a number in an answer to open the
original page or document with that passage highlighted. Claude has no part in filling the source
panel: `source_check.py` looks each passage up in the original file, letter for letter, and the
panel warns when one doesn't match. That proves the quote is real, not that the answer reads it correctly.
"Mark the test" steps through the latest saved test run and saves your marks in its folder, as `marks.json`.

Or get written answers in the terminal. This contacts the Claude API, and every question costs money. Sign in once first:

```
ant auth login   # or set ANTHROPIC_API_KEY, ant CLI: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart
rag/.venv/Scripts/python rag/answer.py
```

Three options help you see what is going on:

- `--preview` shows exactly what would be sent to Claude, without sending it. It is free.
- `--no-passages` asks Claude the question alone. If it gives GMP's figures without any
  passages, it already knew them, so a right answer doesn't prove that the search worked.
- `--no-labels` ignores the status and date labels.

Each question stands alone: the chatbot does not remember the one before. Questions are sent to
Anthropic, so never type real personal details.

To run a whole set of test questions and save the results, see the notes at the top of `run_test.py`.
`review_page.py` then turns a saved run into one page that puts each sentence beside the source it cites.
`compare.py` asks the same questions with more search results, and with no search at all (all current content, cached).
Its answers can be viewed in "Mark the test". The chat page starts with all current content (version 3). Its menu, or `GIVE_EVERYTHING` in
`settings.py`, switches back to the search (version 1).
The "Signed in as" menu is a pretend sign-in with ten made-up members from `members.py`. Claude is sent the
chosen member's record and `signed_in.txt`; logged out, it is sent nothing extra.
Questions and results live in `rag/tests/`, which is kept out of Git.

## The rules built in

- **The 2026 Policy Rules Register decides.** Its passages are searched and shown separately, so
  web pages can never crowd them out.
- **Web pages, FAQs, transcripts and the infographic explain.** Search does not compare them with
  the register. Claude sees both groups, and is told to follow the register and mention a mismatch.
- **Outdated material is held back** unless the question names its year (or says "last year").
  It is then marked OUTDATED.

## What to tune

What Claude is told to do is in `rules.txt`, in plain English. Everything else is in `settings.py`.

- `ANSWER_MODEL`: which Claude model writes the answers. Cheaper ones are listed beside it.
- `EFFORT`: how hard it thinks first. More effort costs more and takes longer.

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
that search follows the rules above. `rag/check_answer.py` checks the answer step with a stand-in for
Claude, so it is free. Neither tests answer quality. Write your own questions for that,
with the answer you expect, before you look at what the chatbot returns.
