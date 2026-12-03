/* Nền "Hệ Mặt Trời chuyển động" cho trang chủ / đăng nhập (03/12/2026).
   Dùng:  <div class="vt-sky" data-vu-tru data-sun-dx="190" data-sun-top="100"></div>
   đặt làm con ĐẦU của một khối position:relative (nội dung thật để relative z-10 phía trên).
     data-sun-x   : vị trí ngang của Mặt Trời theo tỉ lệ bề ngang khối (0..1), vd .84; nếu có thì bỏ qua data-sun-dx
     data-sun-dx  : Mặt Trời lệch phải tâm khối bao nhiêu px (mặc định 0; tối đa 40% bề ngang)
     data-scale   : nhân độ to của cả hệ (mặc định 1)
     data-sun-top : khoảng cách từ mép trên khối tới Mặt Trời, px (mặc định 25% chiều cao)
   Ý tưởng: Mặt Trời đứng yên, nền (sao) trôi về phía dưới-trái nên cả hệ như đang đi lên phía trên-phải.
   Mọi chuyển động là tổng các dao động hình sin (quỹ đạo tròn + trôi đều + lắc ngang sin), nên vết hành
   tinh là sóng sin/đường xoắn. Sao chổi chạy theo conic (ellipse/parabol/hyperbol), tiêu điểm là Mặt Trời.
   Đây là MINH HOẠ, không đúng tỉ lệ thật (chu kỳ, khoảng cách, kích thước đều bị nén/phóng đại).
   data-chi-sao : chỉ vẽ sao (không hệ Mặt Trời), trôi chậm bằng CSS — dùng cho trang chat để nhẹ máy.
   Tôn trọng prefers-reduced-motion (vẽ một khung tĩnh); tạm dừng khi khối ra khỏi màn hình hoặc tab ẩn. */
(function () {
    "use strict";
    function khoiTao(sky) {
        var cv = document.createElement("canvas"), ctx = cv.getContext("2d");
        var W = 0, H = 0, k = 1, dpr = Math.min(window.devicePixelRatio || 1, 2);
        var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
        var dxAttr = parseFloat(sky.getAttribute("data-sun-dx")) || 0;
        var xFrac = parseFloat(sky.getAttribute("data-sun-x"));      /* vị trí ngang theo tỉ lệ bề ngang (0..1), ưu tiên hơn data-sun-dx */
        var topAttr = parseFloat(sky.getAttribute("data-sun-top"));
        var scaleAttr = parseFloat(sky.getAttribute("data-scale")) || 1;   /* nhân thêm vào độ to của cả hệ (mặc định 1) */
        var CL = ["#ffffff", "#f6f1e3", "#efdcab", "#bcd0ff", "#d9b872"], layers = [];

        /* --- sao nền: 3 lớp (xa chậm, gần nhanh), mỗi lớp lát 2x2 để cuộn liền mạch --- */
        function layer(n, f, zmin, zmax) {
            var box = document.createElement("div");
            box.style.cssText = "position:absolute;inset:0;will-change:transform";
            var A = document.createElement("div");
            A.style.cssText = "position:absolute;inset:0";
            for (var i = 0; i < n; i++) {
                var e = document.createElement("i"), z = zmin + Math.random() * (zmax - zmin);
                e.className = "st" + (i % 18 === 0 && f > 0.6 ? " big" : "");
                e.style.cssText = "left:" + Math.random() * 100 + "%;top:" + Math.random() * 100 + "%;width:" + z + "px;height:" + z +
                    "px;color:" + CL[Math.floor(Math.random() * CL.length)] + ";--d:" + (2.5 + Math.random() * 5) + "s;--l:-" +
                    Math.random() * 6 + "s;--g:" + (z * 4) + "px";
                A.appendChild(e);
            }
            box.appendChild(A);
            [[-100, 0], [0, -100], [-100, -100]].forEach(function (o) {
                var c = A.cloneNode(true); c.style.left = o[0] + "%"; c.style.top = o[1] + "%"; box.appendChild(c);
            });
            sky.appendChild(box);
            layers.push({ box: box, f: f });
        }
        var nhe = ((sky.clientWidth || 800) < 700 ? 0.55 : 1) * (sky.hasAttribute("data-chi-sao") ? 0.6 : 1);      /* màn hẹp: bớt sao cho nhẹ máy */
        layer(Math.round(70 * nhe), 0.3, 1, 1.6);
        layer(Math.round(55 * nhe), 0.6, 1.2, 2.2);
        layer(Math.round(30 * nhe), 1, 1.6, 2.4);
        if (sky.hasAttribute("data-chi-sao")) {
            /* Chế độ NHẸ (trang chat): chỉ sao, trôi rất chậm về dưới-trái bằng CSS (chạy trên GPU, không vẽ canvas, không JS mỗi khung hình) */
            layers.forEach(function (L, i) { L.box.style.animation = "vt-troi " + [420, 280, 190][i] + "s linear infinite"; });
            return;
        }
        cv.style.cssText = "position:absolute;inset:0;width:100%;height:100%";
        sky.appendChild(cv);

        function size() {
            W = sky.clientWidth; H = sky.clientHeight;
            k = Math.max(0.6, Math.min(1.7, Math.min(H / 440, W / 760) * 1.3 * scaleAttr));   /* hệ Mặt Trời to hơn (cô Lan 03/12) */
            cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        }
        size();
        if (window.ResizeObserver) new ResizeObserver(size).observe(sky); else addEventListener("resize", size);

        var TILT = -0.2, SQ = 0.5;
        /* nền trôi so với Mặt Trời: xuống-trái đều + lắc sin vuông góc hướng đi */
        function D(t) { var v = 34 * k / 1.4142, w = Math.sin(t * 2 * Math.PI / 26) * 34 * k / 1.4142; return [-v * t + w, v * t + w]; }
        var PL = [
            { a: 36, T: 3.2, r: 2.2, c: "#b9b4aa" }, { a: 54, T: 5, r: 3.4, c: "#e8d3a0" },
            { a: 76, T: 7.5, r: 3.8, c: "#5aa0e8", m: [[8, 1.3, 1.2]] },
            { a: 98, T: 11, r: 3, c: "#d9694a", m: [[6, 0.9, 0.8], [9, 1.5, 0.7]] },
            { a: 134, T: 20, r: 8, c: "#d9b98a", band: 1, m: [[13, 1.7, 1.4], [17, 2.8, 1.2], [22, 4.5, 1.6]] },
            { a: 172, T: 28, r: 6.5, c: "#ead9a6", ring: 1, m: [[14, 2.1, 1.3], [19, 3.5, 1.1]] },
            { a: 208, T: 40, r: 4.6, c: "#8fd8e6", m: [[9, 2.2, 1]] }, { a: 240, T: 52, r: 4.4, c: "#4a6fe0", m: [[8, 1.9, 1]] }
        ];
        PL.forEach(function (p) { p.ph = Math.random() * 6.28; p.tr = []; (p.m || []).forEach(function (m) { m.tr = []; }); });
        var SUNTR = [];
        function rot(x, y, a) { return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)]; }
        function ball(x, y, r, col, glow) {
            var g = ctx.createRadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r);
            g.addColorStop(0, "#fff"); g.addColorStop(0.35, col); g.addColorStop(1, "rgba(0,0,0,.55)");
            ctx.shadowColor = col; ctx.shadowBlur = glow || 6; ctx.fillStyle = g;
            ctx.beginPath(); ctx.arc(x, y, r, 0, 6.2832); ctx.fill(); ctx.shadowBlur = 0;
        }
        /* vết: điểm cũ có vị trí (x,y) trong hệ Mặt Trời; trên màn hình bị đẩy theo D(now)-D(ti) -> sóng sin */
        function push(tr, t, x, y, maxAge) {
            var L = tr[tr.length - 1];
            if (!L || t - L[0] >= 0.008) tr.push([t, x, y]);
            while (tr.length && t - tr[0][0] > maxAge) tr.shift();
        }
        function trail(tr, t, col, w, base, maxAge, cx, cy) {
            var n = tr.length; if (n < 3) return;
            var Dn = D(t), P = new Array(n);
            for (var i = 0; i < n; i++) { var d = D(tr[i][0]); P[i] = [cx + tr[i][1] + Dn[0] - d[0], cy + tr[i][2] + Dn[1] - d[1], t - tr[i][0]]; }
            ctx.strokeStyle = col; ctx.lineCap = "butt"; ctx.lineJoin = "round";
            var CH = 4;
            for (var s = 1; s < n; s += CH) {
                var j = Math.min(n - 1, s + CH), q = Math.max(0, 1 - P[j][2] / maxAge);
                ctx.globalAlpha = base * q * q; ctx.lineWidth = w * (0.35 + 0.65 * q);
                ctx.beginPath(); ctx.moveTo((P[s - 1][0] + P[s][0]) / 2, (P[s - 1][1] + P[s][1]) / 2);
                for (var m = s; m < j; m++) ctx.quadraticCurveTo(P[m][0], P[m][1], (P[m][0] + P[m + 1][0]) / 2, (P[m][1] + P[m + 1][1]) / 2);
                ctx.stroke();
            }
            ctx.globalAlpha = 1;
        }
        /* sao chổi: conic có tiêu điểm tại Mặt Trời; dν/dt = h·(1+e·cosν)²/p² (định luật diện tích) */
        var COM = [{ e: 0.82, p: 0.30 }, { e: 1, p: 0.2 }, { e: 1.5, p: 0.2 }, { e: 0.6, p: 0.3 }].map(function (c, i) {
            return { e: c.e, pp: c.p, nu: 0, tr: [], wait: i * 1500, col: i % 2 ? "188,208,255" : "239,220,171" };
        });
        function cinit(c) {
            var u = Math.min(W, H);
            c.p = c.pp * u * (c.e < 1 ? (1 - c.e * c.e) * 1.25 : 1.2);
            c.lim = c.e < 1 ? Math.PI : (c.e === 1 ? 2.5 : Math.acos(-1 / c.e) * 0.9);
            c.nu = c.e < 1 ? Math.random() * 6.28 - 3.14 : -c.lim;
            c.tr = []; c.rot = Math.random() * 6.28; c.fl = Math.random() < 0.5 ? 1 : -1;
        }
        COM.forEach(cinit);

        var t0 = performance.now(), last = t0, chay = true, hien = true, raf = 0;
        function frame(now) {
            raf = 0;
            var t = reduce ? 12 : (now - t0) / 1000, dt = Math.min(now - last, 50); last = now;
            ctx.clearRect(0, 0, W, H);
            var CX = isNaN(xFrac) ? W / 2 + Math.max(-W * 0.4, Math.min(W * 0.4, dxAttr)) : W * xFrac, CY = isNaN(topAttr) ? H * 0.25 : topAttr, Dn = D(t);
            layers.forEach(function (l) {
                l.box.style.transform = "translate(" + ((((Dn[0] * l.f) % W) + W) % W) + "px," + ((((Dn[1] * l.f) % H) + H) % H) + "px)";
            });
            /* vệt sáng của Mặt Trời: sóng sin kéo dài phía sau (cho thấy Mặt Trời là tâm của chuyển động) */
            if (!reduce) {
                push(SUNTR, t, 0, 0, 22);
                ctx.shadowColor = "rgba(255,190,90,.95)"; ctx.shadowBlur = 16; trail(SUNTR, t, "#f0c060", 7, 0.55, 22, CX, CY);
                ctx.shadowBlur = 6; trail(SUNTR, t, "#fff3cf", 2.4, 1, 22, CX, CY); ctx.shadowBlur = 0;
            }
            ctx.lineWidth = 1; ctx.strokeStyle = "rgba(169,177,209,.10)";
            PL.forEach(function (p) { ctx.beginPath(); ctx.ellipse(CX, CY, p.a * k, p.a * k * SQ, TILT, 0, 6.2832); ctx.stroke(); });
            var pulse = 1 + 0.05 * Math.sin(t * 2.2), sr = 15 * k * pulse, sg = ctx.createRadialGradient(CX, CY, 0, CX, CY, sr * 4);
            sg.addColorStop(0, "rgba(255,248,220,1)"); sg.addColorStop(0.18, "rgba(255,214,120,.95)"); sg.addColorStop(0.45, "rgba(217,150,60,.28)"); sg.addColorStop(1, "rgba(217,150,60,0)");
            ctx.fillStyle = sg; ctx.beginPath(); ctx.arc(CX, CY, sr * 4, 0, 6.2832); ctx.fill();
            var items = PL.map(function (p) {
                var th = 2 * Math.PI * t / p.T + p.ph, q = rot(p.a * k * Math.cos(th), p.a * k * SQ * Math.sin(th), TILT);
                return { p: p, x: q[0], y: q[1] };
            }).sort(function (a, b) { return a.y - b.y; });
            items.forEach(function (it) {
                var p = it.p, r = p.r * k, age = Math.min(9, p.T * 0.9);
                if (!reduce) { push(p.tr, t, it.x, it.y, age); trail(p.tr, t, p.c, 1.9 * Math.max(0.8, r / 6), 0.9, age, CX, CY); }
                var X = CX + it.x, Y = CY + it.y;
                if (p.ring) { ctx.strokeStyle = "rgba(234,217,166,.55)"; ctx.lineWidth = 1.6 * k; ctx.beginPath(); ctx.ellipse(X, Y, r * 2.1, r * 0.7, TILT * 1.5, 0, 6.2832); ctx.stroke(); }
                ball(X, Y, r, p.c, r * 1.6);
                if (p.ring) { ctx.strokeStyle = "rgba(234,217,166,.8)"; ctx.lineWidth = 1.6 * k; ctx.beginPath(); ctx.ellipse(X, Y, r * 2.1, r * 0.7, TILT * 1.5, 0, Math.PI); ctx.stroke(); }
                if (p.band) { ctx.strokeStyle = "rgba(140,90,50,.35)"; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(X - r * 0.9, Y - r * 0.25); ctx.lineTo(X + r * 0.9, Y - r * 0.25); ctx.moveTo(X - r * 0.8, Y + r * 0.3); ctx.lineTo(X + r * 0.8, Y + r * 0.3); ctx.stroke(); }
                (p.m || []).forEach(function (m, j) {
                    var th = 2 * Math.PI * t / m[1] + j * 2.1, mx = it.x + m[0] * k * Math.cos(th), my = it.y + m[0] * k * 0.7 * Math.sin(th);
                    if (!reduce) { push(m.tr, t, mx, my, 2.5); trail(m.tr, t, "#f3eedf", 1.1, 0.6, 2.5, CX, CY); }
                    ball(CX + mx, CY + my, Math.max(0.8, m[2] * k), "#e9e4d6", 3);
                });
            });
            COM.forEach(function (c) {
                if (c.wait > 0) { c.wait -= dt; return; }
                var q = 1 + c.e * Math.cos(c.nu);
                c.nu += Math.min(0.09, 0.22 * q * q * k / (c.p / Math.min(W, H) * 9 + 0.5) * dt / 16);
                if (c.e < 1 && c.nu > Math.PI) c.nu -= 2 * Math.PI;
                if (c.e >= 1 && c.nu > c.lim) { cinit(c); c.wait = 2500 + Math.random() * 3000; return; }
                var r = c.p / (1 + c.e * Math.cos(c.nu)), a = c.nu * c.fl + c.rot, x = r * Math.cos(a), y = r * Math.sin(a);
                push(c.tr, t, x, y, 2.6); trail(c.tr, t, "rgb(" + c.col + ")", 3, 0.6, 2.6, CX, CY);
                var X = CX + x, Y = CY + y, near = Math.max(0.35, Math.min(1.5, 150 * k / r)), L = Math.hypot(x, y) || 1,
                    len = Math.min(150 * k, (30 + 200 / (1 + r / (110 * k))) * near);
                var g = ctx.createLinearGradient(X, Y, X + x / L * len, Y + y / L * len);
                g.addColorStop(0, "rgba(" + c.col + ",.5)"); g.addColorStop(1, "rgba(" + c.col + ",0)");
                ctx.beginPath(); ctx.moveTo(X, Y); ctx.lineTo(X + x / L * len, Y + y / L * len); ctx.strokeStyle = g; ctx.lineWidth = 3 * near; ctx.stroke();
                var h = ctx.createRadialGradient(X, Y, 0, X, Y, 13 * near);
                h.addColorStop(0, "#fff"); h.addColorStop(0.25, "rgba(" + c.col + ",.85)"); h.addColorStop(1, "rgba(" + c.col + ",0)");
                ctx.fillStyle = h; ctx.beginPath(); ctx.arc(X, Y, 13 * near, 0, 6.2832); ctx.fill();
            });
            if (!reduce && chay && hien) raf = requestAnimationFrame(frame);
        }
        function batDau() { if (!raf && !reduce && chay && hien) { last = performance.now(); raf = requestAnimationFrame(frame); } }
        raf = requestAnimationFrame(frame);
        document.addEventListener("visibilitychange", function () { chay = !document.hidden; batDau(); });
        if (window.IntersectionObserver) new IntersectionObserver(function (es) { hien = es[0].isIntersecting; batDau(); }).observe(sky);
    }
    function chay() { var ds = document.querySelectorAll("[data-vu-tru]"); for (var i = 0; i < ds.length; i++) khoiTao(ds[i]); }
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", chay); else chay();
})();
