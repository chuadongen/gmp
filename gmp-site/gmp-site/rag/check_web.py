"""Checks the chatbot's web page without contacting Claude, so it is free to run.

Usage: rag/.venv/Scripts/python rag/check_web.py
       rag/.venv/Scripts/python rag/check_web.py --serve   (try the page with a pretend Claude)
"""
import json
import shutil
import sys
import tempfile
import threading
import urllib.error
import urllib.request
from pathlib import Path

import check_answer
import web
from answer import build_request, compose
from compare import everything
from check_rag import check
from search import load_index
from source_check import check as check_source

QUESTION = "Can I take all my money out at 55?"
HOME = "http://localhost:8091"


def call(path, data=None, origin=HOME):
    headers = {"Content-Type": "application/json", **({"Origin": origin} if data else {})}
    body = json.dumps(data).encode() if data else None
    try:
        with urllib.request.urlopen(urllib.request.Request(HOME + path, body, headers)) as reply:
            return reply.status, reply.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as error:
        return error.code, error.read().decode()


if __name__ == "__main__":
    temp = Path(tempfile.mkdtemp())
    run = next(iter(web.saved_runs()), None)
    if run:                       # work on a copy, so that real marks are never touched
        shutil.copytree(run, temp / run.name, ignore=shutil.ignore_patterns("marks.*"))
    web.TESTS, web.HOSTS = temp, {"localhost:8091"}
    web.Page.client = staticmethod(lambda: check_answer.client(
        text="No, not all of it [1].\n\n- Up to **$5,000** [1][5].\n- Later, a monthly income [2, 6].\n\nA made-up source [99]."))
    server = web.Server(("127.0.0.1", 8091), web.Page)
    if "--serve" in sys.argv:
        load_index()
        print(f"Pretend chatbot at {HOME}", flush=True)
        server.serve_forever()
    threading.Thread(target=server.serve_forever, daemon=True).start()

    passages = load_index()[0]
    broken = {**passages[0], "text": passages[0]["text"].replace("$750", "$850")}
    first, last = [json.loads(line) for line in call("/ask", {"question": QUESTION})[1].splitlines()]
    sent = check_answer.sent[-1]
    rules, message, found = build_request(QUESTION)
    p = first["passages"][0]
    whole = json.loads(call("/ask", {"question": QUESTION, "use": "everything"})[1].splitlines()[0])
    all_sent = check_answer.sent[-1]
    all_rules, all_message, all_passages = compose(QUESTION, *everything(QUESTION))
    results = [
        check("the page opens", "GMP chatbot" in call("/")[1]),
        check("Claude is sent the same as from the command line, and nothing else",
              sent["system"] == rules and [m["content"] for m in sent["messages"]] == [message]),
        check("the page shows every passage found, word for word, and what was sent",
              [q["text"] for q in first["passages"]] == [q["text"] for q in found]
              and first["message"] == message and first["rules"] == rules and "answer" in last),
        check("with all content, every current passage is sent, numbered and cached",
              all_sent["system"] == all_rules and len(whole["passages"]) == len(all_passages) > 200
              and "".join(b["text"] for b in all_sent["messages"][0]["content"]) == all_message
              and "cache_control" in all_sent["messages"][0]["content"][0]
              and not any(q["outdated"] for q in whole["passages"])
              and all(q["exact"] and f"[{q['number']}] {q['title']}" in all_message for q in whole["passages"])),
        check("every passage in the index matches its original file",
              all(check_source(q)["exact"] for q in passages)),
        check("one changed figure is noticed", not check_source(broken)["exact"]),
        check("the original opens with the passage highlighted",
              "<mark class='found box'" in call(f"/site/{p['url']}?show={p['key']}")[1]),
        check("another website cannot ask questions",
              call("/ask", {"question": QUESTION}, "http://example.com")[0] == 403),
        check("only the built website is served",
              call("/site/../rag/rules.txt")[0] == 404 and call("/site/%2e%2e/design/ledger.md")[0] == 404),
        check("an empty question is refused", call("/ask", {"question": " "})[0] == 400),
    ]
    if run and web.QUESTIONS.exists():
        data = json.loads(call("/marking")[1])
        # One expected point is word for word the same as a GMP page, so it proves nothing.
        expected = [point for item in data["items"] for point in item["must_say"]
                    if not any(point in q["text"] for q in passages)]
        messages = [" ".join(build_request(item["question"])[:2]) for item in data["items"]]
        messages += [compose(i["question"], *everything(i["question"]))[1] for i in data["items"]]
        code, _ = call("/mark", {"run": data["run"], "id": "Q2", "mark": "fail", "note": "a note"})
        again = {i["id"]: i for i in json.loads(call("/marking")[1])["items"]}
        results += [
            check("no expected answer is in what Claude is sent",
                  not [e for e in expected for m in messages if e in m]),
            check("a mark and note are saved", code == 200 and again["Q2"]["mark"] == "fail"
                  and again["Q2"]["note"] == "a note" and again["Q1"]["mark"] == ""),
            check("a mark for an unknown question is refused",
                  call("/mark", {"run": data["run"], "id": "Q99", "mark": "pass", "note": ""})[0] == 400),
        ]
    shutil.rmtree(temp, ignore_errors=True)
    raise SystemExit(0 if all(results) else 1)
