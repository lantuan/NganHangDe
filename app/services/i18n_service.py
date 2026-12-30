"""
Đa ngôn ngữ Việt / Anh (cô Lan 03/10/2026).

Cách làm: KHÔNG sửa từng template. Mỗi trang HTML (và các thông báo JSON) đi qua
một bước dịch theo từ điển khi người dùng chọn tiếng Anh; chữ nào chưa có trong từ
điển thì giữ nguyên tiếng Việt (web vẫn chạy, đầy dần theo từ điển).

Từ điển (Việt -> Anh, thuật ngữ Toán của Mỹ, hướng SAT) nằm trong data/i18n/:
  en_ui.json          chữ trên giao diện web (template)
  en_curriculum.json  tên chương, tên bài, yêu cầu cần đạt
  (sau này) en_bank_*.json  chữ trong các hàm sinh câu của ngân hàng đề

Ngôn ngữ lưu trong cookie "lang" (vi | en); nút chuyển ở góc phải trên mọi trang.
Chữ được cắt thành ĐOẠN giống scripts/i18n_trich_chuoi.py (ngắt ở thẻ HTML, {}, nháy,
xuống dòng) rồi tra từ điển; đoạn ghép từ biến (vd "Xin chào, Lan!") dịch theo cụm
trong đoạn. Dấu nháy, ngoặc nhọn... không được xuất hiện thêm trong bản dịch (test).
"""
import json
import re
from functools import lru_cache
from pathlib import Path

GOC = Path(__file__).resolve().parents[2]
THU_MUC = GOC / "data" / "i18n"
NGON_NGU = ("vi", "en")
MAC_DINH = "vi"

_DAU = "àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđ"
CO_DAU = re.compile("[" + _DAU + _DAU.upper() + "]")
DOAN = re.compile(r"[^<>{}\"'`\n\\$]+")          # phải khớp scripts/i18n_trich_chuoi.py
_TU = r"[0-9A-Za-z_" + _DAU + _DAU.upper() + "]"
KHOA_JSON_DICH = ("message", "detail", "tra_loi", "loi", "error", "thong_bao", "ten_chuong")


@lru_cache(maxsize=4)
def tu_dien(ngon_ngu: str) -> dict:
    """Từ điển Việt -> ngôn ngữ đích (gộp mọi file en_*.json)."""
    if ngon_ngu == "vi":
        return {}
    kq = {}
    for f in sorted(THU_MUC.glob(f"{ngon_ngu}_*.json")):
        kq.update(json.loads(f.read_text(encoding="utf-8")))
    return kq


@lru_cache(maxsize=4)
def ten_bai_dich(ngon_ngu: str) -> dict:
    """Tên bài học Việt -> Anh (data/i18n/ten_bai_<ngôn ngữ>.json), CHỈ khớp nguyên tên, dùng cho khoá JSON "ten_bai"
    (bảng ma trận theo bài ở /gv/ra-de, khung tài liệu lí thuyết của gia sư). Tệp này cố ý KHÔNG mang tiền tố en_ nên
    không gộp vào từ điển chung: tên bài ngắn ("Hàm số", "Dãy số", "Khoảng cách") mà gộp vào thì bị dịch nửa vời trong
    các đoạn văn khác (cô Lan 23/10/2026: trang tiếng Anh tên chương đã dịch mà tên bài vẫn tiếng Việt)."""
    tep = THU_MUC / ("ten_bai_%s.json" % ngon_ngu)
    try:
        return json.loads(tep.read_text(encoding="utf-8"))
    except Exception:
        return {}


@lru_cache(maxsize=4)
def _khoa_theo_do_dai(ngon_ngu: str) -> tuple:
    return tuple(sorted(tu_dien(ngon_ngu), key=len, reverse=True))


def _dich_trong_doan(d: str, td: dict, khoa: tuple) -> str:
    """Dịch các cụm từ điển nằm TRONG đoạn (đoạn ghép từ biến, vd 'Lớp 10 - Toán')."""
    ra, i = [], 0
    while i < len(d):
        tim = None
        if i == 0 or not re.match(_TU, d[i - 1]):
            for k in khoa:
                if len(k) >= 2 and d.startswith(k, i) and (i + len(k) == len(d) or not re.match(_TU, d[i + len(k)])):
                    tim = k
                    break
        if tim:
            ra.append(td[tim])
            i += len(tim)
        else:
            ra.append(d[i])
            i += 1
    return "".join(ra)


def dich_doan(d: str, ngon_ngu: str) -> str:
    """Dịch một đoạn chữ (không chứa xuống dòng). Không có trong từ điển -> giữ nguyên."""
    td = tu_dien(ngon_ngu)
    if not td:
        return d
    gon = " ".join(d.split())
    if not CO_DAU.search(d):
        # từ không dấu (vd "Sai"): chỉ dịch khi CẢ đoạn khớp một mục trong từ điển, không dịch từng phần
        if gon in td and td[gon] != gon:
            dau = d[: len(d) - len(d.lstrip())]
            cuoi = d[len(d.rstrip()):]
            return dau + td[gon] + cuoi
        return d
    if gon in td:
        dau = d[: len(d) - len(d.lstrip())]
        cuoi = d[len(d.rstrip()):]
        return dau + td[gon] + cuoi
    return _dich_trong_doan(d, td, _khoa_theo_do_dai(ngon_ngu))


def tieu_de_tieng_anh(tieu_de: str) -> str:
    """Tiêu đề đề thi bản tiếng Anh: dịch theo từ điển giao diện; còn sót chữ Việt thì dùng tiêu đề chung."""
    en = dich_doan(tieu_de or "", "en")
    return en if en and not CO_DAU.search(en) else "MATHEMATICS TEST"


def dich_html(html: str, ngon_ngu: str) -> str:
    if ngon_ngu == "vi" or not tu_dien(ngon_ngu):
        return html
    return DOAN.sub(lambda m: dich_doan(m.group(0), ngon_ngu), html)


def dich_json(obj, ngon_ngu: str, khoa: str | None = None):
    """Dịch các giá trị chuỗi của khoá thông báo (message, detail, tra_loi, ...)."""
    if isinstance(obj, dict):
        return {k: dich_json(v, ngon_ngu, k) for k, v in obj.items()}
    if isinstance(obj, list):
        return [dich_json(v, ngon_ngu, khoa) for v in obj]
    if isinstance(obj, str) and khoa == "ten_bai" and ngon_ngu != "vi":
        return ten_bai_dich(ngon_ngu).get(obj.strip(), obj)
    if isinstance(obj, str) and khoa in KHOA_JSON_DICH:
        return "\n".join(_dich_tron_ven(dong, ngon_ngu) for dong in obj.split("\n"))
    return obj


def _dich_tron_ven(html: str, ngon_ngu: str) -> str:
    """Như dich_html nhưng KHÔNG dịch nửa vời: đoạn nào dịch xong vẫn còn chữ Việt (từ điển chỉ khớp vài cụm) thì giữ
    nguyên tiếng Việt. Dùng cho thông báo / câu trả lời của AI trong JSON (cô Lan 22/10/2026: trang tiếng Anh, hỏi
    bằng tiếng Việt thì câu trả lời ra "Bạn muốn ask about the lesson trong đề vừa làm correct không?")."""
    if ngon_ngu == "vi" or not tu_dien(ngon_ngu):
        return html

    def mot_doan(m):
        goc = m.group(0)
        dich = dich_doan(goc, ngon_ngu)
        return goc if dich != goc and CO_DAU.search(dich) else dich
    return DOAN.sub(mot_doan, html)


def lay_ngon_ngu(request) -> str:
    """Ngôn ngữ của yêu cầu: ?lang=en > cookie lang > mặc định vi."""
    ma = request.query_params.get("lang") or request.cookies.get("lang") or MAC_DINH
    return ma if ma in NGON_NGU else MAC_DINH


def chuong_co_ban_tieng_anh() -> dict:
    """Các chương ĐÃ có ngân hàng câu hỏi tiếng Anh: {lớp: [số chương, ...]}. Đọc thẳng từ các tệp
    data/python_bank_en/toan<lớp>/L<lớp>_C<chương>.py nên tự cập nhật khi thêm chương mới dịch."""
    kq = {}
    for f in (GOC / "data" / "python_bank_en").glob("toan*/L*_C*.py"):
        m = re.fullmatch(r"L(\d+)_C(\d+)", f.stem)
        if m:
            kq.setdefault(int(m.group(1)), set()).add(int(m.group(2)))
    return {lop: sorted(ds) for lop, ds in sorted(kq.items())}


def _dai_chuong(ds: list) -> str:
    """[1, 2, 3, 5] -> '1-3, 5' (số chương liên tiếp gộp thành khoảng)."""
    khoang, i = [], 0
    while i < len(ds):
        j = i
        while j + 1 < len(ds) and ds[j + 1] == ds[j] + 1:
            j += 1
        khoang.append(str(ds[i]) if i == j else "%d-%d" % (ds[i], ds[j]))
        i = j + 1
    return ", ".join(khoang)


def luu_y_pham_vi_tieng_anh(ngon_ngu: str = "vi") -> str:
    """Lưu ý hiện cạnh ô "Kèm bản tiếng Anh": tiếng Anh mới có đến lớp / chương nào."""
    co = chuong_co_ban_tieng_anh()
    if ngon_ngu == "en":
        if not co:
            return "Note: the English version is not available yet for any chapter."
        ds = "; ".join("Grade %d: Chapter%s %s" % (lop, "s" if len(c) > 1 else "", _dai_chuong(c)) for lop, c in co.items())
        return "Note: the English version currently covers only %s." % ds
    if not co:
        return "Lưu ý: hiện chưa có chương nào có bản tiếng Anh."
    ds = "; ".join("Lớp %d: Chương %s" % (lop, _dai_chuong(c)) for lop, c in co.items())
    # Cô Lan 22/10/2026: rút gọn (trên điện thoại câu dài chiếm chỗ, khung "Hỏi lại đề cũ" chật chội); chỉ giữ phạm vi.
    return "Lưu ý: bản tiếng Anh hiện mới có đến %s." % ds


NUT_CHUYEN = """
<div id="chv-lang" style="position:fixed;top:8px;right:12px;z-index:2147483000;display:flex;gap:8px;align-items:center;
filter:drop-shadow(0 2px 4px rgba(0,0,0,.35))" role="group" aria-label="Language">
<a href="#" id="chv-lui" title="%(lui)s" style="display:none;padding:6px 10px;text-decoration:none;color:#334155;background:#fff;border-radius:999px;font:600 12px/1 system-ui,sans-serif">&larr; %(lui)s</a>
<a href="#" data-lang="vi" title="Tiếng Việt" aria-label="Tiếng Việt" style="display:block;width:28px;height:28px;border-radius:50%%;overflow:hidden;box-sizing:border-box;%(svi)s"><svg width="100%%" height="100%%" viewBox="0 0 24 24" style="display:block"><rect width="24" height="24" fill="#da251d"/><polygon fill="#ffff00" points="12.00,4.80 13.62,9.77 18.85,9.78 14.62,12.85 16.23,17.82 12.00,14.75 7.77,17.82 9.38,12.85 5.15,9.78 10.38,9.77"/></svg></a>
<a href="#" data-lang="en" title="English" aria-label="English" style="display:block;width:28px;height:28px;border-radius:50%%;overflow:hidden;box-sizing:border-box;%(sen)s"><svg width="100%%" height="100%%" viewBox="0 0 60 30" preserveAspectRatio="xMidYMid slice" style="display:block"><rect width="60" height="30" fill="#012169"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#fff" stroke-width="6"/><path d="M0,0 L60,30 M60,0 L0,30" stroke="#c8102e" stroke-width="2"/><path d="M30,0 V30 M0,15 H60" stroke="#fff" stroke-width="10"/><path d="M30,0 V30 M0,15 H60" stroke="#c8102e" stroke-width="6"/></svg></a>
</div>
<script>
(function () {
  var nut = document.getElementById('chv-lang');
  // Nut QUAY LAI (co Lan 28/10/2026): ung dung da cai (PWA) mo toan man hinh, KHONG co nut lui cua trinh duyet.
  // Chi hien khi chay nhu ung dung; trong trinh duyet thuong da co nut lui san nen an di (web y nhu cu).
  var lui = document.getElementById('chv-lui');
  var laApp = (window.matchMedia && (matchMedia('(display-mode: standalone)').matches ||
               matchMedia('(display-mode: fullscreen)').matches)) || window.navigator.standalone === true;
  var trangDau = history.length <= 1 && location.pathname === '/chat';     // vua mo app: khong co gi de lui
  if (laApp && !trangDau) lui.style.display = '';
  lui.addEventListener('click', function (e) {
    e.preventDefault();
    if (history.length > 1) history.back(); else location.href = '/chat';  // mo thang mot trang: ve Chat AI
  });
  nut.querySelectorAll('a[data-lang]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      try { if (window.chvLuuChat) window.chvLuuChat(); } catch (err) {}   // trang Chat: giu nguyen noi dung da chat
      document.cookie = 'lang=' + a.dataset.lang + '; path=/; max-age=31536000; SameSite=Lax';
      var u = new URL(location.href); u.searchParams.delete('lang'); location.href = u.toString();
    });
  });
  // Tai khoan / Dang xuat o goc phai tren van o NGOAI CUNG; nut Viet-Anh xich sang trai
  // (co Lan 03/10/2026). Tim cac phan tu o dai tren cung, sat mep phai, lay mep trai nhat.
  // Trang co san cho dat (#chv-lang-cho, vd trang chu): dua nut vao do, nam trong hang nen khong de len chu (30/12/2026).
  var cho = document.getElementById('chv-lang-cho');
  if (cho) { cho.appendChild(nut); nut.style.position = 'static'; nut.style.zIndex = 'auto'; }
  function datViTri() {
    if (cho) return;
    var W = window.innerWidth, trai = W, giua = null, duoi = 0;
    nut.style.right = '12px'; nut.style.top = '8px';
    // Khu giao vien (thanh dau trang day chu): dat nut NGAY DUOI thanh dau trang, sat mep phai, khong che menu.
    if (document.body && document.body.getAttribute('data-chv-lang') === 'duoi') {
      var hd = document.querySelector('header');
      nut.style.right = '12px';
      nut.style.top = ((hd ? hd.getBoundingClientRect().bottom : 56) + 6) + 'px';
      return;
    }
    document.querySelectorAll('body *').forEach(function (el) {
      if (nut.contains(el) || el.contains(nut) || el.tagName === 'SCRIPT' || el.tagName === 'STYLE') return;
      var r = el.getBoundingClientRect(), cs = getComputedStyle(el);
      if (r.width < 8 || r.height < 8 || r.width > Math.min(460, W * 0.7) || r.top > 70 || r.bottom < 0) return;
      if (cs.visibility === 'hidden' || cs.display === 'none' || cs.opacity === '0') return;
      if (r.left < W - 480 || r.right < W - 480) return;
      if (el.children.length && !(el.childNodes.length && Array.prototype.some.call(el.childNodes,
          function (n) { return n.nodeType === 3 && n.textContent.trim(); }))
          && !/^(A|BUTTON|IMG|INPUT|SELECT)$/.test(el.tagName) && !/badge|account|user/i.test(el.className + '')) return;
      if (r.left < trai) { trai = r.left; giua = (r.top + r.bottom) / 2; }
      duoi = Math.max(duoi, r.bottom);
    });
    if (trai < W - 12 - 4) {
      var phai = Math.max(12, W - trai + 10);
      if (W - phai - nut.offsetWidth >= 8) {            // du cho: xich sang trai, canh giua theo hang
        nut.style.right = phai + 'px';
        if (giua !== null) nut.style.top = Math.max(4, giua - nut.offsetHeight / 2) + 'px';
      } else {                                           // man hinh hep: dat ngay DUOI tai khoan
        nut.style.top = (duoi + 4) + 'px';
      }
    }
  }
  window.addEventListener('load', function () { datViTri(); setTimeout(datViTri, 400); setTimeout(datViTri, 1500); });
  window.addEventListener('resize', datViTri);
})();
</script>
"""


def chen_nut_chuyen(html: str, ngon_ngu: str) -> str:
    """Chèn nút Tiếng Việt | English cố định ở góc phải trên; đặt <html lang>."""
    if "</body>" not in html:
        return html
    # Hai lá cờ tròn (cô Lan 03/12/2026: nút chữ lạc font): cờ đang chọn viền vàng + sáng rõ, cờ kia mờ hơn.
    chon = "border:2px solid #d9b872;opacity:1;box-shadow:0 0 0 1px rgba(0,0,0,.25)"
    khong = "border:2px solid rgba(255,255,255,.55);opacity:.6"
    nut = NUT_CHUYEN % {"svi": chon if ngon_ngu == "vi" else khong, "sen": chon if ngon_ngu == "en" else khong,
                        "lui": "Back" if ngon_ngu == "en" else "Quay lại"}
    html = html.replace("</body>", nut + "</body>", 1)
    return re.sub(r'<html([^>]*?)\blang="[^"]*"', r'<html\1lang="%s"' % ngon_ngu, html, count=1)
