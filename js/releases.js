// Renders releases.json into the What's new page and fills version badges
// (elements with data-latest="ios" or data-latest="android") on any page.
(function () {
  var NAMES = { ios: "iPhone, iPad & Mac", android: "Android" };

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text) e.textContent = text;
    return e;
  }

  function formatDate(iso) {
    var d = new Date(iso + "T12:00:00Z");
    return d.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" });
  }

  fetch("releases.json", { cache: "no-cache" })
    .then(function (r) { return r.json(); })
    .then(function (data) {
      var latest = {};
      data.releases.forEach(function (r) { if (!latest[r.platform]) latest[r.platform] = r; });

      document.querySelectorAll("[data-latest]").forEach(function (node) {
        var r = latest[node.getAttribute("data-latest")];
        if (r) node.textContent = r.version;
      });

      var list = document.getElementById("release-list");
      if (!list) return;
      list.textContent = "";
      data.releases.forEach(function (r) {
        var item = el("article", "release");
        var head = el("header", "release-head");
        head.appendChild(el("span", "release-platform release-" + r.platform, NAMES[r.platform] || r.platform));
        head.appendChild(el("h2", "release-version", "Version " + r.version));
        var time = el("time", "release-date", formatDate(r.date));
        time.setAttribute("datetime", r.date);
        head.appendChild(time);
        item.appendChild(head);
        var ul = el("ul");
        r.highlights.forEach(function (h) { ul.appendChild(el("li", null, h)); });
        item.appendChild(ul);
        list.appendChild(item);
      });
    })
    .catch(function () { /* the static fallback text stays */ });
})();
