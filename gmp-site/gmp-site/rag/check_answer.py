"""Checks the answer step without contacting Claude, so it is free to run.
A stand-in plays the part of the Claude API and records what it was sent.

Usage: rag/.venv/Scripts/python rag/check_answer.py
"""
import json
import tempfile
from pathlib import Path

import anthropic
import httpx2

import settings
from answer import build_request, cited_sources, cost, explain_error, read_reply, send
from check_rag import check
from run_test import Job, run

QUESTION = "contribution rates in 2025"
sent = []


def client(status=200, stop="end_turn", text="Rates changed [1]. Another fact [2, 99]."):
    def handler(request):
        sent.append(json.loads(request.content))
        if status != 200:
            return httpx2.Response(status, json={
                "type": "error", "error": {"type": "x", "message": "stand-in error"}})
        return httpx2.Response(200, json={
            "id": "msg_1", "type": "message", "role": "assistant", "model": settings.ANSWER_MODEL,
            "content": [{"type": "text", "text": text}], "stop_reason": stop, "stop_sequence": None,
            "usage": {"input_tokens": 1000, "output_tokens": 100}})
    return anthropic.Anthropic(api_key="stand-in", max_retries=0, base_url="http://stand-in.test",
                               http_client=anthropic.DefaultHttpxClient(
                                   transport=httpx2.MockTransport(handler)))


def failure(status):
    try:
        send(client(status), "rules", "message")
    except anthropic.APIError as error:
        return explain_error(error)


if __name__ == "__main__":
    rules, message, passages = build_request(QUESTION, use_labels=True)
    reply = send(client(), rules, message)
    text, body = read_reply(reply), sent[-1]
    _, unlabelled, _ = build_request(QUESTION, use_labels=False)
    bare_rules, bare_message, bare_passages = build_request(QUESTION, use_passages=False)
    sources = cited_sources(text, passages)
    with tempfile.TemporaryDirectory() as temp:
        before = len(sent)
        records = run([Job(1, QUESTION), Job(2, "postal address")], client(), Path(temp) / "run")
        saved = json.loads((Path(temp) / "run" / "results.json").read_text(encoding="utf-8"))
    results = [
        check("a test run asks each question once, on its own, and saves it all",
              len(sent) - before == 2 and all(len(b["messages"]) == 1 for b in sent[before:])
              and saved["results"] == records and all(r["answer"] and r["passages"] for r in records)),
        check("the rules, every passage and the question are sent",
              body["system"] == rules and body["messages"][0]["content"].endswith(QUESTION)
              and all(p["text"] in message for p in passages)),
        check("the model comes from settings.py", body["model"] == settings.ANSWER_MODEL),
        check("the rules have their links filled in", "{site}" not in rules),
        check("labels are sent when on, and not when off",
              "status: " in message and "status: " not in unlabelled and "effective: " not in unlabelled),
        check("outdated passages are marked as such", "OUTDATED, applies to 2025 only" in message),
        check("--no-passages sends only the question",
              bare_message == QUESTION and not bare_passages and "GMP" not in bare_rules),
        check("cited numbers become real links, and a made-up number is reported",
              len(sources) == 3 and passages[0]["url"] in sources[0] and "WARNING" in sources[2]),
        check("a refusal and a cut-off answer are both reported",
              "declined" in read_reply(send(client(stop="refusal"), rules, message))
              and "Cut off" in read_reply(send(client(stop="max_tokens"), rules, message))),
        check("a failed sign-in and other errors are explained",
              "ant auth login" in failure(401) and "Wait" in failure(429)
              and "stand-in error" in failure(400)),
        check("a cost is shown", "US$" in cost(reply.usage)),
    ]
    raise SystemExit(0 if all(results) else 1)
