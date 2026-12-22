// Northwind Answers: search questions, answers, and comments in the browser.
// The words in the search box must all appear (upper and lower case do not matter).
(function () {
  var data = window.ANSWERS_INDEX || [];
  var list = document.getElementById("questions");
  var input = document.getElementById("q");
  var result = document.getElementById("result");
  var empty = document.getElementById("empty");
  if (!list || !input) return;

  var rows = {};
  Array.prototype.forEach.call(list.children, function (li) { rows[li.getAttribute("data-id")] = li; });
  var texts = {};
  data.forEach(function (d) { texts[d.id] = norm(d.text + " " + d.tags.join(" ")); });

  function norm(s) {
    return s.toLowerCase().replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\s+/g, " ");
  }

  function words(q) {
    // Drop quotes around words, and punctuation at the ends of words.
    return norm(q).split(" ").map(function (w) {
      return w.replace(/^["'(]+|["'),.:;]+$/g, "");
    }).filter(Boolean);
  }

  function apply(q, tag) {
    var ws = words(q);
    var shown = 0;
    data.forEach(function (d) {
      var ok = ws.every(function (w) { return texts[d.id].indexOf(w) !== -1; });
      if (tag) ok = ok && d.tags.indexOf(tag) !== -1;
      rows[d.id].hidden = !ok;
      if (ok) shown++;
    });
    var label = [];
    if (q.trim()) label.push("“" + q.trim() + "”");
    if (tag) label.push("tag: " + tag);
    result.textContent = label.length ? shown + " result" + (shown === 1 ? "" : "s") + " for " + label.join(", ") : "";
    empty.hidden = shown !== 0;
  }

  var params = new URLSearchParams(location.search);
  var tag = params.get("tag") || "";
  input.value = params.get("q") || "";
  apply(input.value, tag);

  input.addEventListener("input", function () {
    apply(input.value, tag);
    var p = new URLSearchParams();
    if (input.value) p.set("q", input.value);
    if (tag) p.set("tag", tag);
    var qs = p.toString();
    history.replaceState(null, "", qs ? "?" + qs : location.pathname);
  });
})();
