"""Step 5, ANSWER: give Claude the passages, the rules and the question.

Usage: rag/.venv/Scripts/python rag/answer.py "your question"
       rag/.venv/Scripts/python rag/answer.py            (keeps asking)

Options:
  --preview       show exactly what would be sent, without sending it (free)
  --no-passages   ask Claude the question alone, to see what it already knows
  --no-labels     ignore the status and date labels for this run

Each question stands alone: the chatbot does not remember the one before.
"""
import re
import sys
from datetime import date

import anthropic

import settings
from search import search

NO_PASSAGES_RULES = ("Answer the question from what you already know, in a few sentences. "
                     "No documents are supplied.")


def describe(number, passage):
    """One passage as Claude sees it: number, source, labels, then the text."""
    title = passage["title"] + (f" > {passage['heading']}" if passage["heading"] else "")
    facts = [passage["kind"]] + [f"{k}: {v}" for k, v in passage.get("labels", {}).items()]
    if passage["outdated"]:
        facts.append(f"OUTDATED, applies to {passage['outdated']} only")
    return f"[{number}] {title}\n({' | '.join(facts)})\n{passage['text']}"


def build_request(question, use_labels=None, use_passages=True):
    """Return (rules, message, passages). This is everything Claude is told."""
    if not use_passages:
        return NO_PASSAGES_RULES, question, []
    return compose(question, *search(question, use_labels))


def compose(question, register, other):
    """Put the passages, the rules and the question together."""
    passages = register + other
    blocks = [describe(n, p) for n, p in enumerate(passages, 1)]
    message = "\n\n".join(
        [f"Today's date: {date.today():%d %B %Y}", "=== RULES ==="] + blocks[:len(register)]
        + ["=== EXPLANATIONS ==="] + blocks[len(register):]
        + ["=== QUESTION FROM THE MEMBER ===", question])
    rules = settings.RULES.read_text(encoding="utf-8").replace("{site}", settings.SITE_ADDRESS)
    return rules, message, passages


def send(client, rules, message):
    extra = {}
    if not settings.ANSWER_MODEL.startswith("claude-haiku"):
        # If a safety filter stops the model by mistake, let another Claude model answer.
        extra = {"betas": ["server-side-fallback-2026-07-01"], "fallbacks": "default"}
    return client.beta.messages.create(
        model=settings.ANSWER_MODEL,
        max_tokens=settings.MAX_TOKENS,
        thinking={"type": "adaptive"},
        output_config={"effort": settings.EFFORT},
        system=rules,
        messages=[{"role": "user", "content": message}],
        **extra,
    )


def read_reply(reply):
    text = "".join(block.text for block in reply.content if block.type == "text").strip()
    if reply.stop_reason == "refusal":
        return "(Claude declined to answer this question.)"
    if reply.stop_reason == "max_tokens":
        return text + "\n(Cut off: the answer reached MAX_TOKENS in settings.py.)"
    return text


def cited_sources(text, passages):
    """The sources for the [numbers] in the answer. Our code looks them up, so a
    link is always a real page. A number with no passage behind it is reported."""
    lines = []
    for n in sorted({int(n) for group in re.findall(r"\[([\d,\s]+)\]", text)
                     for n in re.findall(r"\d+", group)}):
        if 1 <= n <= len(passages):
            p = passages[n - 1]
            heading = f" > {p['heading']}" if p["heading"] else ""
            lines.append(f"[{n}] {p['title']}{heading}\n    {settings.SITE_ADDRESS}/{p['url']}")
        else:
            lines.append(f"[{n}] WARNING: there is no passage with this number")
    return lines


def cost(usage):
    price = settings.PRICES.get(settings.ANSWER_MODEL)
    tokens = f"{usage.input_tokens:,} tokens in, {usage.output_tokens:,} out"
    if not price:
        return tokens
    wrote, read = usage.cache_creation_input_tokens or 0, usage.cache_read_input_tokens or 0
    to_write, to_read = settings.CACHE_PRICES
    dollars = ((usage.input_tokens + wrote * to_write + read * to_read) * price[0]
               + usage.output_tokens * price[1]) / 1_000_000
    note = (f", plus {read:,} reused from the cache" if read else
            f", plus {wrote:,} to fill the cache" if wrote else "")
    return f"about US${dollars:.4f} ({tokens}{note})"


def explain_error(error):
    """Turn the common problems into something you can act on."""
    if isinstance(error, TypeError) and "authentication method" in str(error):
        return "You are not signed in to the Claude API. Run: ant auth login"
    if isinstance(error, anthropic.AuthenticationError):
        return "The Claude API did not accept your sign-in. Run: ant auth login"
    if isinstance(error, anthropic.RateLimitError):
        return "Too many requests. Wait a minute and try again."
    if isinstance(error, anthropic.APIStatusError):   # includes having no credit left
        return f"The Claude API returned an error: {error.message}"
    if isinstance(error, anthropic.APIConnectionError):
        return "Could not reach the Claude API. Check your internet connection."
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    known = {"--preview", "--no-passages", "--no-labels"}
    options = {a for a in sys.argv[1:] if a.startswith("--")}
    if options - known:
        raise SystemExit(f"Unknown option: {', '.join(options - known)}")
    words = [a for a in sys.argv[1:] if a not in known]
    use_labels = False if "--no-labels" in options else None

    def ask(question):
        rules, message, passages = build_request(question, use_labels, "--no-passages" not in options)
        if "--preview" in options:
            print(f"\n##### THE RULES #####\n\n{rules}\n\n##### THE MESSAGE #####\n\n{message}")
            return
        try:
            # Finds your `ant auth login` sign-in, or an ANTHROPIC_API_KEY, by itself.
            reply = send(anthropic.Anthropic(), rules, message)
        except (TypeError, anthropic.APIError) as error:
            problem = explain_error(error)
            if not problem:
                raise
            print("\n" + problem)
            return
        text = read_reply(reply)
        print("\n" + text)
        if passages:
            print("\nSources used:")
            print("\n".join(cited_sources(text, passages)) or "none")
        print(f"\nCost: {cost(reply.usage)}")

    if words:
        return ask(" ".join(words))
    while question := input("\nQuestion (Enter to stop): ").strip():
        ask(question)


if __name__ == "__main__":
    main()
