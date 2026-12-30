/* Nút chuyển giao diện: "Vũ trụ" (mặc định) <-> "Sang trọng" (nền sáng ngà, điểm nhấn vàng đồng). 11/12/2026
   Cách làm: mọi luật tối trong giao_dien.css gắn theo các lớp trang-vu-tru / chat-vu-tru / bai-vu-tru / hd-vu-tru / gv-vu-tru.
   Chọn "Sang trọng" thì gỡ các lớp đó (nhớ lại ở data-vt-lop) và ẩn nền sao; chọn lại "Vũ trụ" thì trả lớp về.
   Không tải lại trang nên không mất bài đang làm. Lựa chọn lưu trong localStorage của trình duyệt (mỗi người tự chọn). */
(function () {
    "use strict";
    var KHOA = "chv-chu-de", LOP = ["trang-vu-tru", "chat-vu-tru", "bai-vu-tru", "hd-vu-tru", "gv-vu-tru"];
    var root = document.documentElement;
    function doc() { try { return localStorage.getItem(KHOA) === "sang-trong" ? "sang-trong" : "vu-tru"; } catch (e) { return "vu-tru"; } }
    function ghi(v) { try { localStorage.setItem(KHOA, v); } catch (e) {} }
    function ap(v) {
        root.setAttribute("data-theme", v);
        LOP.forEach(function (c) {
            if (v === "sang-trong") {
                document.querySelectorAll("." + c).forEach(function (e) { e.setAttribute("data-vt-lop", c); e.classList.remove(c); });
            } else {
                document.querySelectorAll('[data-vt-lop="' + c + '"]').forEach(function (e) { e.classList.add(c); e.removeAttribute("data-vt-lop"); });
            }
        });
        if (v === "vu-tru") setTimeout(function () {       /* đánh thức nền sao/hành tinh sau khi hiện lại */
            window.dispatchEvent(new Event("resize")); document.dispatchEvent(new Event("visibilitychange"));
        }, 60);
        var n = document.getElementById("nut-chu-de");
        if (n) {
            var en = /(?:^|;\s*)lang=en/.test(document.cookie);
            n.textContent = v === "sang-trong" ? (en ? "☾ Dark theme" : "☾ Giao diện tối") : (en ? "☀ Light theme" : "☀ Giao diện sáng");
            n.title = n.textContent;
        }
    }
    function nut() {
        if (document.getElementById("nut-chu-de")) return;
        var b = document.createElement("button");
        b.type = "button"; b.id = "nut-chu-de";
        b.addEventListener("click", function () { var v = doc() === "sang-trong" ? "vu-tru" : "sang-trong"; ghi(v); ap(v); });
        var sb = document.querySelector(".app > .sidebar");
        if (sb) { b.className = "nut-chu-de-sb sidebar-link"; sb.appendChild(b); } else { b.className = "nut-chu-de-troi"; document.body.appendChild(b); }
        ap(doc());
    }
    root.setAttribute("data-theme", doc());                 /* sớm nhất có thể, trước khi vẽ trang */
    function khoiDong() { nut(); }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", khoiDong); else khoiDong();
})();
