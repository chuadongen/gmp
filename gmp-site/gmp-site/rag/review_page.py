"""Turn a saved test run into one page for marking: every sentence of every answer
sits beside the exact source text it cites.

Usage: rag/.venv/Scripts/python rag/review_page.py <run folder> <questions file> [notes file]

All source text on the page is copied by this program from the passages saved in the run,
so it is word for word what the chatbot was given. For long passages it shows the lines
that share the most words with the sentence, and keeps the full passage one click away.

The optional notes file holds suggested marks and comments, written by whoever reviewed
the run: {"Q1": {"mark": "pass", "why": "...", "met": [true, false, "part"],
                 "lines": {"3:1": [0, 2]}, "flags": {"3": "..."}}}
"lines" overrides which lines of a passage are shown ("sentence:passage"). "flags" adds a
comment to a sentence. Sentences are numbered from 0.
"""
import html
import json
import re
import sys
from pathlib import Path

esc = html.escape
CITED = re.compile(r"\[(\d+(?:\s*,\s*\d+)*)\]")
COMMON = set("a an and any are as at be by can do for from have if in is it its may not of on or "
             "so that the then this to up was we will with you your".split())


def sentences(answer):
    """Split an answer into sentences, keeping each with the citation that follows it."""
    found = []
    for line in filter(None, (l.strip() for l in answer.splitlines())):
        # The first pattern keeps a list number such as "2." with the step after it.
        found += re.split(r"(?<=[.!?\]])(?<!^\d\.)\s+(?=[A-Z$\"])", line)
    return found


def key_words(text):
    return set(re.findall(r"\$?\d[\d,.]*%?|[a-z]+", CITED.sub("", text).lower())) - COMMON


def source_lines(sentence, passage, chosen=None):
    """The numbers of the lines in a passage that best match a sentence."""
    lines = passage["text"].splitlines()
    if chosen is not None:
        return chosen
    if len(lines) <= 2:
        return list(range(len(lines)))
    want = key_words(sentence)
    # A word found in only one line says more than one found in all of them.
    each = [key_words(l) for l in lines]
    score = [sum(1 / sum(w in other for other in each) for w in want & words) for words in each]
    best = max(score)
    if not best:
        return list(range(len(lines)))
    return [i for i, s in enumerate(score) if s and s >= 0.6 * best][:3]


def rows(record, note):
    """One (sentence, [(number, passage, lines)], flag) for each sentence."""
    result = []
    for i, sentence in enumerate(sentences(record["answer"])):
        numbers = sorted({int(n) for g in CITED.findall(sentence) for n in g.split(",")})
        cited = []
        for n in numbers:
            passage = record["passages"][n - 1]
            cited.append((n, passage, source_lines(
                sentence, passage, note.get("lines", {}).get(f"{i}:{n}"))))
        result.append((sentence, cited, note.get("flags", {}).get(str(i))))
    return result


def name(passage):
    return passage["title"] + (f" > {passage['heading']}" if passage["heading"] else "")


def source_html(n, passage, lines):
    text = passage["text"].splitlines()
    shown = "".join(f"<q>{esc(text[i])}</q>" for i in lines)
    whole = ("" if len(lines) == len(text) else
             f"<details><summary>Whole passage</summary><p>{esc(passage['text'])}</p></details>")
    return f"<div class=src><b>[{n}] {esc(name(passage))}</b>{shown}{whole}</div>"


def question_html(record, question, note):
    marks = note.get("met", [])
    words = {True: "Covered", False: "Missing", "part": "Partly"}
    points = "".join(
        f"<li class={'not' if met in (False, 'part') else 'met'}><b>{words.get(met, '')}</b> {esc(p)}</li>"
        for p, met in zip(question["must_say"], marks + [None] * len(question["must_say"])))
    body = "".join(
        f"<tr><td>{esc(s)}{f'<p class=flag>{esc(flag)}</p>' if flag else ''}</td><td>"
        + ("".join(source_html(*c) for c in cited) or ("" if s.endswith(":") else "<span class=none>No source cited</span>"))
        + "</td></tr>" for s, cited, flag in rows(record, note))
    found = "".join(f"<li>{esc(name(p))} <small>{esc(p['url'])}</small></li>" for p in record["passages"])
    mark = note.get("mark", "")
    label = {"pass": "Suggested: pass", "miss": "Suggested: does not pass"}.get(mark, "Not marked")
    return f"""<section id={esc(record['id'].lower())}><h2>{esc(record['id'])}. {esc(question['title'])}</h2>
<p class=ask>{esc(record['question'])}</p>
<p><span class="tag {mark}">{label}</span> {esc(note.get('why', ''))}</p>
<h3>Expected answer <small>(Chua: {esc(question['checked_by_chua'])}; harm if wrong: {esc(question['harm_if_wrong'].lower())})</small></h3>
<ul class=points>{points}</ul>
<p><small>Sources behind the expected answer: {esc(question['sources'])}</small></p>
<h3>What the chatbot said, beside the source it cited</h3>
<table class=stack><thead><tr><th>Chatbot</th><th>Exact source text</th></tr></thead><tbody>{body}</tbody></table>
<details><summary>All {len(record['passages'])} passages the search found</summary><ol>{found}</ol></details></section>"""


def page(run, questions, notes, summary):
    cells = "".join(f"<a href=#{r['id'].lower()} class={notes.get(r['id'], {}).get('mark', '')}>"
                    f"<b>{r['id']}</b><span>{esc(questions[r['id']]['title'])}</span></a>" for r in run["results"])
    sections = "".join(question_html(r, questions[r["id"]], notes.get(r["id"], {})) for r in run["results"])
    return TEMPLATE.replace("%CELLS%", cells).replace("%SECTIONS%", sections).replace("%SUMMARY%", summary)


TEMPLATE = """<!DOCTYPE html><html lang=en><head><meta charset=utf-8>
<title>GMP chatbot answer check</title>
<meta name="claude:search" content="A test report for a chatbot. Each of 15 questions shows the expected answer, then every sentence the chatbot wrote beside the exact source text it cited. A grid at the top shows suggested passes and misses.">
<meta name=viewport content="width=device-width,initial-scale=1">
<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700&display=swap">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#101418);--ink:light-dark(#101418,#eef1f4);--soft:light-dark(#f1f3f5,#1b2229);--line:light-dark(#cfd5da,#38424c);--mute:light-dark(#4c5862,#a9b4be);--key:#ffd84a}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Manrope,system-ui,sans-serif;overflow-x:clip;overflow-wrap:break-word}
header,section{max-width:1240px;margin:auto;padding:32px max(4vw,16px)}section{border-top:1px solid var(--line)}
h1{font-size:clamp(32px,5vw,46px);line-height:1.08;margin:0 0 12px}h2{font-size:26px;line-height:1.2;margin:0 0 6px}h3{font-size:17px;margin:26px 0 8px}
p{max-width:70ch;margin:0 0 12px}small{font-size:13px;color:var(--mute);font-weight:400}.ask{font-size:19px;font-weight:600}
.grid{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:4px;margin:24px 0}
.grid a{padding:12px;min-height:84px;text-decoration:none;color:var(--ink);background:var(--soft);font-size:13px;line-height:1.3}.grid b{display:block;font-size:20px}
.grid .miss,.tag.miss{background:var(--key);color:#101418}
.tag{display:inline-block;margin-right:6px;padding:2px 10px;font-weight:700;background:var(--soft)}
.points{padding:0;list-style:none;max-width:80ch}.points li{padding:7px 0;border-bottom:1px solid var(--line)}.points .not b{background:var(--key);color:#101418;padding:1px 6px}
table{width:100%;border-collapse:collapse;table-layout:fixed}th{text-align:left;border-bottom:2px solid var(--ink);padding:6px 16px 6px 0}td{vertical-align:top;padding:12px 16px 12px 0;border-bottom:1px solid var(--line)}
.src{font-size:15px;margin-bottom:10px}.src b{display:block;font-size:13px;color:var(--mute)}q{display:block;quotes:none;background:var(--soft);padding:6px 10px;margin:4px 0}
.none{color:var(--mute);font-size:14px}.flag{margin:8px 0 0;padding:6px 10px;background:var(--key);color:#101418;font-size:14px}
details p{white-space:pre-line;font-size:14px}summary{cursor:pointer;font-size:14px;padding:8px 0;color:var(--mute)}a:focus-visible,summary:focus-visible{outline:3px solid #0a5cff}
@media(max-width:600px){.grid{grid-template-columns:repeat(3,minmax(0,1fr))}.stack thead{display:none}.stack tr{display:block;padding:10px 0;border-bottom:1px solid var(--line)}.stack td{display:block;border:0;padding:4px 0}}
</style></head><body><header>%SUMMARY%<nav class=grid aria-label="Questions">%CELLS%</nav>
<p><small>Yellow means a suggested miss. Every mark here is a suggestion; Chua gives the final marks. GMP is fictional.</small></p></header>
<main>%SECTIONS%</main></body></html>"""


if __name__ == "__main__":
    folder, question_file = Path(sys.argv[1]), Path(sys.argv[2])
    run = json.loads((folder / "results.json").read_text(encoding="utf-8"))
    questions = {q["id"]: q for q in json.loads(question_file.read_text(encoding="utf-8"))["questions"]}
    notes = json.loads(Path(sys.argv[3]).read_text(encoding="utf-8")) if len(sys.argv) > 3 else {}
    out = folder / "review.html"
    out.write_text(page(run, questions, notes, notes.get("summary", "<h1>Test results</h1>")), encoding="utf-8")
    print(out)
