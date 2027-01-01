"""Trang Hướng dẫn phải khớp với code đang chạy (cô Lan 31/12/2026: tránh hướng dẫn cũ, làm sai hướng).

Đổi một con số trong code (lượt hỏi, thời gian làm bài, chương có bản tiếng Anh...) mà quên sửa trang
/huong-dan và docs/30_HUONG_DAN_SU_DUNG.md thì test này báo lỗi.
"""
import re
from pathlib import Path

from app.core import config
from app.services import i18n_service, phan_tich_service, thoi_gian_logic as tg

GOC = Path(__file__).resolve().parents[1]
WEB = (GOC / "app/templates/huong_dan.html").read_text(encoding="utf-8")
WEB_CHU = " ".join(re.sub(r"<[^>]+>", "", WEB).split())
SO_TAY = (GOC / "docs/30_HUONG_DAN_SU_DUNG.md").read_text(encoding="utf-8").replace("**", "")


def _ca_hai_co(cau: str):
    assert cau in WEB_CHU, "Trang /huong-dan thieu: " + cau
    assert cau in SO_TAY, "docs/30 thieu: " + cau


def _mac_dinh(ten: str) -> int:
    """Số mặc định ghi trong config.py (không lấy .env của máy đang chạy test)."""
    m = re.search(r'%s = _so_nguyen_moi_truong\("%s", (\d+)\)' % (ten, ten),
                  Path(config.__file__).read_text(encoding="utf-8"))
    return int(m.group(1))


def test_han_muc():
    _ca_hai_co("%d lượt hỏi mỗi ngày" % _mac_dinh("GIA_SU_LUOT_MOI_NGAY"))
    _ca_hai_co("mặc định %d, tính chung" % _mac_dinh("GIA_SU_LUOT_MOI_NGAY"))
    _ca_hai_co("%d đề luyện tập mỗi ngày" % _mac_dinh("LUYEN_TAP_HS_MOI_NGAY"))
    _ca_hai_co("đề %d câu đúng phần em còn yếu" % _mac_dinh("LUYEN_TAP_SO_CAU_MAC_DINH"))
    _ca_hai_co("AI giải thích lại nhận xét, %d lượt mỗi ngày" % _mac_dinh("HOI_AI_HS_MOI_NGAY"))
    _ca_hai_co("tối đa %d đề mỗi ngày" % _mac_dinh("LUYEN_TAP_GV_MOI_NGAY"))


def test_thoi_gian_lam_bai():
    _ca_hai_co("đề hệ số 1 là %d phút" % tg.PHUT_HE_SO_1)
    _ca_hai_co("đề hệ số 2–3 và đề chẩn đoán là %d phút" % tg.PHUT_HE_SO_2_3)
    assert tg.PHUT_CHAN_DOAN == tg.PHUT_HE_SO_2_3
    _ca_hai_co("thời gian còn lại + %d phút" % (tg.GIAY_CONG_THEM // 60))
    _ca_hai_co("(em bấm nộp, hoặc hết giờ web tự nộp): lượt mới có đủ thời gian gốc")


def test_pham_vi_tieng_anh():
    pham_vi = i18n_service.chuong_co_ban_tieng_anh()
    assert list(pham_vi) == [10], "Da co ban Anh lop khac: sua lai cau pham vi trong huong dan"
    _ca_hai_co("Lớp 10, Chương %d–%d" % (pham_vi[10][0], pham_vi[10][-1]))


def test_nguong_nang_luc():
    assert (phan_tich_service.NGUONG_YEU, phan_tich_service.NGUONG_VUNG) == (0.5, 0.75)
    _ca_hai_co("đúng dưới 50% là Yếu, từ 50% đến dưới 75% là Cần củng cố, từ 75% là Vững")


def test_khong_con_cau_cu():
    for cu in ("Chương 1–4", "20 lượt", "Đánh giá học lực và ra đề theo năng lực đang xây dựng"):
        assert cu not in WEB_CHU and cu not in SO_TAY, cu
