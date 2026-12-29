"""Everything you might want to tune, in one place."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
SITE = HERE.parent / "dist"      # the ONLY folder the chatbot reads
INDEX = HERE / "index"           # made by build_index.py

# May the chatbot use each page's status and date labels?
# True:  labels are shown, and outdated pages are held back.
# False: labels are ignored, so an outdated web page looks like any other.
# No rebuild is needed after changing this.
USE_PAGE_LABELS = True

# The edition of the Policy Rules Register that decides on rules and figures.
CURRENT_REGISTER_YEAR = 2026

# How many passages to bring back for each question.
REGISTER_RESULTS = 3             # from the current register
OTHER_RESULTS = 5                # from web pages, FAQs and other documents

# Passages longer than this many words are split. Rebuild after changing it.
MAX_WORDS = 220

# The model that turns text into numbers. It runs on this computer, no key needed.
# Rebuild after changing it.
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "

# ---------------------------------------------------------------- answer step

# The Claude model that writes the answers. Every question costs money.
# Cheaper choices: "claude-sonnet-5-6" (half the price), "claude-haiku-5-5" (a fraction).
ANSWER_MODEL = "claude-opus-5-6"

# How hard the model thinks first: "low", "medium" or "high". More costs more.
EFFORT = "medium"

# The most the model may write for one question, thinking included. A safety limit on cost.
MAX_TOKENS = 8000

# US dollars per million tokens (input, output), checked December 2026.
# Used only for the cost estimate shown after each answer.
PRICES = {
    "claude-opus-5-6": (4.00, 20.00),
    "claude-sonnet-5-6": (2.00, 10.00),
    "claude-haiku-5-5": (0.10, 0.50),
}

# Cached input costs this many times the normal price: (to fill the cache, to reuse it).
# Right for Opus 5.6 and Sonnet 5.6, checked 29 December 2026. The cache lasts 5 minutes.
CACHE_PRICES = (1.25, 0.05)

# How the chat page starts: True gives Claude all current content, with no search (version 3).
# False uses the search (version 1). The page has a menu to switch between them.
# answer.py and run_test.py always use the search.
GIVE_EVERYTHING = True

# What the chatbot is told to do. Edit the text file to change its behaviour.
RULES = HERE / "rules.txt"

# Where the website is running, used for links.
SITE_ADDRESS = "http://localhost:8080"
