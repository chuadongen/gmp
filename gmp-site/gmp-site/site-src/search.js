// Reads the site's own pages and lists the ones that contain every word searched for.
const query = (new URLSearchParams(location.search).get("q") || "").trim();
const statusLine = document.getElementById("search-status");
const results = document.getElementById("search-results");

async function pageText(page) {
  const response = await fetch(page.url);
  if (!response.ok) throw new Error(page.url);
  const doc = new DOMParser().parseFromString(await response.text(), "text/html");
  const body = doc.querySelector("article") || doc.querySelector("main");
  body.querySelectorAll(".tabs, .page-tools").forEach((el) => el.remove());
  return [...body.querySelectorAll("h2, h3, p:not(.date, li p), li, tr")]
    .map((el) => (el.matches("tr") ? [...el.cells].map((c) => c.textContent).join(" ") : el.textContent))
    .join(" ").replace(/\s+/g, " ");
}

async function run() {
  document.querySelector(".search input").value = query;
  const pages = JSON.parse(document.getElementById("search-pages").textContent);
  const words = query.toLowerCase().split(/\s+/);
  statusLine.textContent = "Searching…";
  const texts = await Promise.all(pages.map(pageText));
  const found = pages
    .map((page, i) => ({ ...page, text: texts[i] }))
    .filter((p) => words.every((w) => (p.title + " " + p.text).toLowerCase().includes(w)))
    .map((p) => ({ ...p, score: words.filter((w) => p.title.toLowerCase().includes(w)).length }))
    .sort((a, b) => b.score - a.score);

  statusLine.textContent = found.length
    ? `${found.length} ${found.length === 1 ? "page" : "pages"} for “${query}”`
    : `No pages for “${query}”. Try fewer or different words.`;
  for (const page of found) {
    const at = Math.max(0, page.text.toLowerCase().indexOf(words[0]));
    const start = at < 60 ? 0 : page.text.indexOf(" ", at - 60) + 1;
    const item = document.createElement("li");
    const link = document.createElement("a");
    link.href = page.url;
    link.textContent = page.title;
    const note = document.createElement("span");
    note.className = "note";
    note.textContent = page.section;
    const snippet = document.createElement("p");
    snippet.textContent = (start ? "… " : "") + page.text.slice(start, start + 180).replace(/\s\S*$/, "") + " …";
    item.append(link, note, snippet);
    results.append(item);
  }
}

if (query) run().catch(() => {
  statusLine.textContent = "Search works only when the site is opened through a web server. The README shows how to start one.";
});
