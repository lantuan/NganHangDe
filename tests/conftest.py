# -*- coding: utf-8 -*-
"""Các test tính toán đọc đề theo LỜI VĂN GỐC nên tắt lớp đổi câu dẫn dùng chung (cô Lan 29/12/2026).
Riêng test_cach_hoi_chung.py tự bật lại để kiểm chính lớp này."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "data" / "python_bank"))
import cach_hoi_chung  # noqa: E402


@pytest.fixture(autouse=True)
def _loi_van_goc_chuong_cu(monkeypatch):
    monkeypatch.setattr(cach_hoi_chung, "BAT", False)
