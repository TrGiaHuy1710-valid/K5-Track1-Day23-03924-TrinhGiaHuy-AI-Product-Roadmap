"""Tính điểm ưu tiên (Nhiệm vụ 2) và chi phí mỗi việc theo mức tự động (Nhiệm vụ 3).

    python3 scripts/tinh_diem.py          # chỉ in kết quả
    python3 scripts/tinh_diem.py --ghi    # in và điền vào cột Điểm, Hạng, bảng C
    (Windows: py scripts/tinh_diem.py --ghi)

Điểm = Độ phủ × Tác động × Tự tin ÷ Công sức
       × (0,5 + 0,5 × trung bình(Sẵn sàng dữ liệu, Sẵn sàng đánh giá))
       × (1 − 0,5 × Rủi ro bị nuốt)
Chi phí mỗi việc = mô hình + hạ tầng + % duyệt × (phút ÷ 60 × chi phí giờ)
Biên = 1 − chi phí ÷ doanh thu mỗi việc

Phần nào còn lỗi thì không ghi phần đó. Nhiệm vụ 3 chưa bắt đầu thì bỏ qua, không tính là lỗi.
"""
import sys

from _chung import (NGAY, NHAN_CHI_PHI, bo_comment, doc, doc_bang, doc_so, ghep_o, gia_tri_nhan, la_trong,
                    phan, sach, thieu_tieu_de, viet_phan_tram, viet_tien, viet_thap_phan, vi_tri_phan)

FILE_VIEC = NGAY / "1-danh-sach-viec.md"
FILE_MUC = NGAY / "2-muc-tu-dong.md"
COT_DIEM = [  # (tên, nhỏ nhất, lớn nhất)
    ("Độ phủ", 1, 5), ("Tác động", 1, 5), ("Tự tin", 0.5, 1), ("Công sức", 1, 5),
    ("Sẵn sàng dữ liệu", 0, 1), ("Sẵn sàng đánh giá", 0, 1), ("Rủi ro bị nuốt", 0, 1),
]
SO_COT_BANG_2 = 12
I_DIEM, I_HANG = 8, 9
TOI_DA_VIEC = 10


def _bang_2(dong):
    """(hàng có số thứ tự, lỗi cấu trúc) của Bảng 2."""
    dau, cuoi = vi_tri_phan(dong, "Bảng 2")
    if dau is None:
        return [], []
    so_cot, hang, cac_loi = doc_bang(dong, dau, cuoi, "bảng 2")
    if so_cot is not None and so_cot != SO_COT_BANG_2:
        cac_loi.insert(0, f"bảng 2 có {so_cot} cột, mẫu có {SO_COT_BANG_2}. Đừng xóa hay thêm cột; "
                          "lấy lại dòng tiêu đề từ repo lớp")
    return [(i, o) for i, o in hang if sach(o[0]).isdigit()], cac_loi


def tinh_uu_tien(text):
    """Trả về (kết quả, lỗi, cảnh báo). Kết quả: list dict {so, diem, co_ban, hang, vao}."""
    ket_qua, canh_bao = [], []
    cac_loi = thieu_tieu_de(text, "1-danh-sach-viec.md", ["Bảng 1", "Bảng 2"])
    hang, loi_cau_truc = _bang_2(text.splitlines())
    cac_loi += loi_cau_truc
    if cac_loi:
        return [], cac_loi, canh_bao
    da_gap = set()
    for _, o in hang:
        so = sach(o[0])
        vao = o[1:8]
        if all(la_trong(x) for x in vao):
            continue
        if so in da_gap:
            cac_loi.append(f"bảng 2 có hai hàng số {so}: mỗi việc một số riêng, khớp với bảng 1")
            continue
        da_gap.add(so)
        gia_tri, hong = [], False
        for (ten, nho, lon), x in zip(COT_DIEM, vao):
            v, l = doc_so(x)
            if l:
                cac_loi.append(f"việc {so}, cột {ten}: {l}"); hong = True
            elif not nho - 1e-9 <= v <= lon + 1e-9:
                cac_loi.append(f"việc {so}: {ten} = {bo_comment(x)} nằm ngoài "
                               f"{viet_thap_phan(nho, 1).rstrip('0').rstrip(',')}–"
                               f"{viet_thap_phan(lon, 1).rstrip('0').rstrip(',')}"); hong = True
            gia_tri.append(v)
        if hong:
            continue
        if all(abs(gia_tri[2] - m) > 1e-9 for m in (0.5, 0.8, 1)):
            canh_bao.append(f"việc {so}: Tự tin nên là 0,5, 0,8 hoặc 1 (đang ghi {bo_comment(vao[2])})")
        phu, tac_dong, tu_tin, cong_suc, du_lieu, danh_gia, nuot = gia_tri
        co_ban = phu * tac_dong * tu_tin / cong_suc
        diem = co_ban * (0.5 + 0.5 * (du_lieu + danh_gia) / 2) * (1 - 0.5 * nuot)
        ket_qua.append({"so": so, "diem": round(diem + 1e-9, 2), "co_ban": co_ban, "vao": gia_tri})
    if len(da_gap) > TOI_DA_VIEC:
        canh_bao.append(f"đang chấm {len(da_gap)} việc, đề cho tối đa {TOI_DA_VIEC}")
    for k in ket_qua:
        k["hang"] = 1 + sum(1 for x in ket_qua if x["diem"] > k["diem"])
    return ket_qua, cac_loi, canh_bao


def tinh_chi_phi(text):
    """Trả về (hàng, lỗi, cảnh báo, số đã đọc, đã bắt đầu).

    Mỗi hàng: (mức '0'..'3', % duyệt, chi phí, biên). Chưa điền số nào ở mục B và % của Mức 1–3
    thì coi là chưa bắt đầu: không có lỗi.
    """
    cac_loi, canh_bao = thieu_tieu_de(text, "2-muc-tu-dong.md", ["A", "B", "C"]), []
    if cac_loi:
        return [], cac_loi, canh_bao, {}, True
    phan_b = phan(text, "B")
    o_b = {n: gia_tri_nhan(phan_b, n) for n in NHAN_CHI_PHI}
    dong = text.splitlines()
    dau, cuoi = vi_tri_phan(dong, "A")
    _, hang_a, loi_a = doc_bang(dong, dau, cuoi, "bảng A")
    o_duyet = {}
    for _, o in hang_a:
        ten = sach(o[0])
        if ten.startswith("Mức ") and len(ten) > 4 and ten[4] in "0123":
            o_duyet[ten[4]] = o[5] if len(o) > 5 else ""
    bat_dau = any(not la_trong(x or "") for x in o_b.values()) or any(
        not la_trong(o_duyet.get(m, "")) for m in "123")
    if not bat_dau:
        return [], [], [], {}, False
    cac_loi += loi_a
    so = {}
    for nhan, x in o_b.items():
        if x is None:
            cac_loi.append(f"mục B: không thấy dòng '- {nhan}:'. Đừng đổi chữ trước dấu hai chấm")
            continue
        v, l = doc_so(x)
        if l:
            cac_loi.append(f"mục B, '{nhan}': {l}")
        so[nhan] = v
    if so.get(NHAN_CHI_PHI[4]) == 0:
        cac_loi.append("mục B: doanh thu mỗi việc phải lớn hơn 0")
    duyet = {}
    for muc in "0123":
        if muc not in o_duyet:
            cac_loi.append(f"bảng A thiếu hàng 'Mức {muc} · …'. Giữ nguyên chữ 'Mức {muc}' ở đầu hàng")
            continue
        v, l = doc_so(o_duyet[muc], phan_tram=True)
        if l:
            cac_loi.append(f"bảng A, Mức {muc}, cột % việc có người duyệt: {l}")
        elif not 0 <= v <= 1:
            cac_loi.append(f"bảng A, Mức {muc}: % duyệt phải trong 0–100%")
        else:
            duyet[muc] = v
            if muc != "0" and sach(o_duyet[muc]) in ("1", "1,0", "1.0"):
                canh_bao.append(f"bảng A, Mức {muc}: '1' được hiểu là 100%. Ý là 1% thì ghi 1%")
    if cac_loi:
        return [], cac_loi, canh_bao, so, True
    mo_hinh, ha_tang, phut, gio, doanh_thu = (so[n] for n in NHAN_CHI_PHI)
    if gio < 1000:
        canh_bao.append(f"chi phí một giờ đọc được là {viet_tien(gio)}: kiểm lại đơn vị (đồng)")
    mot_lan_duyet = phut / 60 * gio
    hang = []
    for muc in "0123":
        chi_phi = mo_hinh + ha_tang + duyet[muc] * mot_lan_duyet
        hang.append((muc, duyet[muc], chi_phi, 1 - chi_phi / doanh_thu))
    if any(h[3] < -1 for h in hang):
        canh_bao.append("có mức lỗ hơn 100% doanh thu: kiểm lại đơn vị của doanh thu và chi phí")
    return hang, cac_loi, canh_bao, so, True


def o_chi_phi(h):
    """Ba ô của bảng C từ một hàng (mức, duyệt, chi phí, biên)."""
    return [viet_phan_tram(h[1]), viet_tien(h[2]), viet_phan_tram(h[3])]


def ghi_uu_tien(ket_qua):
    """Điền Điểm, Hạng. Trả về số hàng đã đổi."""
    dong = doc(FILE_VIEC).splitlines()
    theo_so = {k["so"]: k for k in ket_qua}
    doi = 0
    for i, o in _bang_2(dong)[0]:
        k = theo_so.get(sach(o[0]))
        moi = [viet_thap_phan(k["diem"]), str(k["hang"])] if k else ["", ""]
        if [bo_comment(o[I_DIEM]), bo_comment(o[I_HANG])] != moi:
            o[I_DIEM], o[I_HANG] = moi
            dong[i] = ghep_o(o)
            doi += 1
    if doi:
        FILE_VIEC.write_text("\n".join(dong) + "\n", encoding="utf-8")
    return doi


def ghi_chi_phi(hang):
    """Điền bảng C. Trả về (số hàng đã đổi, lỗi)."""
    dong = doc(FILE_MUC).splitlines()
    dau, cuoi = vi_tri_phan(dong, "C")
    so_cot, cac_hang, cac_loi = doc_bang(dong, dau, cuoi, "bảng C")
    if so_cot != 4:
        cac_loi.insert(0, "bảng C phải có đúng 4 cột như mẫu: Mức, % duyệt, Chi phí mỗi việc, Biên lợi nhuận")
    if cac_loi:
        return 0, cac_loi
    theo_muc = {h[0]: h for h in hang}
    doi = 0
    for i, o in cac_hang:
        ten = sach(o[0])
        h = theo_muc.get(ten[4:5]) if ten.startswith("Mức ") else None
        if h and [bo_comment(x) for x in o[1:4]] != o_chi_phi(h):
            dong[i] = ghep_o([o[0]] + o_chi_phi(h))
            doi += 1
    if doi:
        FILE_MUC.write_text("\n".join(dong) + "\n", encoding="utf-8")
    return doi, []


def main():
    ghi = "--ghi" in sys.argv[1:]
    co_loi = False

    print("Nhiệm vụ 2 · Điểm ưu tiên (ngay-23/1-danh-sach-viec.md, bảng 2)")
    ket_qua, cac_loi, canh_bao = tinh_uu_tien(doc(FILE_VIEC))
    for m in cac_loi:
        print(f"  ✗ {m}")
    for m in canh_bao:
        print(f"  ! {m}")
    if ket_qua:
        print("  #   Điểm cơ bản   Điểm    Hạng")
        for k in sorted(ket_qua, key=lambda x: (x["hang"], int(x["so"]))):
            print(f"  {k['so']:<3} {viet_thap_phan(k['co_ban']):>11}   {viet_thap_phan(k['diem']):>6}  {k['hang']:>4}")
    elif not cac_loi:
        print("  (chưa có việc nào được chấm)")
    if cac_loi:
        co_loi = True
    elif ghi and ket_qua:
        doi = ghi_uu_tien(ket_qua)
        print(f"  → đã điền cột Điểm và Hạng ({doi} hàng thay đổi)" if doi else "  → cột Điểm và Hạng đã đúng")

    print("\nNhiệm vụ 3 · Chi phí mỗi việc theo mức (ngay-23/2-muc-tu-dong.md, bảng C)")
    hang, cac_loi, canh_bao, so, bat_dau = tinh_chi_phi(doc(FILE_MUC))
    if not bat_dau:
        print("  (chưa điền mục B và % duyệt: bỏ qua, làm tới Nhiệm vụ 3 thì chạy lại)")
    if so:
        print("  Số đã đọc ở mục B: " + " · ".join(
            f"{n.split(' mỗi')[0].split(',')[0]} = {viet_tien(v) if v >= 100 or v == int(v) else viet_thap_phan(v)}"
            for n, v in so.items() if v is not None))
    for m in cac_loi:
        print(f"  ✗ {m}")
    for m in canh_bao:
        print(f"  ! {m}")
    if hang:
        print("  Mức   % duyệt   Chi phí mỗi việc   Biên")
        for h in hang:
            a, b, c = o_chi_phi(h)
            print(f"  {h[0]:<5} {a:>7}   {b:>16}   {c:>5}")
    if cac_loi:
        co_loi = True
    elif ghi and hang:
        doi, loi_ghi = ghi_chi_phi(hang)
        for m in loi_ghi:
            print(f"  ✗ {m}")
        if loi_ghi:
            co_loi = True
        else:
            print(f"  → đã điền bảng C ({doi} hàng thay đổi)" if doi else "  → bảng C đã đúng")

    if ghi and co_loi:
        print("\nPhần có ✗ chưa được ghi vào file. Sửa rồi chạy lại.")
    elif not ghi:
        print("\nChưa ghi vào file. Chạy lại với --ghi để điền.")
    return 1 if co_loi else 0


if __name__ == "__main__":
    sys.exit(main())
