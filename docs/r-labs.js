// Keep the native disclosures and file downloads usable without JavaScript.
(function () {
  "use strict";

  function enhance() {
    document.querySelectorAll(".r-lab div.sourceCode").forEach(function (block) {
      if (block.querySelector(".r-toolbar")) return;
      const code = block.querySelector("pre code");
      if (!code) return;

      const bar = document.createElement("div");
      bar.className = "r-toolbar";
      const label = document.createElement("span");
      const pkg = code.textContent.match(/^library\((\w+)\)/m);
      label.textContent = block.closest("#r-setup") ? "Package installation" :
        (pkg ? "Requires " + pkg[1] : "Base R");
      const button = document.createElement("button");
      button.type = "button";
      button.className = "r-copy";
      button.setAttribute("aria-live", "polite");
      button.textContent = "Copy code";
      let reset;
      button.addEventListener("click", async function () {
        clearTimeout(reset);
        try {
          await navigator.clipboard.writeText(code.textContent);
          button.textContent = "Copied";
          button.classList.add("is-copied");
        } catch (_) {
          const range = document.createRange();
          range.selectNodeContents(code);
          const selection = window.getSelection();
          selection.removeAllRanges();
          selection.addRange(range);
          button.textContent = "Code selected";
        }
        reset = setTimeout(function () {
          button.textContent = "Copy code";
          button.classList.remove("is-copied");
        }, 2200);
      });
      bar.append(label, button);
      block.prepend(bar);
    });
    if (location.hash === "#r-setup") {
      const setup = document.getElementById("r-setup");
      if (setup) setup.open = true;
    }
  }

  enhance();
  window.addEventListener("hashchange", enhance);
  // GitBook replaces page contents on internal navigation.
  gitbook.require(["gitbook"], function (book) {
    book.events.bind("page.change", enhance);
  });
}());
