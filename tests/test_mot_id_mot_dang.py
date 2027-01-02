# -*- coding: utf-8 -*-
r"""Moi ID mapping chi duoc ung voi MOT dang cau hoi.

Co Lan 29/09/2026, sau khi soi de that: "da liet ke thi liet ke het. da
tap nay la con tap kia, co phan tu thuoc tap con... thi tat ca cung deu
giong nhau. chi cho chay chu so khac chu."

Boi canh: mot ID mapping co the co nhieu ham Python `_01`, `_02`, `_03`.
exam_assembler_service.py cap cho MOI MA DE mot bo used_variants rieng,
nen hai ma de cua cung mot bai thi co the roi vao hai ham khac nhau -
dieu do CHI chap nhan duoc neu cac ham ay ra CUNG MOT DANG, khac nhau
moi con so.

Truoc khi sua, ID L10_C1_B2_NB017_MC_B co ba ham ba dang khac han:
  _01 dem khang dinh sai tren tap SO,
  _02 dem khang dinh sai nhung viet bang CHU chua he dinh nghia trong de
      (hoc sinh khong the lam duoc),
  _03 hoi quan he phan tu - tap con giua hai tap long nhau.
Sau ma de cua cung mot bai thi ra ba kieu cau 3, lech han muc do.

Bai kiem tra nay KHONG cam co nhieu ham. No chi giu mot DANH SACH TRANG
cac ID duoc phep co nhieu ham - nhung ID ma ca hai ham deu ra dung mot
dang. Them ham thu hai cho mot ID khac la bai kiem tra do ngay, buoc
nguoi sua phai dung lai ma can nhac: tach ID rieng hay la giu chung.
"""
import collections
import json
import re
from pathlib import Path

GOC = Path(__file__).resolve().parents[1]

# ID duoc phep co nhieu ham - da soi tay, cac ham deu CUNG dang, chi khac
# ngu lieu/con so (co Lan xem lai 29/09/2026).
CHO_PHEP_NHIEU_HAM = {
    # 22/12/2026 (de CK1 Toan 10): VD061_TL_B _01 tim N de vuong goc, _02 cho N chung minh vuong goc roi tinh BN;
    # VD036_SA_B _01 qua dam lay (tinh canh doi dien goc cho truoc), _02 dao giua ho (phai tim goc C truoc, co hinh)
    "L10_C4_B11_VD061_TL_B",
    "L10_C3_B6_VD036_SA_B",
    # NB064_MC_A (22/12/2026): _01 hoi "a gan dung cua so dung a ngang", _02 dao vai "so dung a ngang co so gan dung a" (cung dang; de chi nhan MOT trong hai)
    "L10_C5_B12_NB064_MC_A",
    # TH058_VD061_TL_A (20/12/2026): _01 tam giac deu co trong tam G, _02 hinh chu nhat co tam O (cung dang, khac loi dan)
    "L10_C4_TH058_VD061_TL_A",
    # TH046_B (22/11/2026): _01 tim k, _02 tim tham so m de ba diem thang hang (cung dang, hoi nguoc)
    "L10_C4_B9_TH046_MC_B",
    "L10_C4_B9_TH046_SA_B",
    # Cong Troi + cong vien Le Thi Rieng (co Lan 13/10/2026): cung dang dien tich vung dat tu giac (Heron hai lan); _01 Cong Troi, _02 cong vien, _03 khu vuc ranh mo
    # TL_I tu 22/10/2026: _01 Cong Troi, _02 Le Thi Rieng tren anh chup ban do that (luc giac, Heron bon lan), _04 Pac Bo
    "L10_C3_B6_VD036_MC_J",
    "L10_C3_B6_VD036_SA_J",
    "L10_C3_B6_VD036_TL_I",
    # bai toan Truong Son (co Lan 13/10/2026): 5 boi canh = 5 bien the cung dang (tram bom / ban do dich vi tri / phuong vi / ong vong / rung chay)
    "L10_C3_B6_VD036_MC_U",   # hoi nhu y a) VD cua 5 boi canh
    "L10_C3_B6_VD036_MC_V",   # hoi nhu y b) VDC cua 5 boi canh
    "L10_C3_B6_VD036_SA_U",   # nhu MC_U (tra loi ngan)
    "L10_C3_B6_VD036_SA_V",   # nhu MC_V (tra loi ngan)
    "L10_C3_B6_VD036_TL_N",   # tu luan a) VD b) VDC cua 5 boi canh
    "L10_C1_B1_NB010_MC_A",   # ca hai deu: phat bieu menh de dao
    "L10_C1_B1_NB015_MC_A",   # ca hai deu: dieu kien can va du
    # tu giao an Bai 1 (Menh de):
    "L10_C1_B1_NB001_MC_A",   # danh sach co dinh / co menh de chua bien va menh de so
    "L10_C1_B1_TH003_MC_A",   # menh de hinh hoc co dinh / menh de so / thay gia tri vao P(x)
    "L10_C1_B1_TH003_TL_A",   # menh de dao voi |x| / viet bang ki hieu roi xet dung sai
    "L10_C1_B1_TH003_TL_B",   # phu dinh menh de luong tu / phu dinh menh de ve so
    "L10_C1_B1_VD014_MC_B",   # thay gia tri vao P(x) / dem n de 2^n + k nguyen to
    "L10_C1_TF_A",            # day so n / menh de voi moi x, x^2 + 2px + q > 0
    # menh de chua bien 4 muc (co Lan 04/10/2026):
    "L10_C1_B1_TH003_MC_D",   # chon x lam menh de dung/sai: x^2, |x|, ... / sin x, cos x, tan x
    # ban tra loi ngan SA bo sung 15/10/2026 (co Lan): cung dang voi MC cung chu, cac ham chi khac cach sinh so/boi canh
    "L10_C1_B1_TH003_SA_D",   # nhu TH003_MC_D: dem so x lam menh de dung/sai: x^2, |x|, ... / sin x, cos x, tan x
    "L10_C1_B1_VD014_SA_D",   # nhu VD014_MC_D: dem so m de menh de keo theo chua forall dung (so thuc / chia het)
    "L10_C1_B2_NB017_SA_H",   # nhu NB017_MC_H: dem so tap rong trong bon tap (tinh chat dac trung / mo ta bang loi)
    "L10_C1_B2_TH018_SA_B",   # nhu TH018_MC_B: hoi so phan tu cua ket qua phep toan tap hop (liet ke / phan bu / xac dinh lai tap)
    "L10_C1_B1_VD014_MC_F",   # dem k: |px+q| = mk+c co nghiem / hai nghiem / vo nghiem
    "L10_C1_B1_VD014_SA_F",   # nhu tren (tra loi ngan)
    "L10_C1_B1_VD014_MC_G",   # dem k: x^2 + bx + k = 0 co nghiem / vo nghiem (Delta)
    "L10_C1_B1_VD014_SA_G",   # nhu tren (tra loi ngan)
    # tu giao an Bai 2 (Tap hop):
    "L10_C1_B2_TH018_MC_B",   # phep toan liet ke / M nhieu phan tu nhat, M con A va M con B
    "L10_C1_B2_VD021_SA_A",   # tham so de hop, giao thoa dieu kien / dem m de A giao B = A
    "L10_C1_TF_B",            # khoang va tap liet ke / A = {x | (x + k)/(x - c) nguyen}
    # tu giao an Bai 3 (Cac phep toan tren tap hop):
    "L10_C1_B2_TH021_MC_A",   # phan bu cua mot khoang / giao-hop-hieu-bu hai khoang (co dang {x | ...})
    "L10_C1_B2_VD021_MC_A",   # dem m nguyen / dieu kien cua m (hop = R, giao rong, giao khac rong)
    "L10_C1_B2_VD020_SA_A",   # khong thuoc nao / moi nguoi thuoc it nhat mot -> ca hai / chi thuoc A (kho boi canh)
    "L10_C1_B2_VD020_MC_A",   # khong thuoc nao / tim tong so / it nhat mot / tim so thuoc ca hai (kho boi canh)
    # tu de on tap cuoi chuong 1:
    # tu bai tap trac nghiem Bai 3 chuong 2 (BPT bac nhat hai an):
    "L10_C2_B3_TH024_MC_B",   # chon diem thuoc mien nghiem / cho diem, chon bat phuong trinh
    "L10_C2_B3_NB025_MC_A",   # tien - gio cong - khoi luong / protein, cuoc goi, lam them, thue xe
    "L10_C2_TF_A",            # ax + by <= c dem diem nguyen / diem tren bo / mien nghiem mo ta bang loi
    "L10_C2_B3_NB022_MC_A",   # ca hai deu: nhan biet bat phuong trinh bac nhat hai an
    "L10_C2_B3_TH024_MC_A",   # ca hai deu: hinh nao bieu dien mien nghiem
    "L10_C3_B6_TH032_MC_A",   # ca hai deu: dinh li cosin tinh canh con lai
    # Bien the _02, _03 (co Lan yeu cau 29/09/2026: cung dang theo mapping,
    # khac loi dan / kieu cau):
    "L10_C2_B4_NB026_MC_A",   # he nao LA / he nao KHONG PHAI / ghep bpt khuyet an
    "L10_C4_B10_NB049_MC_A",  # xi+yj -> toa do / toa do -> xi+yj / thieu, dao hang tu
    "L10_C4_B11_NB057_MC_A",  # chung diem dau: tam giac deu / hinh vuong / cung-nguoc huong
    "L10_C4_B11_TH057_MC_A",  # khong chung diem dau: tam giac deu / hinh vuong
    "L10_C4_B11_TH057_MC_B",  # chung diem cuoi: tam giac deu / hinh vuong
    "L10_C4_B7_NB037_MC_A",   # chon khang dinh cung phuong/cung huong theo hinh co dinh / theo kho hinh xoay vong / _03 diem thang hang theo thu tu
    "L10_C4_B7_NB037_SA_A",   # _01 dem cap trong hinh, _02 diem thang hang theo thu tu
    "L10_C4_B7_NB037_MC_E",   # _01 dien khuyet dinh nghia, _02 ki hieu / diem dau / diem cuoi / do dai
    "L10_C4_B7_VD039_MC_B",   # _01 doc hinh tinh ti so trong luong rieng, _02 chon hinh dung theo tinh huong
    # Bai 8 bo sung theo cau mau co Lan (16/10/2026): _01 cu, _02 "khang dinh nao dung" - cung dang, cung quy tac
    "L10_C4_B8_VD040_MC_C",   # _01 keo vat len doc (phao/xe hang/go), _02-_04 keo phao Dien Bien Phu: bo sung nguoi, day xien, keo phao ra
    "L10_C4_B8_VD040_SA_C",   # nhu MC_C
    "L10_C4_B8_TH040_MC_A",   # quy tac ba diem: _01 XY + YZ = ?, _02 UV = UW + WV (nhieu tron tong/hieu)
    "L10_C4_B8_TH041_MC_A",   # quy tac tru: _01 OX - OY = ?, _02 UV = WV - WU (nhieu tron tong/hieu)
    "L10_C4_B8_TH040_MC_B",   # quy tac hinh binh hanh: _01 co hinh, dinh A; _02 dinh ngau nhien, cung ve phai
    "L10_C4_B11_VD060_MC_A",  # tong hop luc: _01 goc 60 do so nguyen, _02 goc bat ki (lam tron hang phan muoi)
    "L10_C4_B11_VD060_SA_A",  # nhu tren (tra loi ngan)
    "L10_C4_B8_VD040_MC_A",   # tap hop diem: _01 ra duong trung truc, _02 ra duong tron (co Lan 16/10/2026)
    "L10_C4_B7_NB038_MC_A",   # chon dang thuc vecto bang nhau dung (sai) theo hinh co dinh / theo kho hinh
    "L10_C5_B14_NB085_MC_A",  # khang dinh dung / khang dinh sai / tinh huong can thong ke
    "L10_C1_B1_VD014_MC_A",   # tham so k: voi moi x dung / ton tai x dung / voi moi x sai
    "L10_C1_B1_VD014_SA_A",   # nhu MC_A, tra loi ngan
    "L10_C1_B1_VD014_TL_A",   # keo theo + menh de dao: chia het / hinh hoc / so thuc
    "L10_C2_B4_VD028_MC_A",   # GTLN-NN tu he / diem dat GTLN / mien cho bang hinh
    # chuong 2 - cac kich ban thuc tien VD028 (co Lan: 'xu ly het' 11/10/2026; mapping Dang mo ta ca kich ban):
    "L10_C2_B3_NB025_MC_B",   # pha che: BPT ve luong duong / nuoc / huong lieu (cung kich ban, doi dai luong)
    "L10_C2_B3_NB025_MC_C",   # tinh huong thuc tien: lap bat phuong trinh cua dieu kien thu 1 / 2 / 3 (cung kich ban, doi dieu kien)
    "L10_C2_B3_NB025_MC_D",   # tinh huong thuc tien: lap bat phuong trinh cua dieu kien thu 1 / 2 / 3 (cung kich ban, doi dieu kien)
    "L10_C2_B3_NB025_MC_E",   # tinh huong thuc tien: lap bat phuong trinh cua dieu kien thu 1 / 2 / 3 (cung kich ban, doi dieu kien)
    "L10_C2_B4_VD028_MC_B",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_B",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_C",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_C",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_D",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_D",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_E",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_E",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_F",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_F",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_G",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_G",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_H",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_H",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_I",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_I",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_J",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_J",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_MC_K",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_K",   # cung kich ban thuc tien/ham muc tieu: chon he / chon phuong an / gia tri (mapping ghi dang tong the)
    "L10_C2_B4_VD028_SA_A",   # GTLN tu he / tu hinh / GTNN mien khong bi chan
    "L10_C2_B4_VD028_TL_A",   # cho san he / tu lap he (lai lon nhat) / chi phi nho nhat
    "L10_C3_B6_VD036_SA_A",   # vat can: dam lay / duong ham-ho-nha (cosin) / ben kia song (sin)
    "L10_C3_B6_VD036_SA_Z",   # dien tich manh dat: Heron / hai canh-goc xen giua / tu giac = 2 Heron
    # tu giao an Bai 5 cua co Lan (29/09/2026):
    "L10_C3_B5_NB029_MC_A",   # mot gia tri goc dac biet / bieu thuc nhieu gia tri / tong-hieu hai gia tri co can
    "L10_C3_B5_NB029_MC_E",   # dau mot gia tri / dau tich-thuong hai gia tri (goc tu)
    "L10_C3_B5_NB029_MC_G",   # dau mot gia tri -> khoang / dau mot tich -> loai goc
    "L10_C3_B5_TH031_MC_A",   # hai goc bu nhau / trong tam giac (B + C = 180 - A)
    "L10_C3_B5_TH031_SA_E",   # he thuc co ban + goc bu / tong binh phuong goc phu nhau
    "L10_C3_TF_A",            # alpha dac biet / sin alpha = bo ba Pythagore / sin hoac cos co can thuc
    # tu bai tap trac nghiem Bai 5 (30/09/2026):
    "L10_C3_B5_TH031_MC_B",   # M doi xung N qua Oy: toa do bang chu / so do goc xOM
    "L10_C3_TF_D",            # M cho bang toa do thap phan / cho bang so do goc (co hinh, dien tich MAN)
    # 10 dang moi Bai 5, _02 hoi theo cach khac cung don vi kien thuc (co Lan 30/09/2026):
    "L10_C3_B5_NB029_MC_H",   # dang thuc dung/sai cua mot goc / gia tri nao bang so cho truoc
    "L10_C3_B5_NB029_SA_J",   # biet goc tinh toa do / biet toa do tim goc
    "L10_C3_B5_TH030_MC_D",   # sin + cos -> sin.cos / sin.cos -> (sin +- cos)^2, sin^4 + cos^4
    "L10_C3_B5_TH030_SA_D",   # 15/10/2026 gop SA_E, SA_F: _01 sin +- cos -> sin.cos / _02-_04 sin.cos -> (sin+cos)^2, (sin-cos)^2, sin^4 + cos^4 (cung dang MC_D)
    "L10_C3_B5_TH030_SA_N",   # cos -> dien tich AOM / dien tich AOM -> cos
    "L10_C3_B5_TH031_MC_C",   # tich sin cos goc dac biet / goc le phai dung phu-bu
    "L10_C3_B5_TH031_SA_C",   # cho alpha + beta / trong tam giac; 15/10/2026 them _03, _04 (truoc la SA_A: rut gon goc bu / tam giac biet hai goc)
    "L10_C3_B5_TH031_MC_D",   # dang thuc giua hai goc dac biet / suy ra gia tri gan dung
    "L10_C3_B5_TH031_MC_E",   # chon cong thuc dung-sai / rut gon bieu thuc
    "L10_C3_B5_TH031_MC_F",   # biet so do goc / biet sin-cos phan so
    "L10_C3_B5_TH031_MC_G",   # cho alpha tim 180 - alpha / cho 180 - alpha tim alpha
    "L10_C3_B5_TH031_MC_H",   # cho alpha tim 90 - alpha / nguoc lai
    "L10_C3_B5_TH031_MC_I",   # hinh goc bet / hinh goc vuong
    "L10_C3_B5_TH031_SA_G",   # goc bu so thap phan: xuoi / nguoc
    "L10_C3_B5_TH031_SA_H",   # goc phu so thap phan: xuoi / nguoc
    "L10_C3_B5_TH031_SA_I",   # hinh goc bet / goc vuong, so thap phan
    "L10_C3_TH031_TH033_TL_A",   # tam giac sin(A + B) -> R / tam giac vuong -> canh
    "L10_C3_TF_F",            # goc tu-nhon (dau) / so do goc (tinh gia tri)
    "L10_C1_B2_VD020_TL_A",   # it nhat mot / khong thuoc nao  -  biet so khong thuoc, tinh ca hai, chi A (kho boi canh)
    # VD cua bai 1 chuong 1 (chi co mot don vi VD014), 30/09/2026:
    "L10_C1_B1_VD014_SA_B",   # dem so menh de dung / dem n lam keo theo sai
    "L10_C1_B2_NB017_MC_A",   # tinh chat -> liet ke / liet ke -> tinh chat / a thuoc A khong
    "L10_C1_B2_NB017_SA_A",   # dem so phan tu / tong cac phan tu / {f(k)} va phuong trinh tich bac hai
    "L10_C1_B2_NB017_MC_H",   # tap rong cho boi tinh chat / mo ta bang loi
    "L10_C1_B2_NB017_MC_J",   # dem tap con / dem tap X thoa A con X con B
    "L10_C1_B2_NB017_MC_K",   # chon cap tap bang nhau / tim phan tu de hai tap bang nhau
    "L10_C1_B2_NB017_MC_M",   # chuoi bao ham tap so / tap hinh hoc
    "L10_C1_B2_TH018_MC_C",   # tap boi / tap uoc
    "L10_C1_B1_VD014_MC_D",   # keo theo tren R co tham so / keo theo chia het
    "L10_C1_B1_VD014_TL_B",   # phu dinh menh de voi moi (bat dang thuc) / ton tai (chia het)
    # tu bai tap trac nghiem Bai 6 (30/09/2026), _02 hoi theo cach khac:
    "L10_C3_B6_VD036_MC_B",   # qua dam lay (canh doi dien goc) / ve tinh (canh ke)
    "L10_C3_B6_NB032_MC_A",   # he thuc bang chu / he thuc da thay so
    "L10_C3_B6_TH034_MC_D",   # cho so do goc / cho cos goc
    "L10_C3_B6_TH034_MC_E",   # Heron roi r / Heron roi R
    "L10_C3_B6_TH034_MC_F",   # hai canh + goc xen / ba canh
    "L10_C3_B6_VD036_SA_C",   # biet thoi gian tinh khoang cach / nguoc lai
    "L10_C3_B6_VD036_SA_D",   # hai dang / cay (AH, HB) / ang-ten tren noc nha
    "L10_C3_B6_VD036_SA_X",   # quang duong con lai / dien tich tu giac
    "L10_C3_TF_G",            # cho doan len doc / cho do cao doc
    "L10_C3_TF_H",            # BC = CD, hai goc / goc A va bon canh
    # tu giao an Bai 6:
    "L10_C3_B6_TH032_MC_A",   # (da co 2) + cos A cho bang phan so
    "L10_C3_B6_TH033_MC_A",   # biet mot canh hai goc / noi tiep duong tron R, tinh canh goc thu ba
    "L10_C3_B6_TH033_SA_B",   # R tu mot canh va goc doi / R cua tam giac vuong (bo Pythagore)
    "L10_C3_B6_TH034_TL_A",   # Heron roi r / Heron roi R va h_a
    "L10_C3_B6_TH035_MC_C",   # nhon-vuong-tu / vuong tai dinh nao
    "L10_C3_TF_B",            # goc dac biet / cos A phan so
    "L10_C3_TF_E",            # Heron S-R-r / tam giac vuong co goc 30-60
    "L10_C3_B6_VD036_TL_C",   # canh con lai + dien tich / rao dat: chu vi, chi phi, dien tich
    "L10_C3_B6_TH032_TL_A",   # canh thu ba + cos: goc dac biet / cos A phan so
    "L10_C3_B6_TH032_MC_B",   # biet ba canh tinh cos mot goc / cos goc lon nhat
    "L10_C3_B6_TH032_MC_D",   # he thuc canh -> goc: dang khai trien / dang tich
    "L10_C3_B6_TH033_TL_A",   # cho A, B / cho B, C (tu tinh A) roi dinh li sin
    "L10_C1_B1_TH014_MC_D",   # _01 menh de va menh de dao, _02 menh de tuong duong
    "L10_C1_B1_TH014_MC_G",   # _01 cho san dung/sai, _02 menh de cu the
    "L10_C1_B1_TH014_SA_G",   # _01 cho san dung/sai, _02 menh de cu the
    "L10_C1_B1_TH014_MC_C",   # chia het: _01 keo theo/tuong duong, _02 menh de dao dung, _03 menh de nao la dinh li
    "L10_C1_B1_TH014_MC_E",   # tu giac: _01 keo theo/tuong duong, _02 menh de dao dung, _03 menh de nao la dinh li
    "L10_C1_B1_TH014_MC_H",   # tam giac: _01 keo theo/tuong duong, _02 menh de dao dung, _03 menh de nao la dinh li
    "L10_C1_B1_TH014_MC_I",   # so thuc: _01 keo theo/tuong duong, _02 menh de dao dung, _03 menh de nao la dinh li
    "L10_C3_TF_C",            # tau hai chang: van toc-thoi gian / quang duong + huong la ban
    "L10_C3_B6_NB032_MC_B",   # cong thuc trung tuyen: chon dung / chon sai
    "L10_C3_B6_NB034_MC_A",   # cong thuc dien tich, R, r: chon dung / chon sai (21/10/2026 gop NB034_MC_B_02 cu)
    "L10_C3_B6_TH035_MC_D",   # tam giac nho: trung tuyen / phan giac
    "L10_C3_B6_TH035_SA_D",   # tam giac nho: trung tuyen / phan giac
    "L10_C3_B5_VD030_MC_A",   # luyen tap them: bieu thuc dong bac, _01 cho tan, _02 cho cot
    "L10_C3_B5_VD030_MC_B",   # luyen tap them: _01 tan +- cot -> tan^2 + cot^2, _02 hoi nguoc
    "L10_C3_B5_VD030_MC_D",   # luyen tap them: thuan nhat bac hai, _01 cho tan, _02 cho cot
    "L10_C3_B5_VD030_MC_H",   # luyen tap them: _01 cho cos (0 < a < 180), _02 cho sin + goc nhon/tu
    "L10_C3_B5_VD031_MC_A",   # luyen tap them: _01 tich tan ghep phu, _02 tong cos ghep bu
    "L10_C3_B6_TH033_MC_D",   # hoi nguoc dinh li sin: _01 biet a va R, _02 he thuc k.a.sinB = b.can n
    "L10_C3_B6_TH033_MC_E",   # ti le canh = ti le sin: _01 chu vi, _02 ti so duong cao
    "L10_C3_B6_VD036_MC_P",   # duong tron qua 3 diem (VD): _01 dia co, _02 ho nuoc
    "L10_C3_B6_VD036_MC_Q",   # duong tron qua 3 diem (VDC): _01 dia co, _02 ho nuoc
    "L10_C3_B6_VD036_TL_K",   # duong tron qua 3 diem: _01 dia co, _02 ho nuoc
    "L10_C3_TF_O",            # duong tron qua 3 diem: _01 dia co, _02 ho nuoc
    "L10_C6_B16_TH097_MC_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_TH097_SA_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_MC_D",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_SA_D",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_MC_E",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_SA_E",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_MC_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B16_VD098_SA_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B17_TH100_MC_B",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B17_TH100_SA_B",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B17_TH100_MC_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B17_TH100_SA_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B18_TH105_MC_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B18_TH105_SA_C",  # 31/12/2026: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B23_VD130_MC_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B23_VD130_SA_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B23_VD130_MC_B",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B24_VD138_TL_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_TH139_MC_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_TH139_SA_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_TH140_MC_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_TH140_SA_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_VD141_MC_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_VD141_SA_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_B25_VD141_TL_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C8_VD130_VD138_TL_A",  # 01/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B26_TH150_SA_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B26_TH150_MC_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B26_NB147_MC_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B27_TH151_MC_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B27_TH151_SA_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B27_TH154_MC_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B27_TH154_SA_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_B27_VD155_MC_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_TH150_TH154_TL_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C9_TH151_TH152_TL_A",  # 02/01/2027: doi chieu SGK, SBT - cung dang, khac cach cho
    "L10_C6_B15_NB086_MC_A",  # 29/12/2026: tinh huong thuc te / cong thuc
    "L10_C6_B15_NB087_MC_A",  # 29/12/2026: hai dieu kien / mot dieu kien
    "L10_C6_B15_NB087_SA_A",  # 29/12/2026: dem so nguyen / tim dau mut m
    "L10_C6_B15_TH088_MC_A",  # 29/12/2026: cong thuc / bang / hai cong thuc
    "L10_C6_B15_TH088_SA_A",  # 29/12/2026: nhu MC_A
    "L10_C6_B15_TH090_MC_A",  # 29/12/2026: chon khang dinh / chon khoang
    "L10_C6_B15_TH090_SA_A",  # 29/12/2026: tong do dai / tinh a + b
    "L10_C6_B15_TH091_MC_A",  # 29/12/2026: gia tri / vi tri x
    "L10_C6_B15_TH091_SA_A",  # 29/12/2026: nhu MC_A
    "L10_C6_B15_VD092_MC_A",  # 29/12/2026: cuoc dien thoai / tien taxi
    "L10_C6_B15_VD092_SA_A",  # 29/12/2026: nhu MC_A
    "L10_C6_B16_NB096_MC_A",  # 29/12/2026: _02 hoi nguoc: parabol nao co truc doi xung x = k
    "L10_C6_B16_NB096_SA_A",  # 29/12/2026: _02 tung do dinh
    "L10_C6_B16_TH093_MC_A",  # 29/12/2026: _02 dien o trong m trong bang
    "L10_C6_B16_TH093_SA_A",  # 29/12/2026: _02 dien o trong m trong bang
    "L10_C6_B16_TH094_MC_A",  # 29/12/2026: _02 cho bang bien thien chon ham so
    "L10_C6_B16_TH094_SA_A",  # 29/12/2026: _02 cho bang bien thien va a, tim b
    "L10_C6_B16_TH095_MC_A",  # 29/12/2026: _02 cho cong thuc, chon mot trong bon hinh
    "L10_C6_B16_TH097_MC_A",  # 29/12/2026: _02 khoang dong bien, nghich bien tu do thi; _03 dau cua a va c
    "L10_C6_B16_TH097_SA_A",  # 29/12/2026: _02 dau mut m cua khoang don dieu tu do thi
    "L10_C6_B16_VD098_MC_A",  # 29/12/2026: _02 cau treo; _03 cong parabol hoi nguoc chieu cao
    "L10_C6_B16_VD098_SA_A",  # 29/12/2026: _02 cau treo; _03 cong parabol hoi nguoc chieu cao
    "L10_C6_B17_NB099_MC_A",  # 29/12/2026: _02 doc he so a, b, c; _03 dieu kien cua m
    "L10_C6_B17_TH100_MC_A",  # 29/12/2026: _02 tam thuc luon duong (luon am); _03 cho bang xet dau chon tam thuc
    "L10_C6_B17_TH100_SA_A",  # 29/12/2026: _02 am (duong) tren (m; n), tinh n - m
    "L10_C6_B17_TH101_MC_A",  # 29/12/2026: _02 vo nghiem / tap nghiem R; _03 phai chuyen ve
    "L10_C6_B17_TH101_SA_A",  # 29/12/2026: _02 nghiem nguyen lon nhat, nho nhat; _03 phai chuyen ve
    "L10_C6_B17_TH102_MC_A",  # 29/12/2026: _02 do thi co luoi, khong cho cong thuc; _03 parabol tiep xuc hoac khong cat Ox
    "L10_C6_B17_TH102_SA_A",  # 29/12/2026: _02 do thi co luoi, khong cho cong thuc
    "L10_C6_B18_TH104_MC_A",  # 29/12/2026: _02 hai ve deu la tam thuc bac hai; _03 so nghiem
    "L10_C6_B18_TH104_SA_A",  # 29/12/2026: _02 nghiem lon nhat; _03 so nghiem
    "L10_C6_B18_TH105_MC_A",  # 29/12/2026: _02 phai chuyen ve; _03 so nghiem
    "L10_C6_B18_TH105_SA_A",  # 29/12/2026: _02 phai chuyen ve
    "L10_C6_B16_VD098_MC_B",  # 29/12/2026: rao vuon / do cao qua bong
    "L10_C6_B16_VD098_SA_B",  # 29/12/2026: rao vuon / do cao qua bong
    "L10_C6_B16_VD098_TL_B",  # 29/12/2026: gia ve / rao vuon
    "L10_C7_B19_TH107_MC_A",  # 29/12/2026: _02 biet vecto chi phuong
    "L10_C7_B19_TH107_MC_B",  # 29/12/2026: _02 phuong trinh tham so, _03 hai diem tren hai truc
    "L10_C7_B19_TH108_MC_A",  # 29/12/2026: _02 tu phuong trinh tong quat ve ham so
    "L10_C7_B20_TH109_MC_A",  # 29/12/2026: _02 chon duong thang song song, vuong goc
    "L10_C7_B20_TH110_MC_A",  # 29/12/2026: _02 duong thang cho boi phuong trinh tham so
    "L10_C7_B20_TH110_SA_A",  # 29/12/2026: _02 duong thang cho boi phuong trinh tham so
    "L10_C7_B20_TH111_MC_A",  # 29/12/2026: _02 he so bat ki
    "L10_C7_B20_TH111_SA_A",  # 29/12/2026: _02 he so bat ki
    "L10_C7_B21_TH115_MC_A",  # 29/12/2026: _02 dang binh phuong
    "L10_C7_B21_TH115_SA_A",  # 29/12/2026: _02 tinh a + b + R
    "L10_C7_B21_TH116_MC_A",  # 29/12/2026: _02 duong tron o dang khai trien
    "L10_C7_B21_VD113_MC_A",  # 29/12/2026: _02 qua goc toa do va hai diem tren hai truc
    "L10_C7_B21_VD117_MC_A",  # 29/12/2026: _01 may bay mo hinh (thay bai ve tinh), _02 vong du quay
    "L10_C7_B22_NB118_MC_A",  # 29/12/2026: _02 co so lieu cu the
    "L10_C7_B22_NB119_MC_A",  # 29/12/2026: _02 phan biet phuong trinh gan giong nhau
    "L10_C7_B22_TH120_MC_A",  # 29/12/2026: _02 dinh va tieu diem, _03 truc lon va tieu cu
    "L10_C7_B22_TH120_SA_A",  # 29/12/2026: _02 biet hai yeu to tim yeu to con lai
    "L10_C7_B22_TH121_MC_A",  # 29/12/2026: _02 dinh va tieu diem
    "L10_C7_B22_TH122_MC_A",  # 29/12/2026: _02 duong chuan, _03 di qua mot diem
    "L10_C7_B21_VD113_SA_A",  # 29/12/2026: _02 qua goc toa do va hai diem tren hai truc
    "L10_C7_B19_VD107_MC_B",  # 29/12/2026: _01 duong cao, _02 trung tuyen
    "L10_C7_B19_VD107_SA_B",  # 29/12/2026: _01 duong cao, _02 trung tuyen
    "L10_C7_B21_TH112_MC_A",  # 29/12/2026: _01 tam va ban kinh, _02 tam va mot diem, _03 duong kinh
    "L10_C7_B19_NB106_MC_C",  # 29/12/2026: _01 vecto phap tuyen, _02 vecto chi phuong
    "L10_C7_B19_NB106_SA_C",  # 29/12/2026: _01 vecto phap tuyen, _02 vecto chi phuong
    "L10_C7_B21_TH112_SA_A",  # 29/12/2026: _01 tam va ban kinh, _02 tam va mot diem, _03 duong kinh
    "L10_C7_B22_NB119_MC_B",  # 29/12/2026: _01 parabol, _02 elip va hypebol
    "L10_C7_B22_NB119_SA_B",  # 29/12/2026: _01 parabol, _02 elip va hypebol
    "L10_C6_B15_VD092_MC_B",  # cuoc dien thoai VDC: biet tien tim phut / hai goi / bac thang 3 muc
    "L10_C6_B15_VD092_SA_B",  # nhu MC_B (ban tra loi ngan)
    "L10_C6_B15_VD092_TL_B",  # a) ham tren mot khoang, b) dung ham tren tung khoang: hai goi / bac thang
    "L10_C3_B6_VD036_MC_C",   # tau doi huong / hai phuong tien cung xuat phat / cho quang duong, hoi AC (cau hoi huong VDC tach sang MC_M 01/10/2026)
    "L10_C3_B6_VD036_TL_D",   # doi huong 60 do / hai huong la ban bat ki / phuong dong roi E30S (cho quang duong)
    "L10_C3_B6_VD036_TL_A",   # hai goc nang 30-60 / ang-ten tren noc nha
    "L10_C3_B6_VD036_MC_D",   # hai goc nang tren mat dat / thap tren doi / dieu
    # giai tam giac phu ca Bai 5 va Bai 6 (co Lan 10/10/2026: gop thanh MOT ID, 15 bien the khac cach cho / cach hoi):
    "L10_C3_TF_T",            # _01-03 2 canh + goc (cos/sin/tan); _04-06 2 goc + canh; _07-09 3 canh; _10-11 canh-goc-duong cao; _12-13 trung tuyen; _14-15 phan giac
    # MC/SA/TL giai tam giac chuong 3 (co Lan 10/10/2026): moi ID = mot cach cho, cac bien the _01.._03 khac cach cho/cach hoi (cos/sin/tan, ...)
    "L10_C3_B5_NB029_MC_I",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH031_MC_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH031_SA_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH031_MC_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH031_SA_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH030_MC_H",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH030_SA_H",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH030_MC_I",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B5_TH030_SA_I",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_MC_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_SA_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_TL_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_MC_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_SA_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_TL_D",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_MC_M",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_SA_M",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_TL_E",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_MC_N",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_SA_N",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_MC_O",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH032_SA_O",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_MC_F",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_SA_F",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_TL_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_MC_G",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_SA_G",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH033_TL_D",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_MC_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_SA_K",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_TL_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_MC_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_SA_L",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_MC_M",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_SA_M",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_TL_D",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_MC_N",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH034_SA_N",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_MC_A",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_SA_A",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_TL_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_MC_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_SA_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_TL_A",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_MC_F",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_SA_F",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_TH035_TL_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_A",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_B",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_D",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_D",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_C",           # 3 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_E",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_E",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_D",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_F",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_F",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_E",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_MC_G",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_SA_G",           # 2 bien the: cung dang, khac cach cho / cach hoi
    "L10_C3_B6_VD032_TL_F",           # 2 bien the: cung dang, khac cach cho / cach hoi
    # Bai 5 (goc alpha): tu MOT gia tri luong giac tim MOT gia tri khac (co Lan 11/10/2026): moi ID = cho sin / cos / tan / cot, 3 bien the = 3 gia tri can tim
    "L10_C3_B5_TH030_MC_J",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_MC_K",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_MC_L",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_MC_M",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_SA_J",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_SA_K",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_SA_L",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_SA_M",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_TL_B",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_TL_C",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_TL_D",           # 3 bien the: cung dang, khac cach hoi
    "L10_C3_B5_TH030_TL_E",           # 3 bien the: cung dang, khac cach hoi
    "L10_C1_B1_NB007_MC_A",           # 15/10/2026 co Lan: gop A (toan) va B (thuc te) thanh 2 bien the 01, 02
    "L10_C1_B1_NB007_MC_C",           # 15/10/2026 co Lan: gop C (toan) va D (thuc te) thanh 2 bien the 01, 02
    "L10_C1_B1_NB007_SA_C",           # 15/10/2026: ban tra loi ngan cua MC_C, cung 2 bien the
    # ban MC/SA cung dang bo sung 15/10/2026 (co Lan: "ghep cac dang da thay giong, cung dang; cac dang thieu lam bo sung luon"):
    "L10_C3_B5_NB029_MC_J",   # nhu SA_J: biet goc tinh toa do / biet toa do tim goc
    "L10_C3_B5_TH030_MC_N",   # nhu SA_N: cos -> dien tich AOM / dien tich AOM -> cos
    "L10_C3_B6_TH032_SA_D",   # nhu MC_D: he thuc canh -> goc: dang khai trien / dang tich
    "L10_C3_B6_VD036_MC_Z",   # nhu SA_Z: dien tich manh dat Heron / hai canh-goc xen giua / tu giac = 2 Heron
    "L10_C3_B6_VD036_MC_X",   # nhu SA_X: quang duong con lai / dien tich tu giac
    "L10_C4_B11_NB057_SA_A",  # nhu MC_A_01, _02: tam giac deu / hinh vuong
    "L10_C4_B11_TH057_SA_A",  # nhu MC_A: tam giac deu / hinh vuong
    "L10_C4_B11_TH057_SA_B",  # nhu MC_B: tam giac deu / hinh vuong
    # L10_C4, L10_C5: bien the _02 sinh tu cau cua Ngan hang de co dinh (cung dang_id voi _01; cho co Lan duyet 09/12/2026)
    "L10_C4_B10_TH052_MC_B",
    "L10_C4_B11_TH058_MC_A",
    "L10_C4_B11_TH058_SA_A",
    "L10_C4_B11_TH059_MC_A",
    "L10_C4_B11_VD061_SA_A",
    "L10_C4_B8_TH040_MC_C",
    "L10_C4_B8_TH040_SA_C",
    "L10_C4_B9_TH048_MC_A",
    "L10_C5_B12_NB063_MC_A",
    "L10_C5_B12_TH069_MC_A",
    "L10_C5_B13_TH072_MC_A",
    "L10_C5_B13_TH074_SA_A",
    "L10_C5_B13_VD078_SA_A",
    "L10_C5_B14_TH081_MC_A",
    # L10_C5: bien the hoi khac di, tu bo de kiem tra chuong 5 ma 1009-1012 (cô Lan yeu cau 24/12/2026)
    "L10_C5_B13_TH074_MC_A",  # tim ba tu phan vi / biet Q1 hoac Q3, tim so lieu con thieu
    "L10_C5_B14_TH082_MC_A",  # tinh tu day so / tu tong binh phuong do lech
    "L10_C5_B14_TH082_SA_A",
    "L10_C5_B14_VD083_MC_A",  # hai day so / hai bieu do cot
    "L10_C5_B13_VD078_MC_A",  # dem cham tren truc / dem so nguyen trong doan
    "L10_C5_TF_A",            # cong tru nhan chia mau / doi so cau dung thanh so diem
    # L11_C4: bien the _02 sinh tu cau cua Ngan hang de co dinh (cung dang_id voi _01; cô Lan duyet 03/12/2026)
    "L11_C4_B10_NB048_MC_A",
    "L11_C4_B10_NB053_MC_A",
    "L11_C4_B10_TH049_MC_A",
    "L11_C4_B10_TH050_MC_A",
    "L11_C4_B10_TH051_MC_A",
    "L11_C4_B10_VD052_MC_A",
    "L11_C4_B10_VD052_SA_A",
    "L11_C4_B10_VD054_MC_A",
    "L11_C4_B11_NB055_MC_A",
    "L11_C4_B11_TH056_MC_A",
    "L11_C4_B11_VD057_MC_A",
    "L11_C4_B11_VD057_SA_A",
    "L11_C4_B12_TH059_MC_A",
    "L11_C4_B12_VD061_MC_A",
    "L11_C4_B12_VD061_SA_A",
    "L11_C4_B13_NB062_MC_A",
    "L11_C4_B13_TH064_MC_A",
    "L11_C4_B13_TH065_SA_A",
    "L11_C4_B13_TH066_MC_A",
    "L11_C4_B13_VD067_MC_A",
    "L11_C4_B13_VD067_SA_A",
    "L11_C4_B14_NB068_MC_A",
    "L11_C4_B14_TH069_MC_A",
    "L11_C4_B14_TH070_MC_A",
    "L11_C4_B14_VD071_MC_A",
    "L11_C4_B14_VD071_SA_A",
}


def _dem_ham_theo_id():
    dem = collections.Counter()
    for p in sorted((GOC / "data" / "python_bank").rglob("L1*_C*.py")):
        txt = p.read_text(encoding="utf-8")
        for m in re.finditer(r"^def (L\d+_C\d+\w*?)_\d\d\(", txt, re.M):
            dem[m.group(1)] += 1
    return dem


def test_khong_co_id_la_nao_gom_nhieu_ham():
    dem = _dem_ham_theo_id()
    nhieu = {k: v for k, v in dem.items() if v > 1}
    la = {k: v for k, v in nhieu.items() if k not in CHO_PHEP_NHIEU_HAM}
    assert not la, (
        "Cac ID sau dang co nhieu hon mot ham Python: %s.\n"
        "Cac ham duoi cung mot ID phai ra CUNG MOT DANG, chi khac con so. "
        "Neu chung khac dang thi phai tach ra ID rieng (them chu cai moi "
        "va them dong mapping). Neu da soi va chung that su cung dang thi "
        "them ID do vao CHO_PHEP_NHIEU_HAM trong tep nay." % sorted(la)
    )


def test_danh_sach_cho_phep_khong_bi_bo_quen():
    """ID trong danh sach trang ma khong con nhieu ham thi go bot di."""
    dem = _dem_ham_theo_id()
    thua = [k for k in CHO_PHEP_NHIEU_HAM if dem.get(k, 0) <= 1]
    assert not thua, (
        "Cac ID sau nam trong CHO_PHEP_NHIEU_HAM nhung khong con nhieu "
        "ham nua, nen go khoi danh sach: %s" % sorted(thua)
    )


def test_mapping_va_ham_khop_nhau():
    """Moi dong mapping phai co ham, va moi ham phai co dong mapping."""
    dem = _dem_ham_theo_id()
    thieu_ham, thieu_mapping = [], []
    for lop in (10, 11):
        thu_muc = GOC / "data" / "mapping" / ("toan%d" % lop)
        if not thu_muc.exists():
            continue
        for f in sorted(thu_muc.glob("L%d_C*.json" % lop)):
            py = GOC / "data" / "python_bank" / ("toan%d" % lop) / (f.stem + ".py")
            if not py.exists():
                continue
            ids = {r["id"] for r in json.loads(f.read_text(encoding="utf-8"))}
            ham_cua_chuong = {
                k for k in dem
                if k.startswith(f.stem.split("_C")[0] + "_C" + f.stem.split("_C")[1] + "_")
                or k == f.stem
            }
            thieu_ham += [i for i in ids if i not in dem]
            thieu_mapping += [k for k in ham_cua_chuong if k not in ids]
    assert not thieu_ham, "Dong mapping khong co ham Python: %s" % sorted(thieu_ham)
    assert not thieu_mapping, "Ham Python khong co dong mapping: %s" % sorted(thieu_mapping)


def test_cau_tu_luan_khong_con_o_dien_dap_an():
    r"""Cau tu luan khong duoc ve ra o vuong "KQ: []" nhu cau tra loi ngan.

    math_type.py gan \SA[4]{...} vao sau moi y cua cau tu luan. ex_test.sty
    dinh nghia \SA = \shortans nen no ve ra o dien. Quy tac cua co Lan la
    khong sua math_type.py, nen latex_template.tex phai nuot lenh \SA di.
    """
    tex = (GOC / "data" / "config" / "latex_template.tex").read_text(encoding="utf-8")
    assert r"\renewcommand{\SA}[2][]{}" in tex, (
        "latex_template.tex thieu dong nuot lenh \\SA - cau tu luan se lai "
        "moc ra o dien dap an."
    )
    assert r"\renewcommand{\shortans}" not in tex, (
        "Khong duoc dong vao \\shortans: PHAN III (tra loi ngan) van phai "
        "co o dien."
    )
