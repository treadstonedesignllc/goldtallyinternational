/* Builder for the free gold price widget: live preview and copy-ready code. */
(function () {
  "use strict";
  var f = document.getElementById("wb"); if (!f) return;
  var out = document.getElementById("wb-code"), prev = document.getElementById("wb-preview"), btn = document.getElementById("wb-copy");
  var SRC = "https://www.goldtallyinternational.com/widget/gold-price.js";
  function val(n) { return f.elements[n].value; }
  function karats() { return Array.prototype.filter.call(f.querySelectorAll("input[name=k]"), function (x) { return x.checked; }).map(function (x) { return x.value; }).join(",") || "24,22"; }
  function render() {
    var attrs = { "data-currency": val("cur"), "data-unit": val("unit"), "data-karats": karats(), "data-theme": val("theme") };
    var code = '<script src="' + SRC + '"' + Object.keys(attrs).map(function (k) { return " " + k + '="' + attrs[k] + '"'; }).join("") + " async></" + "script>";
    out.value = code;
    prev.innerHTML = "";
    var s = document.createElement("script"); s.src = "/widget/gold-price.js?v=" + Date.now();
    Object.keys(attrs).forEach(function (k) { s.setAttribute(k, attrs[k]); });
    prev.appendChild(s);
  }
  f.addEventListener("change", render);
  f.addEventListener("submit", function (e) { e.preventDefault(); });
  btn.addEventListener("click", function () {
    out.select();
    (navigator.clipboard ? navigator.clipboard.writeText(out.value) : Promise.reject()).catch(function () { document.execCommand("copy"); }).then(function () { btn.textContent = "Copied"; setTimeout(function () { btn.textContent = "Copy code"; }, 1800); });
  });
  render();
})();
