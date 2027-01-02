from datetime import datetime, timedelta, timezone
from pathlib import Path

from app.core.supabase import supabase_admin as supabase


def luu_tin_nhan(user_id, conversation_id, role, noi_dung=None,
                  loai_phan_hoi=None, duong_dan_file=None):
    """Luu 1 dong vao chat_history. Khong lam crash chat neu Supabase loi."""
    try:
        supabase.table("chat_history").insert({
            "user_id": user_id,
            "conversation_id": conversation_id,
            "role": role,
            "noi_dung": noi_dung,
            "loai_phan_hoi": loai_phan_hoi,
            "duong_dan_file": duong_dan_file,
        }).execute()
    except Exception as e:
        print("LOI LUU CHAT_HISTORY:", e)


def luu_de_da_sinh(user_id, conversation_id, lop=None, role=None,
                    loai_he_so=None, ki_thi=None, pham_vi_chuong=None,
                    blueprint=None):
    """Luu 1 lan sinh de thanh cong vao de_da_sinh. Tra ve id (uuid) hoac None."""
    ban_ghi = {
        "user_id": user_id,
        "conversation_id": conversation_id,
        "lop": lop,
        "role": role,
        "loai_he_so": loai_he_so,
        "ki_thi": ki_thi,
        "pham_vi_chuong": pham_vi_chuong,
        "blueprint": blueprint,
    }
    try:
        result = supabase.table("de_da_sinh").insert(ban_ghi).execute()
        if result.data:
            return result.data[0]["id"]
    except Exception as e:
        print("LOI LUU DE_DA_SINH:", e)
        # Tu 2026-09-06 cot blueprint bat dau duoc ghi DU LIEU THAT (cau
        # truc de, de con tai tao duoc qua POST /api/exam/lam-de-khac).
        # Neu cot nay khong nhan duoc kieu dict (vd dang la text chu khong
        # phai jsonb) thi van phai luu duoc de - mat de nghia la mat luon
        # duong dan file dap an, hoc sinh khong cham bai duoc.
        if blueprint is not None:
            try:
                ban_ghi["blueprint"] = None
                result = supabase.table("de_da_sinh").insert(ban_ghi).execute()
                if result.data:
                    print("CANH BAO: da luu de nhung BO blueprint - kiem tra "
                          "kieu cot blueprint trong bang de_da_sinh (can jsonb).")
                    return result.data[0]["id"]
            except Exception as e2:
                print("LOI LUU DE_DA_SINH (lan 2, bo blueprint):", e2)
    return None


def luu_file_de(de_id, loai_file, duong_dan):
    """Luu duong dan 1 file (de/loigiai/tex) gan voi 1 de_da_sinh."""
    if not de_id:
        return
    try:
        supabase.table("file_de").insert({
            "de_id": de_id,
            "loai_file": loai_file,
            "duong_dan": duong_dan,
        }).execute()
    except Exception as e:
        print("LOI LUU FILE_DE:", e)


def lay_danh_sach_hoi_thoai(user_id, limit=30):
    """Lay danh sach cac cuoc hoi thoai cua 1 user, moi cuoc hoi thoai 1 dong,
    tieu de = tin nhan dau tien cua user, sap xep moi nhat truoc."""
    try:
        result = (
            supabase.table("chat_history")
            .select("conversation_id, role, noi_dung, created_at")
            .eq("user_id", user_id)
            .order("created_at", desc=True)
            .limit(300)
            .execute()
        )
    except Exception as e:
        print("LOI LAY DANH SACH HOI THOAI:", e)
        return []

    theo_hoi_thoai = {}
    for row in result.data:
        cid = row["conversation_id"]
        if cid not in theo_hoi_thoai:
            theo_hoi_thoai[cid] = {
                "conversation_id": cid,
                "created_at": row["created_at"],
                "tieu_de": None,
            }
        if row["role"] == "user":
            theo_hoi_thoai[cid]["tieu_de"] = row["noi_dung"]

    danh_sach = list(theo_hoi_thoai.values())
    danh_sach.sort(key=lambda x: x["created_at"], reverse=True)
    return danh_sach[:limit]


def lay_tin_nhan_hoi_thoai(user_id, conversation_id):
    """Lay toan bo tin nhan cua 1 cuoc hoi thoai, chi cua dung user_id do
    (khong cho xem hoi thoai cua nguoi khac)."""
    try:
        result = (
            supabase.table("chat_history")
            .select("role, noi_dung, loai_phan_hoi, duong_dan_file, created_at")
            .eq("user_id", user_id)
            .eq("conversation_id", conversation_id)
            .order("created_at")
            .execute()
        )
        return result.data
    except Exception as e:
        print("LOI LAY TIN NHAN HOI THOAI:", e)
        return []


def lay_de_theo_id(de_id):
    """Lay 1 de_da_sinh theo dung id (khong can biet conversation_id),
    kem cac file da co. Dung cho cham bai khi da biet chinh xac de_id."""
    try:
        de_result = (
            supabase.table("de_da_sinh")
            .select("*")
            .eq("id", de_id)
            .limit(1)
            .execute()
        )
        if not de_result.data:
            return None
        de = de_result.data[0]

        files_result = (
            supabase.table("file_de")
            .select("*")
            .eq("de_id", de["id"])
            .execute()
        )
        de["files"] = {f["loai_file"]: f["duong_dan"] for f in files_result.data}
        return de
    except Exception as e:
        print("LOI LAY DE THEO ID:", e)
        return None


def luu_ket_qua_cham_bai(student_id, de_thi_id, diem, chi_tiet_bai_lam, bai_giao_id=None, lan_lam=None):
    """Luu 1 lan cham bai vao exam_history (dong vai tro learning_history
    trong doc 12: diem so + chi tiet dung/sai tung cau). Khong lam crash
    API cham bai neu Supabase loi."""
    try:
        dong = {
            "student_id": student_id,
            "de_thi_id": de_thi_id,
            "diem": diem,
            "chi_tiet_bai_lam": chi_tiet_bai_lam,
        }
        if bai_giao_id is not None:  # chi bai giao cho lop moi co 2 cot nay
            dong["bai_giao_id"] = bai_giao_id
            dong["lan_lam"] = lan_lam
        supabase.table("exam_history").insert(dong).execute()
    except Exception as e:
        print("LOI LUU KET QUA CHAM BAI:", e)


def lay_de_gan_nhat(conversation_id):
    """Lay de duoc sinh gan nhat trong 1 cuoc hoi thoai, kem cac file da co.
    Tra ve dict {id, lop, role, ..., files: {"de": "...", "tex": "...", "loigiai": "..."}}
    hoac None neu chua sinh de nao trong hoi thoai nay."""
    try:
        de_result = (
            supabase.table("de_da_sinh")
            .select("*")
            .eq("conversation_id", conversation_id)
            .order("created_at", desc=True)
            .limit(1)
            .execute()
        )
        if not de_result.data:
            return None
        de = de_result.data[0]

        files_result = (
            supabase.table("file_de")
            .select("*")
            .eq("de_id", de["id"])
            .execute()
        )
        de["files"] = {f["loai_file"]: f["duong_dan"] for f in files_result.data}
        return de
    except Exception as e:
        print("LOI LAY DE GAN NHAT:", e)
        return None


def lay_thong_ke_nang_luc(khoi=None, lop=None, loai=None, bai_giao_id=None, chuong_so=None):
    """Lay toan bo exam_history (diem + chi_tiet_bai_lam) kem ho_ten/khoi/
    lop tu profiles - dung cho trang thong ke nang luc GV (gv/thong-ke).
    Loc theo khoi/lop neu co truyen (loc phia Python sau khi join, du lieu
    khong lon nen khong can query rieng). Tra ve [] neu loi/chua co du lieu,
    khong lam crash trang thong ke.
    Loc them (tuy chon): loai = chan_doan | heso1 | heso23 | khac (loai de);
    bai_giao_id = chi bai giao do; chuong_so = chi bai co it nhat 1 cau thuoc chuong do."""
    try:
        # Supabase tra toi da 1000 dong/lan -> doc tung trang de khong sot bai.
        rows = []
        tu = 0
        while True:
            trang = _doc_trang_exam_history(tu)
            rows.extend(trang)
            if len(trang) < 1000:
                break
            tu += 1000
    except Exception as e:
        print("LOI LAY THONG KE NANG LUC (exam_history):", e)
        return []

    if not rows:
        return []

    if bai_giao_id:
        rows = [r for r in rows if str(r.get("bai_giao_id")) == str(bai_giao_id)]
    if loai:
        loai_de = loai_cua_cac_de(list({r["de_thi_id"] for r in rows if r.get("de_thi_id")}))
        rows = [r for r in rows if loai_de.get(r.get("de_thi_id"), "khac") == loai]
    if chuong_so is not None:
        rows = [r for r in rows
                if any(str(c.get("chuong")) == str(chuong_so) for c in (r.get("chi_tiet_bai_lam") or []))]
    if not rows:
        return []

    student_ids = list({r["student_id"] for r in rows if r.get("student_id")})
    try:
        theo_id = {}
        # in_() voi danh sach dai de vuot gioi han URL -> chia lo 100 id.
        for i in range(0, len(student_ids), 100):
            ho_so = (
                supabase.table("profiles")
                .select("id, ho_ten, khoi, lop")
                .in_("id", student_ids[i:i + 100])
                .execute()
            )
            theo_id.update({p["id"]: p for p in (ho_so.data or [])})
    except Exception as e:
        print("LOI LAY THONG KE NANG LUC (profiles):", e)
        theo_id = {}

    ket_qua_cuoi = []
    for r in rows:
        p = theo_id.get(r["student_id"], {})
        if khoi and p.get("khoi") != khoi:
            continue
        if lop and p.get("lop") != lop:
            continue
        ket_qua_cuoi.append({
            "student_id": r["student_id"],
            "ho_ten": p.get("ho_ten") or "(chưa rõ tên)",
            "khoi": p.get("khoi"),
            "lop": p.get("lop"),
            "diem": r.get("diem"),
            "chi_tiet_bai_lam": r.get("chi_tiet_bai_lam") or [],
            "created_at": r.get("created_at"),
            "de_thi_id": r.get("de_thi_id"),
            "bai_giao_id": r.get("bai_giao_id"),
        })
    return ket_qua_cuoi


def _doc_trang_exam_history(tu):
    """Doc 1 trang 1000 dong exam_history (moi nhat truoc). Neu DB chua co cot
    bai_giao_id (chua chay SQL giao bai) thi doc khong cot do."""
    for cot in ("student_id, diem, chi_tiet_bai_lam, created_at, de_thi_id, bai_giao_id",
                "student_id, diem, chi_tiet_bai_lam, created_at, de_thi_id"):
        try:
            return (supabase.table("exam_history").select(cot)
                    .order("created_at", desc=True).range(tu, tu + 999).execute()).data or []
        except Exception as e:
            print("LOI DOC EXAM_HISTORY (", cot[-12:], "):", e)
    raise RuntimeError("khong doc duoc exam_history")


def loai_cua_cac_de(de_ids):
    """{de_id: 'chan_doan' | 'heso1' | 'heso23' | 'khac'} - phan loai de theo
    blueprint.chan_doan va loai_he_so cua de_da_sinh."""
    import json as _json
    kq = {}
    for i in range(0, len(de_ids), 100):
        try:
            ds = (supabase.table("de_da_sinh").select("id, loai_he_so, blueprint")
                  .in_("id", de_ids[i:i + 100]).execute()).data or []
        except Exception as e:
            print("LOI LAY LOAI DE:", e)
            continue
        for d in ds:
            bp = d.get("blueprint")
            if isinstance(bp, str):
                try:
                    bp = _json.loads(bp)
                except Exception:
                    bp = None
            if isinstance(bp, dict) and bp.get("chan_doan"):
                kq[d["id"]] = "chan_doan"
            elif d.get("loai_he_so") == "HeSo1":
                kq[d["id"]] = "heso1"
            elif d.get("loai_he_so") == "HeSo2_HeSo3":
                kq[d["id"]] = "heso23"
            else:
                kq[d["id"]] = "khac"
    return kq


def lay_hoc_sinh_theo_lop(khoi=None, lop=None):
    """Moi tai khoan hoc sinh (profiles) da chon lop, ke ca em chua lam bai nao.
    Dung de trang thong ke dem du si so. Tra ve [] neu loi."""
    try:
        q = supabase.table("profiles").select("id, ho_ten, khoi, lop, vai_tro")
        if khoi:
            q = q.eq("khoi", khoi)
        if lop:
            q = q.eq("lop", lop)
        ket = []
        tu = 0
        while True:
            trang = q.range(tu, tu + 999).execute().data or []
            ket.extend(trang)
            if len(trang) < 1000:
                break
            tu += 1000
        return [p for p in ket if p.get("khoi") and p.get("lop") and p.get("vai_tro") != "giao_vien"]
    except Exception as e:
        print("LOI LAY HOC SINH THEO LOP:", e)
        return []


# ---- De da tao ma tep da bi don (co Lan 01/01/2027: tep mat thi xoa luon hang de) ----
# De moi tao trong 24 gio khong bao gio bi coi la mat tep: dong de_da_sinh duoc ghi TRUOC cac dong file_de, va
# cleanup_old_files.py chi don tep cu hon 1 ngay.
GIO_COI_LA_MOI = 24
_MUI_GIO_VN = timezone(timedelta(hours=7))


def _doc_gio_tao(gia_tri):
    """created_at cua Supabase -> datetime co mui gio; khong ghi mui gio thi la UTC. Khong doc duoc -> None."""
    try:
        t = datetime.fromisoformat(str(gia_tri).strip().replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=timezone.utc)


def _mat_het_tep(files: dict) -> bool:
    """True khi MOI tep cua de (ke ca PDF/.tex tieng Anh di kem) khong con tren dia. Tep nam ngoai thu muc du an cua
    may dang chay (vd mo web thu tren Mac nhung de tao tren VPS) -> khong ket luan duoc -> False, giu nguyen de."""
    for duong in files.values():
        p = Path(duong or "")
        if not p.is_absolute() or _GOC_DU_AN not in p.parents or p.exists():
            return False
    if files.get("tex"):
        ten = Path(files["tex"]).stem.removesuffix("_loigiai")
        en = [_GOC_DU_AN / "data" / "temp_en" / (Path(files["tex"]).name)]
        en += [_GOC_DU_AN / "data" / "exports_en" / (ten + duoi) for duoi in (".pdf", "_loigiai.pdf")]
        if any(p.exists() for p in en):
            return False
    return True


def _gan_tep(danh_sach: list) -> None:
    """Gan d["files"] = {loai: duong dan} cho tung de. Loi doc file_de thi nem ra, KHONG coi la de khong co tep."""
    theo_de: dict = {}
    for i in range(0, len(danh_sach), 100):
        ids = [d["id"] for d in danh_sach[i:i + 100]]
        for f in (supabase.table("file_de").select("de_id, loai_file, duong_dan")
                  .in_("de_id", ids).execute().data or []):
            theo_de.setdefault(f["de_id"], {})[f["loai_file"]] = f["duong_dan"]
    for d in danh_sach:
        d["files"] = theo_de.get(d["id"], {})


def _de_da_mat_tep(de: dict, bay_gio=None) -> bool:
    tao = _doc_gio_tao(de.get("created_at"))
    bay_gio = bay_gio or datetime.now(timezone.utc)
    if tao is None or bay_gio - tao < timedelta(hours=GIO_COI_LA_MOI):
        return False
    return _mat_het_tep(de["files"])


def lay_de_cua_giao_vien(user_id, limit=50):
    """
    Danh sach de ma MOT giao vien da tao (GET /gv, /gv/de-da-tao), moi nhat truoc, kem d["files"] va
    d["tao_luc"] ("10:41 01/01/2027", gio Viet Nam). De khong con tep nao thi khong hien; doc tiep trang sau cho
    du `limit` de con dung duoc.
    """
    ket, tu, buoc = [], 0, 100
    try:
        while len(ket) < limit:
            trang = (supabase.table("de_da_sinh").select("*").eq("user_id", user_id)
                     .order("created_at", desc=True).range(tu, tu + buoc - 1).execute()).data or []
            _gan_tep(trang)
            ket.extend(d for d in trang if not _de_da_mat_tep(d))
            if len(trang) < buoc:
                break
            tu += buoc
    except Exception as e:
        print("LOI LAY DE CUA GIAO VIEN:", e)
        return []
    for d in ket:
        tao = _doc_gio_tao(d.get("created_at"))
        d["tao_luc"] = tao.astimezone(_MUI_GIO_VN).strftime("%H:%M %d/%m/%Y") if tao else "—"
    return ket[:limit]


def don_de_mat_tep(user_id=None, xoa_that: bool = True) -> int:
    """
    Xoa khoi Supabase cac de giao vien da mat het tep (de_da_sinh + file_de). user_id=None -> moi giao vien (cron
    dem); co user_id -> chi giao vien do (chay nen khi mo trang De da tao).
    GIU LAI de dang duoc giao cho lop va de da co bai lam trong exam_history: diem, ten de va loai de o trang phan
    tich doc tu do; khi exam_history/bai_giao het han (183 ngay) thi lan don sau xoa not.
    Tra so de da xoa (xoa_that=False: so de se xoa). Loi -> -1.
    """
    try:
        ds, tu = [], 0
        moc = (datetime.now(timezone.utc) - timedelta(hours=GIO_COI_LA_MOI)).isoformat()
        while True:
            q = supabase.table("de_da_sinh").select("id, user_id, created_at").lt("created_at", moc)
            q = q.eq("user_id", user_id) if user_id else q.eq("role", "teacher")
            trang = q.order("created_at").order("id").range(tu, tu + 999).execute().data or []
            ds.extend(trang)
            if len(trang) < 1000:
                break
            tu += 1000
        _gan_tep(ds)
        theo_gv: dict = {}
        for d in ds:
            if not d.get("user_id") or not _de_da_mat_tep(d):
                continue
            if any(supabase.table(bang).select("id").eq(cot, d["id"]).limit(1).execute().data
                   for bang, cot in (("bai_giao", "de_id"), ("exam_history", "de_thi_id"))):
                continue
            theo_gv.setdefault(d["user_id"], []).append(d["id"])
        if not xoa_that:
            return sum(map(len, theo_gv.values()))
        return sum(xoa_de_cua_giao_vien(gv, ids[i:i + 100])["da_xoa"]
                   for gv, ids in theo_gv.items() for i in range(0, len(ids), 100))
    except Exception as e:
        print("LOI DON DE MAT TEP:", e)
        return -1


# CLAUDE THEM 09/10/2026 (co Lan duyet): giao vien tu xoa de da tao (cuoi nam hoc).
_GOC_DU_AN = __import__("pathlib").Path(__file__).resolve().parents[2]
_THU_MUC_DUOC_XOA_FILE = (_GOC_DU_AN / "data", _GOC_DU_AN / "app" / "static" / "downloads")


def _xoa_file_tren_dia(duong_dan) -> None:
    """Xoa 1 file de/PDF/tex tren dia - CHI khi nam trong data/ hoac
    app/static/downloads (khong bao gio xoa ngoai hai thu muc nay)."""
    try:
        f = __import__("pathlib").Path(duong_dan).resolve()
        if f.is_file() and any(t in f.parents for t in _THU_MUC_DUOC_XOA_FILE):
            f.unlink()
    except Exception as e:
        print("LOI XOA FILE DE:", e)


def xoa_de_cua_giao_vien(user_id, de_ids=None) -> dict:
    """
    Xoa de da tao CUA CHINH giao vien nay (de_da_sinh.user_id = user_id).
    de_ids=None -> xoa TAT CA de cua giao vien; co danh sach -> chi xoa cac de
    do (de nao khong thuoc giao vien thi bi bo qua, khong bao gio xoa de cua
    nguoi khac). Xoa ca dong file_de va file vat ly. Khong dong vao bai lam /
    diem cua hoc sinh (exam_history).

    De xoa khong duoc (vd da co hoc sinh lam bai, rang buoc khoa ngoai) thi
    GIU NGUYEN de do (khoi phuc file_de) va tinh vao "khong_xoa_duoc".
    Tra ve {"da_xoa": n, "khong_xoa_duoc": m}.
    """
    ket_qua = {"da_xoa": 0, "khong_xoa_duoc": 0}
    try:
        truy_van = supabase.table("de_da_sinh").select("id").eq("user_id", user_id)
        if de_ids is not None:
            de_ids = [str(x) for x in de_ids]
            if not de_ids:
                return ket_qua
            truy_van = truy_van.in_("id", de_ids)
        ids = [r["id"] for r in (truy_van.execute().data or [])]
    except Exception as e:
        print("LOI TIM DE CAN XOA:", e)
        return ket_qua

    for de_id in ids:
        try:
            cac_file = (supabase.table("file_de").select("*").eq("de_id", de_id).execute().data or [])
            supabase.table("file_de").delete().eq("de_id", de_id).execute()
            try:
                supabase.table("de_da_sinh").delete().eq("id", de_id).eq("user_id", user_id).execute()
            except Exception:
                # khong xoa duoc de -> tra lai cac dong file_de vua xoa
                if cac_file:
                    supabase.table("file_de").insert(
                        [{k: v for k, v in f.items() if k != "id"} for f in cac_file]).execute()
                raise
            for f in cac_file:
                _xoa_file_tren_dia(f.get("duong_dan"))
            ket_qua["da_xoa"] += 1
        except Exception as e:
            print("LOI XOA DE %s: %s" % (de_id, e))
            ket_qua["khong_xoa_duoc"] += 1
    return ket_qua


def lay_lich_su_hoc_sinh(student_id, limit=30):
    """Các lần chấm của MỘT học sinh, MỚI NHẤT TRƯỚC (exam_history.diem + chi_tiet_bai_lam) - dùng cho
    phan_tich_service. Trả [] nếu lỗi/chưa có (không làm sập trang phân tích)."""
    try:
        kq = (
            supabase.table("exam_history")
            .select("diem, chi_tiet_bai_lam, created_at")
            .eq("student_id", student_id)
            .order("created_at", desc=True)
            .limit(limit)
            .execute()
        )
        return kq.data or []
    except Exception as e:
        print("LOI LAY LICH SU HOC SINH:", e)
        return []


def lay_lich_su_day_du(student_id, limit=60):
    """Mọi lần chấm của MỘT học sinh, MỚI NHẤT TRƯỚC, kèm id/de_thi_id/bai_giao_id/lan_lam (khác lay_lich_su_hoc_sinh).
    Dùng cho Lớp -> Phân tích học sinh. Dòng exam_history giữ mã lỗi đến hết học kì (xem cleanup_du_lieu_cu). [] nếu lỗi."""
    try:
        kq = (supabase.table("exam_history")
              .select("id, de_thi_id, diem, chi_tiet_bai_lam, created_at, bai_giao_id, lan_lam")
              .eq("student_id", student_id).order("created_at", desc=True).limit(limit).execute())
        return kq.data or []
    except Exception as e:
        print("LOI LAY LICH SU DAY DU:", e)
        return []


def lay_mot_lan_lam(exam_history_id):
    """Một dòng exam_history theo id (kèm student_id). None nếu không có/lỗi."""
    try:
        kq = (supabase.table("exam_history")
              .select("id, student_id, de_thi_id, diem, chi_tiet_bai_lam, created_at, bai_giao_id, lan_lam")
              .eq("id", exam_history_id).limit(1).execute())
        return (kq.data or [None])[0]
    except Exception as e:
        print("LOI LAY MOT LAN LAM:", e)
        return None


def lay_tieu_de_cac_de(de_ids):
    """{de_id: tiêu đề} từ de_da_sinh.blueprint.tieu_de (đề đã bị dọn thì không có). {} nếu lỗi."""
    ids = [i for i in dict.fromkeys(de_ids) if i]
    if not ids:
        return {}
    try:
        kq = supabase.table("de_da_sinh").select("id, blueprint").in_("id", ids).execute().data or []
        return {d["id"]: ((d.get("blueprint") or {}).get("tieu_de") or "") for d in kq}
    except Exception as e:
        print("LOI LAY TIEU DE CAC DE:", e)
        return {}
