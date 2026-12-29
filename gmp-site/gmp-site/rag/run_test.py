"""Ask the chatbot every test question once and save everything that happened.

Usage: rag/.venv/Scripts/python rag/run_test.py <questions file>
       Add --preview to do everything except contact Claude (free).

The questions file holds {"questions": [{"id": "Q1", "question": "...", ...}]}.
Only "id" and "question" are used here. Expected answers in the file never reach the
chatbot: they are for the person marking the results.

Results go into a new folder, rag/tests/run-<date and time>/. For each question they
hold the passages found, the full message sent, the answer and the cost, so a wrong
answer can be traced to the search (the right passage is missing) or to the
answer step (the passage was there but was misused).
"""
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

import anthropic

import settings
from answer import build_request, cited_sources, explain_error, read_reply, send

AT_ONCE = 3     # how many questions are with Claude at the same time


@dataclass
class Job:
    id: str
    question: str


def prepare(job):
    rules, message, passages = build_request(job.question)
    return {"id": job.id, "question": job.question, "rules": rules,
            "message": message, "passages": passages}


def ask(client, record):
    """Each question is a conversation of its own."""
    try:
        reply = send(client, record["rules"], record["message"])
    except (TypeError, anthropic.APIError) as error:
        return {**record, "error": explain_error(error) or str(error)}
    text = read_reply(reply)
    price = settings.PRICES.get(settings.ANSWER_MODEL, (0, 0))
    return {
        **record, "answer": text, "sources": cited_sources(text, record["passages"]),
        "stop_reason": reply.stop_reason, "answered_by": reply.model,
        "tokens_in": reply.usage.input_tokens, "tokens_out": reply.usage.output_tokens,
        "dollars": (reply.usage.input_tokens * price[0] + reply.usage.output_tokens * price[1]) / 1e6,
    }


def run(jobs, client, folder):
    # Search first, one at a time. Then only the waiting for Claude overlaps.
    records = [prepare(job) for job in jobs]
    if client:
        with ThreadPoolExecutor(AT_ONCE) as pool:
            records = list(pool.map(lambda r: ask(client, r), records))
    folder.mkdir(parents=True)
    result = {
        "run_at": datetime.now().isoformat(timespec="seconds"),
        "settings": {k: getattr(settings, k) for k in (
            "ANSWER_MODEL", "EFFORT", "MAX_TOKENS", "USE_PAGE_LABELS", "CURRENT_REGISTER_YEAR",
            "REGISTER_RESULTS", "OTHER_RESULTS", "MAX_WORDS", "EMBEDDING_MODEL")},
        "rules": settings.RULES.read_text(encoding="utf-8"),
        "results": records,
    }
    (folder / "results.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return records


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    preview = "--preview" in sys.argv
    path = Path([a for a in sys.argv[1:] if not a.startswith("--")][0])
    jobs = [Job(q["id"], q["question"]) 
            for q in json.loads(path.read_text(encoding="utf-8"))["questions"]]
    name = ("preview-" if preview else "run-") + f"{datetime.now():%Y-%m-%d-%H%M%S}"
    folder = settings.HERE / "tests" / name
    records = run(jobs, None if preview else anthropic.Anthropic(), folder)
    for r in records:
        print(f"{r['id']:>4}  {r.get('error') or r.get('stop_reason') or 'not sent'}")
    print(f"Total: US${sum(r.get('dollars', 0) for r in records):.3f}\nSaved in {folder}")


if __name__ == "__main__":
    main()
