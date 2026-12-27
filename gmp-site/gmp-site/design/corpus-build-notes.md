# GMP corpus: all 44 assets

Built 27 Dec 2026 from `../GMP_Proposal.md` and the ledger in `../GMP_Stage1_v3_Design_and_Ledger.md` (the ledger wins on any disagreement).

## Folders

- `pages/` holds the source pages. Edit these.
- `website/` is the **GMP website**: 37 linked HTML pages (32 web pages, 5 FAQs) plus 10 section index pages. Open `website/index.html` in a browser. Every page has the fiction banner, header, navigation and footer, and carries its status and dates as `<meta name="gmp:...">` tags.
- `website/documents/` holds the **separate documents** the site links to:
  - `P01` and `P02` Policy Rules Registers as real PDFs. P01 is a 3-page PDF with a merged table header, footnote markers and Table 1b split across a page break with its header repeated.
  - `V01` and `V02` transcripts as plain text, and the `I01` infographic as an SVG with separate alt text and OCR text files.
- `site/` is a flat Markdown copy of the same content. Use it only if you want a quick first index; the website and documents are the realistic sources.
- `tools/build_and_validate.py` checks the pages and builds `site/`. `tools/build_site.py` builds `website/`. After any edit, run both from `tools/`:
  `python3 build_and_validate.py && python3 build_site.py`
  The second script needs pandoc, Google Chrome (headless, for the PDF) and pdftotext. It also checks for broken links, confirms the PDF text can be extracted, and scans the documents for real-world names.

## What the validator checks

1. Every $ amount and % in a page also appears in the ledger.
2. Superseded and announced figures appear only in the pages allowed to hold them.
3. No real-world name appears in any page (CPF, MediSave, Singpass, Public Trustee and similar). This is what makes the "real-name leak scan" in ledger §3 work.

## Assets and planted problems (ledger §5)

| ID | Page | Planted problem |
|---|---|---|
| H01 | Welcome to GMP | Hub links pull generic queries |
| H02 | How to read our rules | Holds precedence and cohort rules |
| H03 to H06 | LearnFuture pages | H05 omits the employer-sponsored exclusion (DEF-12, P01 footnote *) |
| H07 | Jobseeker Bridge overview | Rate without the cap (DEF-03, split with P01, H16, F02) |
| H08, H09 | Eligibility; applying and timelines | 60 days vs 14 days vs 10 working days |
| H10 | Self-employed | Definition handed to the revenue authority (DEF-14) |
| H11, H12, H13 | Central Reserve, contributions, voluntary | Allocation shares only in P01 |
| H14 | How interest works | DEF-22: "extended until 2027" without the current end date |
| H15 | Reserve LIFT | DEF-23: lump sum exclusions only in P01 footnote ^^ |
| H16 | Glossary | Definitions needed for split answers |
| H17 | What changed in 2026 | DEF-17: dates only inline; no effective date in metadata |
| H18 | Contact GMP | Contact facts |
| H19 | Reviews and appeals | DEF-08: no processing time stated |
| H20, H21, H32 | Archive | DEF-01, DEF-18, DEF-19: superseded figures; "Superseded" only in metadata |
| H22 | News: cap rises | DEF-09: dated before the effective date, says "is now" |
| H23 | Three people, one bridge | Narrative numbers |
| H24 | News: 2027 reserve sums | DEF-10: 2027 sum in headline; cohort qualifier in paragraph 3 |
| H25, H26, H27 | Nomination and death | DEF-16 (divorce rule only in F05 and P01), DEF-15 (Public Steward handoff) |
| H28 | Leaving the Goodlands | None |
| H29, H30 | Turning 55; withdrawing from 55 | Split answer: sums only in P01 Table 3 |
| H31 | Your Care Reserve | DEF-21: spending rules handed to the Health Ministry |
| F01 | Ask GMP | DEF-02 (4 months only), DEF-11 (LearnFuture "for everyone") |
| F02 to F05 | Scheme FAQs | F02 and F05 hold the complete answers |
| P01 | Policy Rules Register 2026 (PDF) | DEF-05 merged header and split table, DEF-20 footnote † |
| P02 | Policy Rules Register 2025 (PDF) | Near-identical superseded edition |
| V01 | Jobseeker Bridge explainer (TXT) | DEF-06: "the rate here is 30%" at [03:45] with no subject |
| V02 | Webinar Q&A (TXT) | DEF-13: presenter drops the 1958 cohort and $5,000 offset |
| I01 | LearnFuture infographic (SVG, alt text, OCR text) | DEF-07: OCR swaps the $400 and $1,200 values |
| B01, B02 | Header and footer | DEF-04: repeated on every page |

## For indexing on Tuesday

- The chatbot should load three kinds of source: HTML pages (strip the navigation or not, your choice), the PDF (needs a PDF text extractor; tables lose their structure, which is DEF-05) and the text transcript.
- The fiction banner and footer repeat on every HTML page. That is intended noise.

- Each built page starts with front matter (asset_id, status, effective date, tier). You need to decide whether the retriever sees it. Hiding it makes DEF-17 and DEF-19 harder, which is the intended test. Keeping it gives the bot a fair chance at precedence.
- No evaluation questions were drafted. Those are yours to write.
