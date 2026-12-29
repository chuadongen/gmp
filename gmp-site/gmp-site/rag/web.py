"""The chatbot as a web page, for testing: chat on the left, sources on the right.

Usage: rag/.venv/Scripts/python rag/web.py    (or double-click "Start chatbot.bat")
Then open http://localhost:8090. Ctrl+C, or closing the window, stops it.

It answers from all of GMP's current content (version 3) or from the search, as answer.py
does (version 1). A menu on the page switches between them. Another menu is a pretend sign-in:
it adds the record of one made-up member (see members.py). Everything in the source panel is
put there by this program, not by Claude: the passages come from the index, and each is
checked against, and highlighted in, the original file (see source_check.py).

Only this computer can open the page. Each question costs money, as in answer.py.
"""
import hashlib
import json
import mimetypes
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

import anthropic

import settings
from answer import build_request, compose, cost, explain_error, read_reply, send
from compare import SPLIT, cached, everything
from members import MEMBERS, find, for_claude, record
from search import load_index
from source_check import check, highlighted

PORT = 8090
HOSTS = {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}
MARKS = {"", "pass", "fail", "expected answer is wrong"}

# The test questions and expected answers. Only the marking tab reads this file.
# What Claude is sent is made in ask() from the typed question alone.
QUESTIONS = settings.HERE.parents[2] / "gmp_test_questions.json"
TESTS = settings.HERE / "tests"

shown = {}                      # every passage the page has shown, by its key
saving = threading.Lock()
search_lock = threading.Lock()  # one search at a time


def for_page(passages):
    """The passages as the page needs them, each checked against its original."""
    result = []
    for n, p in enumerate(passages, 1):
        key = hashlib.sha1(f"{p['url']}|{p['heading']}|{p['text']}".encode()).hexdigest()[:16]
        shown[key] = p
        result.append({**{k: p.get(k) for k in ("title", "heading", "kind", "url", "text", "outdated")},
                       "labels": p.get("labels", {}), "number": n, "key": key,
                       "register": p["register_year"] == settings.CURRENT_REGISTER_YEAR, **check(p)})
    return result


def ask(question, client, use_everything, member=None):
    """Yield the passages as soon as they are ready, then the answer."""
    if use_everything:
        rules, message, passages = compose(question, *everything(question))
        content = cached(message)        # the member's record is added after the cached part
    else:
        with search_lock:
            rules, message, passages = build_request(question)
        content = message
    if member:
        # The page chose the member, never Claude, and this one record is all that is added.
        before, after = message.split(SPLIT, 1)
        extra = for_claude(member) + "\n\n" + SPLIT + after
        message = before + extra
        content = [content[0], {"type": "text", "text": extra}] if use_everything else message
    yield {"passages": for_page(passages), "rules": rules, "message": message,
           "member": member["name"] if member else "", "record": record(member) if member else []}
    try:
        reply = send(client(), rules, content)
    except (TypeError, anthropic.APIError) as error:
        problem = explain_error(error)
        if not problem:
            raise
        yield {"error": problem}
        return
    yield {"answer": read_reply(reply), "cost": cost(reply.usage)}


# ------------------------------------------------------------- marking a test run

def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def saved_runs():
    """The newest ordinary test run first, then any versions made by compare.py."""
    folders = [p.parent for p in sorted(TESTS.glob("run-*/results.json"))]
    ordinary = [f for f in folders if "-v" not in f.name]
    return ordinary[::-1] + [f for f in folders if "-v" in f.name]


def marking(name=""):
    """A saved test run beside its expected answers. Costs nothing."""
    runs = saved_runs()
    if not runs or not QUESTIONS.exists():
        return {"items": []}
    run = next((r for r in runs if r.name == name), runs[0])
    labels = [{"run": r.name, "label": read_json(r / "results.json", {}).get("label")
               or "Version 1: search, 3 register sections"
               + ("" if r == runs[0] else f" ({r.name[4:]})")} for r in runs]
    questions = {q["id"]: q for q in read_json(QUESTIONS, {})["questions"]}
    notes, marks = read_json(run / "notes.json", {}), read_json(run / "marks.json", {})
    items = []
    for r in read_json(run / "results.json", {})["results"]:
        q, note = questions[r["id"]], notes.get(r["id"], {})
        items.append({
            "id": r["id"], "question": r["question"], "answer": r["answer"],
            "passages": for_page(r["passages"]), "title": q["title"], "must_say": q["must_say"],
            "harm": q["harm_if_wrong"], "checked": q["checked_by_chua"], "sources": q["sources"],
            "suggested": note.get("mark", ""), "why": note.get("why", ""), "met": note.get("met", []),
            **marks.get(r["id"], {"mark": "", "note": ""}),
        })
    # First the answers that seem to disagree with the expected ones, most harmful first.
    harm = ["High", "Medium", "Low"]
    items.sort(key=lambda i: (i["suggested"] == "pass",
                              harm.index(i["harm"]) if i["harm"] in harm else len(harm)))
    return {"run": run.name, "runs": labels, "items": items}


def save_mark(data):
    run = TESTS / Path(str(data["run"])).name
    ids = {r["id"] for r in read_json(run / "results.json", {"results": []})["results"]}
    if data["id"] not in ids or data["mark"] not in MARKS:
        raise ValueError("unknown question or mark")
    with saving:
        marks = read_json(run / "marks.json", {})
        marks[data["id"]] = {"mark": data["mark"], "note": str(data["note"])[:5000]}
        temporary = run / "marks.tmp"
        temporary.write_text(json.dumps(marks, ensure_ascii=False, indent=1), encoding="utf-8")
        temporary.replace(run / "marks.json")


# -------------------------------------------------------------------- the server

class Page(BaseHTTPRequestHandler):
    client = staticmethod(anthropic.Anthropic)   # finds your sign-in by itself

    def reply(self, body, kind="application/json", status=200):
        if not isinstance(body, bytes):
            body = (body if isinstance(body, str) else json.dumps(body)).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", kind if kind.startswith("image") else f"{kind}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def allowed(self):
        """Refuse other websites, which could otherwise spend your credit."""
        origin = self.headers.get("Origin")
        good = self.headers.get("Host") in HOSTS and (
            origin is None and self.command == "GET" or origin and urlsplit(origin).netloc in HOSTS)
        if not good:
            self.reply({"error": "Not allowed"}, status=403)
        return good

    def do_GET(self):
        if not self.allowed():
            return
        path = unquote(urlsplit(self.path).path)
        if path == "/":
            self.reply((settings.HERE / "web.html").read_text(encoding="utf-8").replace(
                "%START%", "everything" if settings.GIVE_EVERYTHING else "search"), "text/html")
        elif path == "/members":
            self.reply([{**{k: m[k] for k in ("id", "name", "about", "ask")}, "record": record(m)} for m in MEMBERS])
        elif path == "/marking":
            self.reply(marking(urlsplit(self.path).query.removeprefix("run=")))
        elif path.startswith("/site/"):
            self.site(path[len("/site/"):])
        else:
            self.reply({"error": "Not found"}, status=404)

    def site(self, name):
        """A file of the GMP website. With ?show=, a passage is highlighted in it."""
        passage = shown.get(urlsplit(self.path).query.removeprefix("show="))
        if passage and passage["url"] == name:
            return self.reply(highlighted(passage), "text/html")
        path = (settings.SITE / name).resolve()
        if not path.is_relative_to(settings.SITE.resolve()) or not path.is_file():
            return self.reply({"error": "Not found"}, status=404)
        self.reply(path.read_bytes(), mimetypes.guess_type(path.name)[0] or "application/octet-stream")

    def do_POST(self):
        if not self.allowed():
            return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            if self.path == "/mark":
                save_mark(data)
                return self.reply({"saved": True})
            question = data["question"].strip() if self.path == "/ask" else ""
            if not question or len(question) > 2000:
                raise ValueError("no question, or one longer than 2,000 characters")
            member = find(data["member"]) if data.get("member") else None
            if data.get("member") and not member:
                raise ValueError("unknown member")
        except (ValueError, KeyError, AttributeError, TypeError) as error:
            return self.reply({"error": f"Could not read that: {error}"}, status=400)
        # One line of JSON for the passages, then one for the answer.
        self.send_response(200)
        self.send_header("Content-Type", "application/x-ndjson; charset=utf-8")
        self.end_headers()
        for part in ask(question, self.client, data.get("use") == "everything", member):
            self.wfile.write(json.dumps(part).encode("utf-8") + b"\n")
            self.wfile.flush()

    def log_message(self, *args):
        pass


class Server(ThreadingHTTPServer):
    allow_reuse_address = False      # so that a second copy is noticed
    daemon_threads = True


def main():
    address = f"http://localhost:{PORT}"
    try:
        server = Server(("127.0.0.1", PORT), Page)
    except OSError:
        print(f"The chatbot is already running. Opening {address}")
        webbrowser.open(address)
        return
    print("Starting. This takes a few seconds.")
    load_index()
    print(f"The chatbot is at {address}\nKeep this window open while you use it. Close it to stop.")
    if "--no-browser" not in sys.argv:
        webbrowser.open(address)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
