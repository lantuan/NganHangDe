#!/usr/bin/env python3
"""Don du lieu cu tren Supabase de DB khong day (co Lan chot 13/12/2026). Chay hang ngay qua cron luc 3h sang, o DUNG
thu muc goc project (can doc .env qua app.core.supabase).

Mac dinh chi DEM, KHONG xoa (che do thu). Them --xoa de xoa that:
    python3 scripts/cleanup_du_lieu_cu.py          # xem se xoa bao nhieu dong
    python3 scripts/cleanup_du_lieu_cu.py --xoa    # xoa that (dung trong cron)

Thoi gian giu:
  exam_history      183 ngay (~nua nam: moi don vi kien thuc chi hoc 1 hoc ki, sang hoc ki moi khong kiem tra lai)
  bai_giao          183 ngay (kem thu muc data/bai_giao/<id>/ tren o dia; exam_history.bai_giao_id tu ve NULL)
  luot_lam_bai      30 ngay  (chi can de tinh gio luot dang lam)
  gia_su_hoi_dap    30 ngay  (giao vien khong xem lai thi khong can giu)
  gia_su_luot, phan_tich_luot   3 ngay (chi can dong cua hom nay; sang ngay moi dem lai tu 0)
  de_da_sinh/file_de cua giao vien: xoa khi moi tep cua de da bi don (co Lan 01/01/2027), tru de dang giao cho lop
    hoac da co bai lam - xem history_service.don_de_mat_tep.
KHONG dung vao: profiles, classroom_roster, classroom_oauth_gv, lop_giao_vien (danh sach lop, token giao vien),
  de cua hoc sinh. chat_history va classroom_coursework da co script rieng.
"""
import datetime
import shutil
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

# (bang, cot thoi gian, so ngay giu, kieu cot: "tg" = timestamptz, "ngay" = date)
QUY_TAC = [
    ("exam_history", "created_at", 183, "tg"),
    ("bai_giao", "tao_luc", 183, "tg"),
    ("luot_lam_bai", "bat_dau", 30, "tg"),
    ("gia_su_hoi_dap", "created_at", 30, "tg"),
    ("gia_su_luot", "ngay", 3, "ngay"),
    ("phan_tich_luot", "ngay", 3, "ngay"),
]


def moc_cat(so_ngay: int, kieu: str, bay_gio: datetime.datetime | None = None) -> str:
    """Moc thoi gian: dong CU HON moc nay bi xoa."""
    bay_gio = bay_gio or datetime.datetime.now(datetime.timezone.utc)
    moc = bay_gio - datetime.timedelta(days=so_ngay)
    return moc.date().isoformat() if kieu == "ngay" else moc.isoformat()


def _gio():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def don_dep(supabase, xoa_that: bool = False, bay_gio=None) -> dict:
    """Tra {bang: so_dong}. Che do thu: so dong SE xoa. Che do that: so dong da xoa (bang loi -> -1)."""
    kq = {}
    for bang, cot, so_ngay, kieu in QUY_TAC:
        moc = moc_cat(so_ngay, kieu, bay_gio)
        try:
            if bang == "bai_giao":
                _don_thu_muc_bai_giao(supabase, moc, xoa_that)
            if xoa_that:
                r = supabase.table(bang).delete().lt(cot, moc).execute()
                kq[bang] = len(r.data or [])
            else:
                r = supabase.table(bang).select(cot, count="exact").lt(cot, moc).limit(1).execute()
                kq[bang] = r.count or 0
        except Exception as e:
            print(f"[{_gio()}] LOI {bang}: {e}")
            kq[bang] = -1
    return kq


def _don_thu_muc_bai_giao(supabase, moc: str, xoa_that: bool) -> None:
    """Xoa thu muc data/bai_giao/<id>/ cua cac bai giao se bi xoa (cron cleanup_old_files khong dung toi thu muc nay)."""
    if not xoa_that:
        return
    r = supabase.table("bai_giao").select("thu_muc").lt("tao_luc", moc).execute()
    goc = (BASE_DIR / "data" / "bai_giao").resolve()
    for d in r.data or []:
        tm = d.get("thu_muc")
        if not tm:
            continue
        p = Path(tm).resolve()
        if goc in p.parents:                      # chi xoa ben trong data/bai_giao, khong bao gio xoa ngoai
            shutil.rmtree(p, ignore_errors=True)


def main(argv):
    xoa_that = "--xoa" in argv
    from app.core.supabase import supabase_admin as supabase  # noqa: E402  (service_role: khoa anon bi RLS chan)
    from app.services.history_service import don_de_mat_tep  # noqa: E402
    kq = don_dep(supabase, xoa_that)
    kq["de_da_sinh (de giao vien da mat tep)"] = don_de_mat_tep(xoa_that=xoa_that)
    nhan = "Da xoa" if xoa_that else "[THU - chua xoa] Se xoa"
    for bang, n in kq.items():
        print(f"[{_gio()}] {nhan} {n} dong o {bang}" if n >= 0 else f"[{_gio()}] {bang}: loi, xem tren")


if __name__ == "__main__":
    main(sys.argv[1:])
