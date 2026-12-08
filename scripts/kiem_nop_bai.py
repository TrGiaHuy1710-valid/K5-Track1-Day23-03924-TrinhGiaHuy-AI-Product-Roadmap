"""Kiểm hình thức trước khi nộp Lab 23: đủ file, không còn ô trống, điểm và chi phí khớp công thức.

Script KHÔNG kiểm giả thuyết có hợp lý hay số liệu có thật. Phần đó nhóm tự kiểm, TA chấm.
Dòng `✗` là lỗi phải sửa. Dòng `!` là cảnh báo dấu hiệu dễ mất điểm: đọc lại, thấy đúng thì giữ nguyên.
Dòng `✓` chỉ nói phần đó đã điền đủ, không nói nội dung đã đạt.
"""
import re
import sys
from pathlib import Path

from _chung import (CUM_MO_HO, GOC, LENH_GHI, LUA_CHON, NGAY, PY, URL, bo_comment, cac_dong_bang, chu_y,
                    co_nguong, co_so, co_thoi_diem, dat, doc, doc_bang, gia_tri_nhan, la_trong, loi, phan,
                    sach, thieu_tieu_de, tim_hang, viet_thap_phan, vi_tri_phan)
from tinh_diem import I_DIEM, I_HANG, o_chi_phi, tinh_chi_phi, tinh_uu_tien

NGAY_CU_THE = re.compile(r"\b\d{1,2}/\d{1,2}(/\d{2,4})?\b|\btháng\s*\d{1,2}\b|\bquý\s*[1-4]\b|\bq[1-4]\b|"
                         r"\b\d{4}-\d{2}-\d{2}\b|\bnăm\s*20\d\d\b", flags=re.I)
PHAN_SO = re.compile(r"(tỷ lệ|tỉ lệ)\s*\d{1,2}/\d{1,2}|\d{1,2}/\d{1,2}\s*(học viên|ca|bài|người|khách)", flags=re.I)


def mo(ten):
    p = NGAY / ten
    if not p.exists():
        loi("thiếu file")
        return None
    return doc(p)


def bang(text, dau, ten):
    """(hàng, lỗi cấu trúc) của bảng đầu tiên trong mục '## <dau>'."""
    dong = text.splitlines()
    a, b = vi_tri_phan(dong, dau)
    if a is None:
        return [], [f"không thấy tiêu đề '## {dau} ·'"]
    _, hang, cac_loi = doc_bang(dong, a, b, ten)
    return [o for _, o in hang], cac_loi


def kiem_readme():
    print("README.md · mục 1 Thông tin người nộp")
    text = doc(GOC / "README.md")
    so_loi = 0
    for nhan in ["Họ và tên", "Mã học viên", "Lớp", "Nhóm", "Thành viên nhóm", "Repo làm chung của nhóm",
                 "Sản phẩm AI của nhóm"]:
        g = gia_tri_nhan(text, nhan)
        if g is None:
            loi(f"không thấy dòng '- {nhan}:'. Đừng đổi chữ trước dấu hai chấm"); so_loi += 1
        elif la_trong(g):
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    g = gia_tri_nhan(text, "Repo làm chung của nhóm") or ""
    if not la_trong(g) and not URL.search(g) and "một mình" not in g.lower():
        chu_y("'Repo làm chung của nhóm' nên là link https://github.com/…, hoặc ghi 'làm một mình'")
    if so_loi == 0:
        dat("đã điền đủ mục 1")
    return so_loi


def kiem_dau_vao():
    print("\nngay-23/0-dau-vao.md · Nhiệm vụ 0")
    text = mo("0-dau-vao.md")
    if text is None:
        return 1
    so_loi, so_co = 0, 0
    hang, loi_bang = bang(text, "A", "bảng A")
    for m in loi_bang:
        loi(m); so_loi += 1
    theo_so = {sach(h[0]): h for h in hang}
    for i in range(1, 7):
        h = theo_so.get(str(i))
        if h is None or len(h) < 5:
            loi(f"bảng A thiếu dòng {i}"); so_loi += 1; continue
        tt = sach(h[2]).lower().strip(" .")
        if tt not in ("có", "chưa"):
            loi(f"dòng {i}: cột Có / Chưa phải ghi đúng 'Có' hoặc 'Chưa'"); so_loi += 1; continue
        if tt == "có":
            so_co += 1
            if la_trong(h[3]):
                loi(f"dòng {i} ghi Có nhưng chưa ghi tên file, link hoặc con số dùng lại"); so_loi += 1
        if la_trong(h[4]):
            loi(f"dòng {i}: chưa ghi dùng ở đâu hoặc việc cần làm"); so_loi += 1
    for nhan in ["Chỉ số Sao Bắc Đẩu", "Chỉ số đầu vào 1", "Chỉ số đầu vào 2", "Chỉ số đầu vào 3"]:
        if la_trong(gia_tri_nhan(text, nhan)):
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    if so_loi == 0:
        dat(f"đã điền 6 đầu vào ({so_co} Có, {6 - so_co} Chưa) và 4 chỉ số")
    return so_loi


def kiem_danh_sach_viec():
    print("\nngay-23/1-danh-sach-viec.md · Nhiệm vụ 1–2")
    text = mo("1-danh-sach-viec.md")
    if text is None:
        return 1
    so_loi = 0
    for m in thieu_tieu_de(text, "1-danh-sach-viec.md", ["Bảng 1", "Bảng 2"]):
        loi(m); so_loi += 1
    # Bảng 1
    hang_1, loi_1 = bang(text, "Bảng 1", "bảng 1")
    for m in loi_1:
        loi(m); so_loi += 1
    viec, da_gap = {}, set()
    for h in hang_1:
        so = sach(h[0])
        if not so.isdigit() or len(h) < 5 or all(la_trong(o) for o in h[1:5]):
            continue
        if so in da_gap:
            loi(f"bảng 1 có hai hàng số {so}"); so_loi += 1; continue
        da_gap.add(so)
        thieu = [ten for ten, o in zip(["việc", "kết quả", "giả thuyết", "chỉ số"], h[1:5]) if la_trong(o)]
        if thieu:
            loi(f"bảng 1, việc {so}: thiếu {', '.join(thieu)}"); so_loi += 1; continue
        viec[so] = h
        if "ta tin" not in bo_comment(h[3]).lower():
            chu_y(f"bảng 1, việc {so}: giả thuyết chưa theo mẫu 'Ta tin rằng … sẽ …'")
        if not co_so(h[4]):
            loi(f"bảng 1, việc {so}: chỉ số chưa có ngưỡng hoặc ngày bằng con số"); so_loi += 1
        elif not co_nguong(h[4]):
            chu_y(f"bảng 1, việc {so}: chỉ số chưa thấy ngưỡng (≥, <, %, dưới, trên…)")
        elif not co_thoi_diem(h[4]):
            chu_y(f"bảng 1, việc {so}: chỉ số chưa thấy ngày kiểm chứng (ví dụ 'trước ngày 90')")
    if len(viec) < 5:
        loi(f"bảng 1 mới có {len(viec)} việc điền đủ, cần ít nhất 5"); so_loi += 1
    # Bảng 2
    ket_qua, cac_loi, canh_bao = tinh_uu_tien(text)
    for m in cac_loi:
        loi(f"bảng 2: {m}"); so_loi += 1
    for m in canh_bao:
        chu_y(f"bảng 2: {m}")
    theo_so = {k["so"]: k for k in ket_qua}
    lech = False
    hang_2, _ = bang(text, "Bảng 2", "bảng 2")
    for h in hang_2:
        so = sach(h[0])
        if so not in theo_so:
            continue
        h = h + [""] * 12
        k = theo_so[so]
        if sach(h[I_DIEM]) != viet_thap_phan(k["diem"]) or sach(h[I_HANG]) != str(k["hang"]):
            lech = True
        chon = sach(h[10]).strip(" .")
        if chon.lower() not in [c.lower() for c in LUA_CHON]:
            loi(f"bảng 2, việc {so}: cột Chọn phải là đúng một trong {', '.join(LUA_CHON)}"); so_loi += 1
        if la_trong(h[11]):
            loi(f"bảng 2, việc {so}: chưa có Lý do"); so_loi += 1
        elif chon.lower() == "chờ" and not co_thoi_diem(h[11]):
            loi(f"bảng 2, việc {so}: chọn Chờ thì Lý do phải có ngày xem lại (ví dụ 'xem lại ngày 90')")
            so_loi += 1
    if lech and not cac_loi:
        loi(f"bảng 2: cột Điểm hoặc Hạng chưa khớp công thức. Chạy {LENH_GHI}"); so_loi += 1
    if len(ket_qua) < 5 and not cac_loi:
        loi(f"bảng 2 mới chấm {len(ket_qua)} việc, cần ít nhất 5"); so_loi += 1
    khong_co = [k["so"] for k in ket_qua if k["so"] not in viec]
    if khong_co:
        chu_y(f"bảng 2 chấm việc {', '.join(khong_co)} nhưng bảng 1 chưa có giả thuyết đủ cho việc đó")
    if ket_qua and all(abs(k["vao"][2] - 1) < 1e-9 for k in ket_qua):
        chu_y("mọi việc đều tự tin 1: chỉ dùng 1 khi có số liệu đo hoặc lý do rất chắc")
    if la_trong(gia_tri_nhan(text, "Vì sao việc hạng 1 đứng đầu")):
        loi("chưa giải thích vì sao việc hạng 1 đứng đầu"); so_loi += 1
    if so_loi == 0:
        dat(f"bảng 1 đã điền {len(viec)} việc; bảng 2 chấm {len(ket_qua)} việc, Điểm và Hạng khớp công thức")
    return so_loi


def kiem_muc_tu_dong():
    print("\nngay-23/2-muc-tu-dong.md · Nhiệm vụ 3")
    text = mo("2-muc-tu-dong.md")
    if text is None:
        return 1
    so_loi, cong_co_nguong = 0, 0
    hang_a, _ = bang(text, "A", "bảng A")
    theo_muc = {sach(h[0])[4:5]: h for h in hang_a if sach(h[0]).startswith("Mức ")}
    for muc in "0123":
        h = theo_muc.get(muc)
        if h is None or len(h) < 7:
            continue  # tinh_chi_phi báo thiếu hàng
        ten_cot = ["AI làm gì", "Người làm gì", "Cổng", "Điều kiện cần", "% duyệt", "Ai duyệt"]
        thieu = [t for t, o in zip(ten_cot, h[1:7]) if la_trong(o)]
        if thieu:
            loi(f"Mức {muc}: thiếu {', '.join(thieu)}"); so_loi += 1
        if muc != "0" and not la_trong(h[3]):
            cong = bo_comment(h[3]).lower()
            if co_nguong(cong):
                cong_co_nguong += 1
            else:
                chu_y(f"Mức {muc}: cổng chưa thấy ngưỡng bằng số (<, ≥, %, …)")
            if "xác nhận" not in cong:
                chu_y(f"Mức {muc}: cổng chưa ghi người xác nhận")
            if not re.search(r"\d[\d.]*\s*(ca|hội thoại|lượt|bài|hồ sơ|tin|mẫu|việc)", cong):
                chu_y(f"Mức {muc}: cổng chưa thấy cỡ mẫu (ví dụ 'trên ≥ 500 ca')")
            mo_ho = [c for c in CUM_MO_HO if c in cong]
            if mo_ho:
                chu_y(f"Mức {muc}: cổng có cụm khó đo '{mo_ho[0]}'")
    if cong_co_nguong < 2:
        loi(f"mới có {cong_co_nguong} cổng (Mức 1–3) có ngưỡng bằng số, cần ít nhất 2"); so_loi += 1
    hang, cac_loi, canh_bao, _, bat_dau = tinh_chi_phi(text)
    if not bat_dau:
        loi("mục B và cột % duyệt chưa điền"); so_loi += 1
    for m in cac_loi:
        loi(m); so_loi += 1
    for m in canh_bao:
        chu_y(m)
    if la_trong(gia_tri_nhan(phan(text, "B"), "Nguồn các số trên")):
        loi("mục B: chưa ghi nguồn các số"); so_loi += 1
    if hang:
        bang_c, _ = bang(text, "C", "bảng C")
        theo_c = {sach(o[0])[4:5]: o for o in bang_c if sach(o[0]).startswith("Mức ")}
        for h in hang:
            o = theo_c.get(h[0])
            if o is None or [sach(x) for x in (o + [""] * 4)[1:4]] != o_chi_phi(h):
                loi(f"bảng C chưa khớp công thức. Chạy {LENH_GHI}"); so_loi += 1
                break
        if not any(h[3] >= 0.6 - 1e-9 for h in hang):
            chu_y("chưa mức nào có biên ≥ 60%: giải thích ở dòng kết luận vì sao sản phẩm chấp nhận được")
    if la_trong(gia_tri_nhan(text, "Kết luận từ bảng C")):
        loi("chưa viết kết luận từ bảng C"); so_loi += 1
    if so_loi == 0:
        dat(f"đã điền 4 mức, {cong_co_nguong} cổng có ngưỡng bằng số, bảng C khớp công thức")
    return so_loi


def kiem_ba_tang():
    print("\nngay-23/3-lo-trinh-ba-tang.md · Nhiệm vụ 4")
    text = mo("3-lo-trinh-ba-tang.md")
    if text is None:
        return 1
    so_loi = 0
    dong = text.splitlines()
    _, hang_bang, loi_bang = doc_bang(dong, 0, len(dong), "bảng ba tầng")
    for m in loi_bang:
        loi(m); so_loi += 1
    nhan = ["Việc chính", "Giả thuyết", "Chỉ số và ngưỡng", "Mức tự động", "Cổng đánh giá", "Điều kiện cần",
            "Căn cứ kinh tế", "Điều kiện dừng"]
    hang = {}
    for i, n in enumerate(nhan, 1):
        h = next((o for _, o in hang_bang if sach(o[0]).startswith(f"{i}.")), None)
        if h is None or len(h) < 4:
            loi(f"thiếu dòng {i}. {n}"); so_loi += 1; continue
        hang[i] = h
        if la_trong(h[1]):
            loi(f"tầng Bây giờ, dòng {i}. {n} còn trống"); so_loi += 1
        if i <= 3 and la_trong(h[2]):
            loi(f"tầng Tiếp theo, dòng {i}. {n} còn trống"); so_loi += 1
    if 1 in hang and la_trong(hang[1][3]):
        loi("tầng Sau này chưa có việc chính"); so_loi += 1
    if 8 in hang and not la_trong(hang[8][1]):
        dung = bo_comment(hang[8][1])
        if not co_thoi_diem(dung):
            loi("điều kiện dừng tầng Bây giờ chưa có thời điểm (ví dụ 'hết tháng thứ 3', 'ngày 90')"); so_loi += 1
        if not co_nguong(dung):
            loi("điều kiện dừng tầng Bây giờ chưa có ngưỡng bằng số (<, >, %, dưới, vượt…)"); so_loi += 1
        if not ("nếu" in dung.lower() and "thì" in dung.lower()):
            chu_y("điều kiện dừng tầng Bây giờ chưa theo mẫu NẾU – VÀO – THÌ")
        mo_ho = [c for c in CUM_MO_HO + ["xem lại"] if c in dung.lower()]
        if mo_ho:
            chu_y(f"điều kiện dừng có cụm khó đo '{mo_ho[0]}': ghi rõ dừng, đổi hướng hay lùi mức")
    sau_nay = " ".join(bo_comment(h[3]) for h in hang.values() if len(h) > 3)
    if NGAY_CU_THE.search(PHAN_SO.sub("", sau_nay)):
        chu_y("tầng Sau này có vẻ ghi ngày cụ thể: tầng này chỉ ghi điều kiện, không hứa ngày")
    for nhan_ngay in ["Ngày giao của tầng Bây giờ", "Ngày ra quyết định của tầng Tiếp theo"]:
        g = gia_tri_nhan(text, nhan_ngay)
        if la_trong(g):
            loi(f"chưa ghi '{nhan_ngay}'"); so_loi += 1
        elif not co_so(g):
            chu_y(f"'{nhan_ngay}' chưa có ngày bằng số")
    if so_loi == 0:
        dat("tầng Bây giờ đã điền 8/8, đã ghi ngày giao và ngày ra quyết định")
    return so_loi


def kiem_ra_soat():
    print("\nngay-23/4-ra-soat.md · Nhiệm vụ 4 (dòng 30/60/90 trên lớp, phần còn lại ở nhà)")
    text = mo("4-ra-soat.md")
    if text is None:
        return 1
    so_loi = 0
    dong_a, loi_a = bang(text, "A", "lịch rà soát")
    for m in loi_a:
        loi(m); so_loi += 1
    dong_a = [h for h in dong_a if sach(h[0]) != "Khi nào"]
    if len(dong_a) < 7:
        loi(f"lịch rà soát mới có {len(dong_a)} dòng, cần đủ 7 dòng của mẫu"); so_loi += 1
    for h in dong_a:
        h = h + [""] * 4
        thieu = [t for t, o in zip(["chỉ số", "quyết định", "ai quyết"], h[1:4]) if la_trong(o)]
        if thieu:
            loi(f"rà soát '{sach(h[0])}': thiếu {', '.join(thieu)}"); so_loi += 1
    xu_ly = ["điều kiện dừng", "việc tầng bây giờ", "rủi ro theo dõi"]
    hang_b, loi_b = bang(text, "B", "khám nghiệm trước")
    for m in loi_b:
        loi(m); so_loi += 1
    theo_so = {sach(h[0]): h for h in hang_b}
    for i in range(1, 4):
        h = theo_so.get(str(i))
        if h is None or len(h) < 4 or any(la_trong(o) for o in h[1:4]):
            loi(f"khám nghiệm trước, lý do {i} chưa điền đủ"); so_loi += 1
        elif sach(h[2]).lower().strip(" .") not in xu_ly:
            chu_y(f"khám nghiệm trước, lý do {i}: cột Xử lý nên là Điều kiện dừng, Việc tầng Bây giờ "
                  "hoặc Rủi ro theo dõi")
    if so_loi == 0:
        dat("lịch rà soát đã điền 7 dòng, khám nghiệm trước đã điền 3 lý do")
    return so_loi


def tim_file_slide(link):
    """Đường dẫn file slide trong repo nếu có, nhận cả dạng [chữ](đường dẫn) và dấu \\."""
    m = re.search(r"\]\(([^)]+)\)", link)
    p = (m.group(1) if m else link).strip("`<> ").replace("\\", "/")
    for goc in (GOC, NGAY):
        f = (goc / p).resolve()
        if f.is_file() and GOC in f.parents:
            return f
    return None


def kiem_slide():
    print("\nngay-23/5-slide-lanh-dao.md · Nhiệm vụ 5 (ở nhà)")
    text = mo("5-slide-lanh-dao.md")
    if text is None:
        return 1
    so_loi = 0
    hang_a, loi_a = bang(text, "A", "năm ô")
    for m in loi_a:
        loi(m); so_loi += 1
    for i, n in enumerate(["Kết luận", "Ba việc chính", "Cần gì", "Rủi ro lớn nhất", "Khi nào xem lại"], 1):
        h = next((o for o in hang_a if sach(o[0]).startswith(f"{i}.")), None)
        if h is None or len(h) < 2 or la_trong(h[1]):
            loi(f"ô {i}. {n} còn trống"); so_loi += 1; continue
        so_chu = len(bo_comment(h[1]).replace("<br>", " ").split())
        if so_chu > 60:
            loi(f"ô {i}. {n} có {so_chu} chữ, tối đa 60"); so_loi += 1
        if i == 1 and not co_so(h[1]):
            chu_y("ô 1 Kết luận chưa có con số: cần mục tiêu bằng số và ngày quyết định")
    link = gia_tri_nhan(text, "Link hoặc file slide")
    if la_trong(link):
        loi("chưa có link hoặc file slide"); so_loi += 1
    elif not URL.search(link) and tim_file_slide(link) is None:
        loi(f"không thấy file '{link}' trong repo: dán link http(s), hoặc đưa file vào ngay-23/ "
            "rồi ghi ngay-23/ten-file.pdf"); so_loi += 1
    for cau in ["Bao giờ xong", "Nếu sai thì sao"]:
        h = tim_hang(phan(text, "C"), cau)
        if h is None or len(h) < 2 or la_trong(h[1]):
            loi(f"chưa trả lời câu '{cau}?'"); so_loi += 1
    if so_loi == 0:
        dat("đã điền 5 ô (mỗi ô tối đa 60 chữ), có slide, đã trả lời 2 câu hỏi")
    return so_loi


def kiem_ai_log():
    print("\nngay-23/AI_SUPPORT_LOG.md")
    text = mo("AI_SUPPORT_LOG.md")
    if text is None:
        return 1
    khong_dung = any(re.fullmatch(r"`?không dùng ai trong bài này\.?`?", d.strip().lower())
                     for d in bo_comment(text).splitlines())
    hang = [h for h in cac_dong_bang(text) if h and h[0].replace("*", "") != "Việc"]
    co_dong = [h for h in hang if not la_trong(h[0]) and sum(not la_trong(o) for o in h[1:]) >= 2]
    if khong_dung and co_dong:
        chu_y("vừa ghi 'Không dùng AI' vừa có dòng trong bảng: bỏ một trong hai")
    if khong_dung and not co_dong:
        dat("ghi không dùng AI"); return 0
    if not co_dong:
        loi("chưa có dòng nào đủ việc, AI làm gì và bạn kiểm lại thế nào; "
            "không dùng AI thì ghi 'Không dùng AI trong bài này.'")
        return 1
    dat(f"{len(co_dong)} dòng đã điền")
    return 0


def main():
    so_loi = (kiem_readme() + kiem_dau_vao() + kiem_danh_sach_viec() + kiem_muc_tu_dong() + kiem_ba_tang()
              + kiem_ra_soat() + kiem_slide() + kiem_ai_log())
    print("\nSẵn sàng nộp" if so_loi == 0 else f"\nCòn {so_loi} lỗi, sửa trước khi nộp")
    print("Script chỉ kiểm hình thức: ✓ nghĩa là đã điền, không nghĩa là đạt điểm. "
          "Đọc lại các dòng `!`, rồi tự trả lời 8 câu tự soi ở RUBRIC.md.")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
