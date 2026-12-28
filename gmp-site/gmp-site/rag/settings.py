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
