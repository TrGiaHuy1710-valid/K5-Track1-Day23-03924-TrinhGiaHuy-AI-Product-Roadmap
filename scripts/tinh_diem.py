"""Tính điểm ưu tiên (Nhiệm vụ 2) và chi phí mỗi việc theo mức tự động (Nhiệm vụ 3).

    python3 scripts/tinh_diem.py          # chỉ in kết quả
    python3 scripts/tinh_diem.py --ghi    # in và điền vào cột Điểm, Hạng, bảng C

Điểm = Độ phủ × Tác động × Tự tin ÷ Công sức
       × (0,5 + 0,5 × trung bình(Sẵn sàng dữ liệu, Sẵn sàng đánh giá))
       × (1 − 0,5 × Rủi ro bị nuốt)
Chi phí mỗi việc = mô hình + hạ tầng + % duyệt × (phút ÷ 60 × chi phí giờ)
Biên = 1 − chi phí ÷ doanh thu mỗi việc
"""
import sys

from _chung import (NGAY, NHAN_CHI_PHI, bo_comment, doc, doc_so, ghep_o, gia_tri_nhan, la_trong, phan,
                    tach_o, viet_phan_tram, viet_thap_phan, viet_tien, vi_tri_phan)

FILE_VIEC = NGAY / "1-danh-sach-viec.md"
FILE_MUC = NGAY / "2-muc-tu-dong.md"
COT_DIEM = [  # (tên, nhỏ nhất, lớn nhất)
    ("Độ phủ", 1, 5), ("Tác động", 1, 5), ("Tự tin", 0.5, 1), ("Công sức", 1, 5),
    ("Sẵn sàng dữ liệu", 0, 1), ("Sẵn sàng đánh giá", 0, 1), ("Rủi ro bị nuốt", 0, 1),
]
I_DIEM, I_HANG = 8, 9


def _hang_bang_2(dong):
    """[(chỉ số dòng, list ô)] của các hàng có ô đầu là số thứ tự, trong mục Bảng 2."""
    dau, cuoi = vi_tri_phan(dong, "Bảng 2")
    if dau is None:
        return []
    kq = []
    for i in range(dau, cuoi):
        o = tach_o(dong[i])
        if o and bo_comment(o[0]).isdigit():
            kq.append((i, o + [""] * max(0, 12 - len(o))))
    return kq


def tinh_uu_tien(text):
    """Trả về (kết quả, lỗi). Kết quả: list dict {so, diem, hang, vao}. Hàng để trống hết bị bỏ qua."""
    ket_qua, cac_loi = [], []
    for _, o in _hang_bang_2(text.splitlines()):
        so = bo_comment(o[0])
        vao = o[1:8]
        if all(la_trong(x) for x in vao):
            continue
        gia_tri, hong = [], False
        for (ten, nho, lon), x in zip(COT_DIEM, vao):
            v = doc_so(x)
            if v is None:
                cac_loi.append(f"việc {so}: cột {ten} chưa có số"); hong = True
            elif not nho - 1e-9 <= v <= lon + 1e-9:
                cac_loi.append(f"việc {so}: {ten} = {bo_comment(x)} nằm ngoài {nho}–{lon}"); hong = True
            gia_tri.append(v)
        if hong:
            continue
        phu, tac_dong, tu_tin, cong_suc, du_lieu, danh_gia, nuot = gia_tri
        co_ban = phu * tac_dong * tu_tin / cong_suc
        diem = co_ban * (0.5 + 0.5 * (du_lieu + danh_gia) / 2) * (1 - 0.5 * nuot)
        ket_qua.append({"so": so, "diem": round(diem + 1e-9, 2), "co_ban": co_ban, "vao": gia_tri})
    for k in ket_qua:
        k["hang"] = 1 + sum(1 for x in ket_qua if x["diem"] > k["diem"])
    return ket_qua, cac_loi


def tinh_chi_phi(text):
    """Trả về (các hàng, lỗi). Mỗi hàng: (mức 0..3, % duyệt, chi phí, biên)."""
    cac_loi = []
    phan_b = phan(text, "B")
    so = {}
    for nhan in NHAN_CHI_PHI:
        v = doc_so(gia_tri_nhan(phan_b, nhan) or "")
        if v is None:
            cac_loi.append(f"mục B: '{nhan}' chưa có số")
        so[nhan] = v
    if so[NHAN_CHI_PHI[4]] == 0:
        cac_loi.append("mục B: doanh thu mỗi việc phải lớn hơn 0")
    duyet = {}
    for o in (tach_o(d) for d in phan(text, "A").splitlines()):
        if o and o[0].replace("*", "").startswith("Mức ") and len(o) > 5:
            muc = o[0].replace("*", "")[4:5]
            v = doc_so(o[5], phan_tram=True)
            if v is None:
                cac_loi.append(f"bảng A, Mức {muc}: cột % việc có người duyệt chưa có số")
            elif not 0 <= v <= 1:
                cac_loi.append(f"bảng A, Mức {muc}: % duyệt phải trong 0–100%")
            else:
                duyet[muc] = v
    if cac_loi:
        return [], cac_loi
    mo_hinh, ha_tang, phut, gio, doanh_thu = (so[n] for n in NHAN_CHI_PHI)
    mot_lan_duyet = phut / 60 * gio
    hang = []
    for muc in "0123":
        if muc in duyet:
            chi_phi = mo_hinh + ha_tang + duyet[muc] * mot_lan_duyet
            hang.append((muc, duyet[muc], chi_phi, 1 - chi_phi / doanh_thu))
    return hang, cac_loi


def o_chi_phi(h):
    """Ba ô của bảng C từ một hàng (mức, duyệt, chi phí, biên)."""
    return [viet_phan_tram(h[1]), viet_tien(h[2]), viet_phan_tram(h[3])]


def ghi_uu_tien(ket_qua):
    dong = doc(FILE_VIEC).splitlines()
    theo_so = {k["so"]: k for k in ket_qua}
    for i, o in _hang_bang_2(dong):
        k = theo_so.get(bo_comment(o[0]))
        moi = [viet_thap_phan(k["diem"]), str(k["hang"])] if k else ["", ""]
        if [o[I_DIEM], o[I_HANG]] != moi:
            o[I_DIEM], o[I_HANG] = moi
            dong[i] = ghep_o(o)
    FILE_VIEC.write_text("\n".join(dong) + "\n", encoding="utf-8")


def ghi_chi_phi(hang):
    dong = doc(FILE_MUC).splitlines()
    dau, cuoi = vi_tri_phan(dong, "C")
    theo_muc = {h[0]: h for h in hang}
    for i in range(dau, cuoi):
        o = tach_o(dong[i])
        if o and o[0].replace("*", "").startswith("Mức "):
            h = theo_muc.get(o[0].replace("*", "")[4:5])
            o = (o + [""] * 4)[:4]
            o[1:4] = o_chi_phi(h) if h else ["", "", ""]
            dong[i] = ghep_o(o)
    FILE_MUC.write_text("\n".join(dong) + "\n", encoding="utf-8")


def main():
    ghi = "--ghi" in sys.argv[1:]
    ma_loi = 0

    print("Nhiệm vụ 2 · Điểm ưu tiên (ngay-23/1-danh-sach-viec.md, bảng 2)")
    ket_qua, cac_loi = tinh_uu_tien(doc(FILE_VIEC))
    for m in cac_loi:
        print(f"  ✗ {m}")
    if ket_qua:
        print("  #   Điểm cơ bản   Điểm    Hạng")
        for k in sorted(ket_qua, key=lambda x: (x["hang"], int(x["so"]))):
            print(f"  {k['so']:<3} {viet_thap_phan(k['co_ban']):>11}   {viet_thap_phan(k['diem']):>6}  {k['hang']:>4}")
    elif not cac_loi:
        print("  (chưa có việc nào được chấm)")
    if cac_loi:
        ma_loi = 1
    if ghi and not cac_loi:
        ghi_uu_tien(ket_qua)
        print("  → đã điền cột Điểm và Hạng")

    print("\nNhiệm vụ 3 · Chi phí mỗi việc theo mức (ngay-23/2-muc-tu-dong.md, bảng C)")
    hang, cac_loi = tinh_chi_phi(doc(FILE_MUC))
    for m in cac_loi:
        print(f"  ✗ {m}")
    if hang:
        print("  Mức   % duyệt   Chi phí mỗi việc   Biên")
        for h in hang:
            a, b, c = o_chi_phi(h)
            print(f"  {h[0]:<5} {a:>7}   {b:>16}   {c:>5}")
    if cac_loi:
        ma_loi = 1
    if ghi and not cac_loi:
        ghi_chi_phi(hang)
        print("  → đã điền bảng C")

    if ghi and ma_loi:
        print("\nPhần có lỗi chưa được ghi vào file. Sửa các dòng ✗ rồi chạy lại.")
    elif not ghi:
        print("\nChưa ghi vào file. Chạy lại với --ghi để điền.")
    return ma_loi


if __name__ == "__main__":
    sys.exit(main())
