"""API thời gian làm bài (đồng hồ đếm ngược). Quy tắc: claude/quyet_dinh_thoi_gian_lam_bai.md.
Giờ do SERVER giữ; trình duyệt chỉ hiển thị và tự nộp khi hết giờ."""
from fastapi import APIRouter, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.responses import JSONResponse

from app.core.deps import get_current_user
from app.services import thoi_gian_service as svc

router = APIRouter()


@router.post("/api/thoi-gian/bat-dau")
async def bat_dau(request: Request):
    user = get_current_user(request)
    if user is None:
        return JSONResponse({"success": False, "message": "Chưa đăng nhập."}, status_code=401)
    try:
        d = await request.json()
    except Exception:
        d = {}
    de_id = str(d.get("de_id") or "") if isinstance(d, dict) else ""
    if not de_id:
        return JSONResponse({"success": False, "message": "Thiếu de_id."}, status_code=400)
    from app.services import bai_giao_service
    if await run_in_threadpool(bai_giao_service.bai_khoa_cua_hoc_sinh, de_id, user.id):   # bài giao đã khoá (13/12/2026)
        return JSONResponse({"success": False, "message": "Bài này đã hết thời gian làm bài."}, status_code=403)
    kq = await run_in_threadpool(svc.bat_dau_luot, user.id, de_id)
    return {"success": kq is not None, "data": kq}


@router.get("/api/thoi-gian/con-lai/{luot_id}")
async def con_lai(request: Request, luot_id: str):
    user = get_current_user(request)
    if user is None:
        return JSONResponse({"success": False, "message": "Chưa đăng nhập."}, status_code=401)
    kq = await run_in_threadpool(svc.con_lai, user.id, luot_id)
    return {"success": kq is not None, "data": kq}
