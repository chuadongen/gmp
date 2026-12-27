// Menu on small screens, and a plain answer when someone presses the sign-in button.
const menu = document.querySelector(".menu");
const nav = document.querySelector(".site-nav");
menu.hidden = false;
document.documentElement.classList.add("js");
menu.addEventListener("click", () => {
  const open = menu.getAttribute("aria-expanded") !== "true";
  menu.setAttribute("aria-expanded", open);
  nav.classList.toggle("open", open);
});

document.querySelector(".signin").addEventListener("click", () => {
  let box = document.querySelector("dialog");
  if (!box) {
    box = document.createElement("dialog");
    box.setAttribute("aria-label", "Sign in");
    box.innerHTML = '<p>There is nothing to sign in to. This is a fictional website, so no accounts exist.</p>' +
      '<form method="dialog"><button>Close</button></form>';
    document.body.append(box);
  }
  box.showModal();
});
