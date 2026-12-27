// Menu on small screens, and tabs on long pages.
const menu = document.querySelector(".menu");
const nav = document.querySelector(".site-nav");
menu.hidden = false;
document.documentElement.classList.add("js");
menu.addEventListener("click", () => {
  const open = menu.getAttribute("aria-expanded") !== "true";
  menu.setAttribute("aria-expanded", open);
  nav.classList.toggle("open", open);
});

// Without this script a long page shows every section, with links to jump to them.
const tabRow = document.querySelector(".tab-row");
if (tabRow) {
  const tabs = [...tabRow.children];
  const panels = tabs.map((tab) => document.getElementById(tab.hash.slice(1)));
  const show = (index) => tabs.forEach((tab, i) => {
    const on = i === index;
    tab.setAttribute("aria-selected", on);
    tab.tabIndex = on ? 0 : -1;
    // "until-found" keeps hidden text reachable by the browser's own find-in-page.
    if (on) panels[i].removeAttribute("hidden");
    else panels[i].setAttribute("hidden", "until-found");
  });
  const showHash = () => {
    const target = location.hash && document.getElementById(location.hash.slice(1));
    const index = panels.findIndex((panel) => target && panel.contains(target));
    if (index >= 0) show(index);
    return index >= 0;
  };

  tabRow.setAttribute("role", "tablist");
  tabs.forEach((tab, i) => {
    tab.id = "tab-" + panels[i].id;
    tab.setAttribute("role", "tab");
    tab.setAttribute("aria-controls", panels[i].id);
    panels[i].setAttribute("role", "tabpanel");
    panels[i].setAttribute("aria-labelledby", tab.id);
    panels[i].addEventListener("beforematch", () => show(i));
    tab.addEventListener("click", (event) => {
      event.preventDefault();
      history.replaceState(null, "", tab.hash);
      show(i);
    });
  });
  tabRow.addEventListener("keydown", (event) => {
    const now = tabs.indexOf(document.activeElement);
    const next = { ArrowRight: now + 1, ArrowLeft: now - 1, Home: 0, End: tabs.length - 1 }[event.key];
    if (event.key === " ") {
      event.preventDefault();
      tabs[now].click();
    } else if (next !== undefined) {
      event.preventDefault();
      const tab = tabs[(next + tabs.length) % tabs.length];
      tab.focus();
      tab.click();
    }
  });
  window.addEventListener("hashchange", showHash);
  if (!showHash()) show(0);
}
