window.MathJax = {
  tex: {
    inlineMath: [["\\(", "\\)"]],
    displayMath: [["\\[", "\\]"]],
    processEscapes: true,
    processEnvironments: true
  },
  options: {
    ignoreHtmlClass: ".*|",
    processHtmlClass: "arithmatex"
  }
};

// Formule nel testo più larghe della colonna (succede su schermi stretti):
// le si rende scorrevoli in orizzontale invece di allargare tutta la pagina.
function markWideInlineMath() {
  document.querySelectorAll(".md-typeset mjx-container:not([display='true'])").forEach((m) => {
    m.classList.remove("mjx-wide");
    if (m.closest("mjx-assistive-mml")) return;
    const box = m.parentElement && m.parentElement.closest("p, li, td, th, dd, div");
    if (box && m.getBoundingClientRect().width > box.clientWidth) {
      m.classList.add("mjx-wide");
    }
  });
}

document$.subscribe(() => {
  MathJax.startup.output.clearCache()
  MathJax.typesetClear()
  MathJax.texReset()
  MathJax.typesetPromise().then(markWideInlineMath)
})

let wideMathTimer;
window.addEventListener("resize", () => {
  clearTimeout(wideMathTimer);
  wideMathTimer = setTimeout(markWideInlineMath, 200);
});
