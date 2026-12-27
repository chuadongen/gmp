# GMP website: brief for Claude Code

You are building the website for **GMP (Government Money Place)**, a fictional national savings agency of a fictional country, the Goodlands. The site is test material for a retrieval chatbot. It must look and behave like a real public agency website.

## Hard rules

1. **Do not change page wording or figures.** Everything under `content/` and `public/documents/` is fixed test material. Some pages are deliberately incomplete, outdated, inconsistent or buried in footnotes. That is intended. Do not correct, merge, reorder, summarise, add facts, or "fix" anything you think is wrong. Only change presentation (layout, styling, navigation, templates).
2. **Keep the fiction banner** on every page: "This is a fictional website made for a private learning project. GMP and the Goodlands do not exist. Nothing here is financial advice."
3. **Never add real-world names** (for example CPF, MediSave, Singpass, Singapore, Public Trustee) anywhere in the site, including templates, alt text, metadata and comments.
4. **Never read from or publish `design/`.** It holds the answer key and must not be served, linked or indexed. Treat it as out of scope for the website build.
5. **Keep page metadata.** Each content file starts with YAML front matter (asset_id, title, type, section, status, effective or published date, tier). Render it into `<meta name="gmp:FIELD" content="...">` tags. Show "Effective from DATE" (or "Published DATE") under the page title when the field exists. Do not show the status label on the page, except on section listings if you like. Pages that lack a field must stay without it.
6. **Documents stay as files.** Link PDFs and transcripts from the pages and section listings; do not convert them into HTML pages.

## Structure

- `content/<section>/<asset>.md` — one Markdown file per page. Links inside pages use asset IDs such as `(H29)`; resolve them to the right page URL. A link to `P01` goes to the PDF.
- `content/_shared/header.md` and `footer.md` — the global header (B01) and footer (B02). Show both on every HTML page, word for word.
- `public/documents/` — the Policy Rules Register PDFs, the transcripts and the infographic files.
- `reference-build/` — a plain working HTML version generated earlier. Use it as a reference for structure, not as a design target.
- `tools/validate.py` — run after changes; it checks content against the answer key and fails on real-world names.

## Navigation (organised by life moment, in this order)

| Section | Slug | Intro line |
|---|---|---|
| Starting out | starting-out | Your LearnFuture Account and how to use it. |
| My work changed | my-work-changed | Income support between jobs. |
| Building for later | building-for-later | Your Central Reserve, contributions and interest. |
| Owning a home | owning-a-home | Using your savings to buy and pay for a home. |
| Paying for healthcare | paying-for-healthcare | Hospital bills, outpatient care and national health insurance. |
| Nearing retirement | nearing-retirement | Turning 55, withdrawals and income for life. |
| Looking after your people | looking-after-your-people | Nominations and what happens when a member dies. |
| Moving on | moving-on | Leaving the Goodlands. |
| For employers | for-employers | Contributing for your employees and paying on time. |
| Rules & Numbers | rules-and-numbers | How our rules work, the Policy Rules Register, and key terms. |
| Ask GMP | ask-gmp | Common questions, contact details and appeals. |
| News | news | Announcements from GMP. |
| Archive | archive | Rules that no longer apply, kept for reference. |

H01 (`content/home/`) is the home page. Each section gets an index page listing its pages and documents.

## Page types

| Type in front matter | Render as |
|---|---|
| HTML | Standard content page |
| FAQ | Question and answer page (questions in bold, answers below) |
| Transcript | Linked document in `public/documents/`, listed on its section page |
| PDF | Linked document in `public/documents/` |
| Infographic | Image with short alt text; its OCR text file sits beside it |
| Placeholder | A plain stand-in page (in `content/services/`) for my GMP sign-in, calculators, the Employer Guide and other agencies' websites. Render it simply. **Never add forms, input fields or anything that collects details.** Not listed in the navigation; reached by links only. |

## Page elements to build

Some long pages (H15, H29, H36, H40) use these Markdown conventions. Render them as described, and keep all their text in the HTML so a crawler can read it.

| In the Markdown | Render as |
|---|---|
| A blockquote starting `> **Notice.**` at the top | A coloured notice banner above the page content |
| `On this page: A · B · C` | A row of tab labels or jump links |
| Headings `## Tab: Name` | Tabs. Every tab's content must be present in the HTML, shown or hidden with CSS or JavaScript, not loaded later |
| `### Related articles` with dated items | A "Related articles" card list |
| `## Tab: FAQs` link lists | FAQ links |
| `Was this page helpful? Yes · No` and `Share · Print` | A small feedback widget and share or print buttons. They can be non-functional and must not collect anything |

The header's "Sign in to my GMP" button links to the X01 placeholder page.

## Look and voice

- A calm, trustworthy government feel: deep green header, plain serif body text, clear tables, generous spacing.
- The header has the GMP name, a search box and a "Sign in to my GMP" button. These can be non-functional.
- Plain English, second person. Do not rewrite any content to match this; it describes the existing text.
- Accessible: real headings, table headers, alt text from front matter, good contrast.

## Output

A static site (any generator, or plain HTML) that builds into one folder, so the chatbot can crawl it later.
