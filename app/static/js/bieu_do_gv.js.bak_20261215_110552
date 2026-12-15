/* Biểu đồ thanh cho khu giáo viên (Lớp -> Phân tích lớp / Phân tích học sinh). 15/12/2026, cô Lan duyệt.
   Không dùng thư viện ngoài: vẽ bằng HTML/CSS để chạy mọi nơi, đúng cả giao diện sáng lẫn tối (biến --k-*).
   BD.thanh(el, {tieu_de, ghi, muc:[{nhan, v, chu, mau}], max, vach:[{v, nhan}], chu_thich:[{mau, nhan}]})   thanh ngang
   BD.chong(el, {tieu_de, ghi, muc:[{nhan, phan:[{v, mau}]}], max, chu_thich})                               thanh ngang chồng nhóm */
(function () {
  const st = document.createElement("style");
  st.textContent = `
  .bd { margin: 10px 0 18px; padding: 12px 14px; border: 1px solid var(--k-line, #9ca3af); border-radius: 10px; background: var(--k-the, rgba(128,128,128,.07)); }
  .bd-td { font-weight: 700; color: var(--k-td, #6b4e0f); margin-bottom: 2px; }
  .bd-ghi { color: var(--k-tx, #1f2937); font-size: 13px; margin-bottom: 8px; opacity: .85; }
  .bd-luoi { display: grid; grid-template-columns: max-content minmax(160px, 1fr) max-content; gap: 5px 10px; align-items: center; }
  .bd-nh { color: var(--k-tx, #1f2937); font-size: 14px; max-width: 460px; }
  .bd-t { position: relative; height: 22px; background: rgba(128,128,128,.18); border-radius: 4px; overflow: hidden; display: flex; }
  .bd-c { height: 100%; }
  .bd-vach { position: absolute; top: 0; bottom: 0; width: 0; border-left: 2px dashed var(--k-tx, #1f2937); opacity: .6; }
  .bd-gt { color: var(--k-tx, #1f2937); font-size: 13px; font-weight: 600; white-space: nowrap; }
  .bd-seg { height: 100%; display: flex; align-items: center; justify-content: center; font-size: 12px; font-weight: 700; color: #111827; }
  .bd-tc { display: flex; flex-wrap: wrap; gap: 14px; margin-top: 8px; font-size: 13px; color: var(--k-tx, #1f2937); }
  .bd-tc i { display: inline-block; width: 12px; height: 12px; border-radius: 3px; margin-right: 5px; vertical-align: -1px; }
  .bd-vn { position: relative; height: 14px; font-size: 11px; color: var(--k-tx, #1f2937); opacity: .8; }
  .bd-vn span { position: absolute; transform: translateX(-50%); white-space: nowrap; }`;
  document.head.appendChild(st);
  const MAU = { yeu: "#e0605a", can_cung_co: "#e3a23c", vung: "#4cae74", trung: "#c9a85c", loi: "#d9566f" };
  function e(s) { const d = document.createElement("div"); d.textContent = s == null ? "" : String(s); return d.innerHTML; }
  function khung(o) {
    return '<div class="bd"><div class="bd-td">' + e(o.tieu_de) + "</div>" + (o.ghi ? '<div class="bd-ghi">' + e(o.ghi) + "</div>" : "");
  }
  function chuThich(o) {
    return o.chu_thich && o.chu_thich.length ? '<div class="bd-tc">' + o.chu_thich.map(c => '<span><i style="background:' + c.mau + '"></i>' + e(c.nhan) + "</span>").join("") + "</div>" : "";
  }
  function vach(o, max) {
    return (o.vach || []).map(v => '<div class="bd-vach" style="left:' + Math.min(100, v.v / max * 100) + '%" title="' + e(v.nhan || "") + '"></div>').join("");
  }
  const BD = { MAU };
  BD.thanh = function (el, o) {
    if (!el) return;
    const max = o.max || Math.max.apply(null, o.muc.map(m => m.v).concat([1]));
    let h = khung(o) + '<div class="bd-luoi">';
    o.muc.forEach(m => {
      const w = Math.max(0, Math.min(100, (m.v || 0) / max * 100));
      h += '<div class="bd-nh">' + e(m.nhan) + '</div><div class="bd-t">' + vach(o, max) + '<div class="bd-c" style="width:' + w + "%;background:" + (m.mau || MAU.trung) + '"></div></div><div class="bd-gt">' + e(m.chu == null ? m.v : m.chu) + "</div>";
    });
    el.innerHTML = h + "</div>" + chuThich(o) + "</div>";
  };
  BD.chong = function (el, o) {
    if (!el) return;
    const max = o.max || 1;
    let h = khung(o) + '<div class="bd-luoi">';
    o.muc.forEach(m => {
      h += '<div class="bd-nh">' + e(m.nhan) + '</div><div class="bd-t">' +
        m.phan.filter(p => p.v > 0).map(p => '<div class="bd-seg" style="width:' + (p.v / max * 100) + "%;background:" + p.mau + '">' + p.v + "</div>").join("") +
        '</div><div class="bd-gt">' + e(m.chu || "") + "</div>";
    });
    el.innerHTML = h + "</div>" + chuThich(o) + "</div>";
  };
  window.BD = BD;
})();
