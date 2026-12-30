/* Mã lỗi bấm được trên các trang giáo viên (30/12/2026, cô Lan): bấm vào mã -> hộp cho biết lỗi gì, cách sửa.
   MaLoi.the(ma, chu): thẻ <a> của mã; MaLoi.ten(ten): tên lỗi có công thức $...$ (MathJax tự vẽ khi thẻ hiện ra). */
window.MaLoi = (function () {
  function e(s) { const d = document.createElement("div"); d.textContent = s == null ? "" : String(s); return d.innerHTML.replace(/"/g, "&quot;"); }
  function the(ma, chu) {
    if (!ma) return "";
    return '<a class="ml-ma" href="/gv/lop/ma-loi?ma=' + encodeURIComponent(ma) + '" data-ma="' + e(ma) + '">' + e(chu || ma) + "</a>";
  }
  function ten(t) { return '<span class="ml-toan">' + e(t) + "</span>"; }
  function ve(goc) {
    if (!window.MathJax || !MathJax.typesetPromise) return;
    const ds = [...(goc || document).querySelectorAll(".ml-toan:not([data-xong])")];
    ds.forEach(x => x.setAttribute("data-xong", "1"));
    const co = ds.filter(x => x.textContent.indexOf("$") >= 0);
    if (co.length) MathJax.typesetPromise(co).catch(function () {});
  }
  let hen = null;
  new MutationObserver(function () { clearTimeout(hen); hen = setTimeout(ve, 80); }).observe(document.documentElement, {childList: true, subtree: true});
  window.addEventListener("load", function () { let n = 0; const t = setInterval(function () { ve(); if (++n > 20) clearInterval(t); }, 500); });

  let hop = null;
  function dong() { if (hop) hop.style.display = "none"; }
  function taoHop() {
    const st = document.createElement("style");
    st.textContent = ".ml-ma{text-decoration:underline;text-underline-offset:3px;cursor:pointer;font-weight:600}.the-loi .ml-ma,th .ml-ma{color:inherit!important}" +
      ".ml-nen{position:fixed;inset:0;z-index:120;background:rgba(0,0,0,.55);display:none;align-items:center;justify-content:center;padding:16px}" +
      ".ml-hop{background:#141a33;color:#e6e9f8;border:1px solid rgba(217,184,114,.6);border-radius:14px;max-width:620px;width:100%;max-height:85vh;overflow:auto;padding:20px 22px;font-size:15px;line-height:1.6}" +
      'html[data-theme="sang-trong"] .ml-hop{background:#fff;color:#1f2937;border-color:#cfd6e4}' +
      ".ml-hop h2{font-size:1.15rem;font-weight:700;margin:4px 0 10px}.ml-hop dt{font-weight:700;margin-top:10px}.ml-hop .ml-nho{opacity:.75;font-size:13px}" +
      ".ml-hop .ml-nut{display:inline-block;margin:16px 10px 0 0;padding:6px 16px;border-radius:9999px;border:1px solid rgba(217,184,114,.7);background:transparent;color:inherit;cursor:pointer}";
    document.head.appendChild(st);
    hop = document.createElement("div"); hop.className = "ml-nen"; hop.setAttribute("role", "dialog"); hop.setAttribute("aria-modal", "true");
    document.body.appendChild(hop);
    hop.addEventListener("click", function (ev) { if (ev.target === hop || ev.target.closest("[data-dong]")) dong(); });
    document.addEventListener("keydown", function (ev) { if (ev.key === "Escape") dong(); });
  }
  async function mo(ma) {
    let d = null;
    try { const r = await fetch("/gv/lop/ma-loi/mot?ma=" + encodeURIComponent(ma)); if (r.ok) d = await r.json(); } catch (x) { d = null; }
    if (!d || !d.success) { location.href = "/gv/lop/ma-loi?ma=" + encodeURIComponent(ma); return; }
    const C = d.chu;
    hop.innerHTML = '<div class="ml-hop"><div class="ml-nho">' + e(d.ma) + (d.ten_loai ? " · " + e(d.ten_loai) : "") + "</div><h2>" + ten(d.ten) + "</h2>" +
      '<div class="ml-nho">' + ten(d.ten_don_vi) + "</div><dl><dt>" + e(C.mo_ta) + "</dt><dd>" + ten(d.mo_ta) + "</dd><dt>" + e(C.cach_sua) + "</dt><dd>" + ten(d.cach_sua) + "</dd></dl>" +
      '<button type="button" class="ml-nut" data-dong>' + e(C.dong) + '</button><a class="ml-nut" href="/gv/lop/ma-loi?ma=' + encodeURIComponent(d.ma) + '">' + e(C.ca_bang) + "</a></div>";
    hop.style.display = "flex"; ve(hop); hop.querySelector("[data-dong]").focus();
  }
  document.addEventListener("DOMContentLoaded", taoHop);
  document.addEventListener("click", function (ev) {
    const a = ev.target.closest && ev.target.closest("a.ml-ma[data-ma]");
    if (!a || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.button) return;      // Cmd/Ctrl + bấm: mở thẻ mới như liên kết thường
    ev.preventDefault(); mo(a.dataset.ma);
  });
  return {the: the, ten: ten, ve: ve, mo: mo};
})();
