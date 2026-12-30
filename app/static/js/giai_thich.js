/* Giải thích thu gọn (30/12/2026, cô Lan): trang chỉ để dòng đầu; rê chuột vào thì phần giải thích hiện trong ô nhỏ cạnh con chuột.
   Cách dùng:  <div data-gt> ...dòng đầu... <button type="button" class="gt-nut">?</button> <div class="gt-noi" hidden>...</div> </div>
   Điện thoại, máy tính bảng: chạm nút "?" để mở, chạm chỗ khác để đóng. Bàn phím: chuyển tới nút "?" thì hiện, Esc để đóng. */
(function () {
  "use strict";
  var st = document.createElement("style");
  st.textContent =
    ".gt-o{position:fixed;z-index:99999;max-width:min(380px,calc(100vw - 24px));padding:10px 14px;border-radius:12px;background:#fff;color:#1f2937;border:1px solid #d9b872;" +
    "box-shadow:0 10px 30px rgba(0,0,0,.22);font-size:14px;line-height:1.55;pointer-events:none;display:none}" +
    'html:not([data-theme="sang-trong"]) .gt-o{background:#141a33;color:#e6e9f8;border-color:rgba(217,184,114,.6)}' +
    ".gt-o ul{list-style:disc;padding-left:18px;margin:0}.gt-o li+li{margin-top:4px}" +
    ".gt-nut{flex:none;width:20px;height:20px;line-height:18px;padding:0;border-radius:9999px;border:1px solid currentColor;background:transparent;color:inherit;opacity:.55;" +
    "font-size:12px;font-weight:700;text-align:center;cursor:help;display:inline-block;margin-left:6px;vertical-align:middle}.gt-nut:hover,.gt-nut:focus-visible{opacity:1}" +
    "[data-gt]{width:fit-content;max-width:100%}[data-gt] label{cursor:pointer}";
  document.head.appendChild(st);
  var o = null, dang = null;
  function dat(x, y) {
    var w = o.offsetWidth, h = o.offsetHeight, l = x + 16, t = y + 18;
    if (l + w > innerWidth - 12) l = Math.max(12, innerWidth - w - 12);
    if (t + h > innerHeight - 12) t = y - h - 14;                      /* sát đáy màn hình: hiện phía trên con chuột */
    o.style.left = l + "px"; o.style.top = Math.max(12, t) + "px";
  }
  function mo(khoi, x, y) {
    var nd = khoi.querySelector(".gt-noi");
    if (!nd) return;
    if (!o) { o = document.createElement("div"); o.className = "gt-o"; o.id = "gt-o"; o.setAttribute("role", "tooltip"); document.body.appendChild(o); }
    if (dang !== khoi) { o.innerHTML = nd.innerHTML; dang = khoi; }
    o.style.display = "block"; dat(x, y);
  }
  function dong() { if (o) o.style.display = "none"; dang = null; }
  function canh(nut) { var r = nut.getBoundingClientRect(); return [r.left, r.bottom - 10]; }
  document.addEventListener("pointermove", function (e) {
    if (e.pointerType !== "mouse") return;
    var k = e.target.closest && e.target.closest("[data-gt]");
    if (k) mo(k, e.clientX, e.clientY); else if (dang) dong();
  });
  document.addEventListener("click", function (e) {
    var n = e.target.closest && e.target.closest(".gt-nut");
    if (!n) { if (!(e.target.closest && e.target.closest("[data-gt]"))) dong(); return; }
    e.preventDefault();
    var k = n.closest("[data-gt]"), p = canh(n);
    if (e.pointerType === "touch" && dang === k) dong(); else mo(k, p[0], p[1]);
  });
  document.addEventListener("focusin", function (e) {
    if (e.target.matches && e.target.matches(".gt-nut:focus-visible")) { var p = canh(e.target); mo(e.target.closest("[data-gt]"), p[0], p[1]); }
  });
  document.addEventListener("focusout", function (e) { if (e.target.matches && e.target.matches(".gt-nut")) dong(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape") dong(); });
  addEventListener("scroll", dong, true);
})();
