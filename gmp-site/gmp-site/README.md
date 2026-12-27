# GMP (Government Money Place): fictional agency website

Fictional website and documents for a private RAG learning project. GMP and the Goodlands do not exist. Retirement savings numbers deliberately mirror real 2026 figures; names and wording are original. Nothing here is financial advice.

## Folders

| Folder | What it is | Indexed by the chatbot? |
|---|---|---|
| `content/` | Page text by site section, with front matter | Yes, through the built site |
| `public/documents/` | PDFs, transcripts, infographic files | Yes |
| `site-src/` | Styles, scripts and artwork for the site | No |
| `dist/` | The built website, made by `tools/build.py` and not kept in Git | **Yes, this is the folder to crawl** |
| `reference-build/` | Earlier plain HTML build, for reference | No |
| `design/` | Proposal, ledger (answer key), planted-defect notes | **Never** |
| `tools/` | Site builder and checks | No |

Start with `CLAUDE.md` for the website build brief.

## Build and view the site

Needs Python 3.8 or later and nothing else. Run these from this folder:

```
python tools/build.py
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Then open http://localhost:8080. After any change, rebuild and run both checks:

```
python tools/check_site.py
python -X utf8 tools/validate.py
```

`check_site.py` confirms the built pages match `content/` word for word, that every link works and that nothing from `design/` is in the site.

## For the chatbot later

- Crawl `dist/` only. Never point it at the repository root, because `design/` holds the answer key.
- Take page text from `<main>`. The banner, menus, page lists and footer sit outside it.
- Page details (asset ID, status, dates, tier) are in the `gmp:` meta tags.
- Four long pages (H15, H29, H36, H40) use tabs. All tab text is in the HTML, one `<section class="panel">` per tab, so a crawler needs no browser. They also carry notices, related articles and a feedback row, as real sites do.
- `services/` holds placeholder pages (`gmp:type` is `Placeholder`) for sign-in, calculators and other agencies. They are where the bot should send people, not a source of rules.
- Skip `search.html`. It is marked `noindex`.
