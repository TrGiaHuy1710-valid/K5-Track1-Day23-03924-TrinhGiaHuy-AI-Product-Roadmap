"""Kiểm hình thức trước khi nộp Lab 23: đủ file, không còn ô trống, điểm và chi phí khớp công thức.

Script KHÔNG kiểm giả thuyết có hợp lý hay số liệu có thật. Phần đó nhóm tự kiểm.
Dòng `✗` là lỗi phải sửa. Dòng `!` là cảnh báo: đọc lại, thấy đúng thì giữ nguyên.
"""
import re
import sys

from _chung import (GOC, LUA_CHON, NGAY, URL, bo_comment, cac_dong_bang, chu_y, co_so, dat, doc, doc_so,
                    gia_tri_nhan, la_trong, loi, phan, tach_o, tim_hang, viet_thap_phan)
from tinh_diem import I_DIEM, I_HANG, o_chi_phi, tinh_chi_phi, tinh_uu_tien

NGAY_CU_THE = re.compile(r"\b\d{1,2}/\d{1,2}(/\d{2,4})?\b|\btháng\s*\d{1,2}\s*/\s*\d{4}\b|\bq[1-4]\s*/?\s*20\d\d\b",
                         flags=re.I)


def mo(ten):
    p = NGAY / ten
    if not p.exists():
        loi("thiếu file")
        return None
    return doc(p)


def kiem_readme():
    print("README.md · mục 1 Thông tin người nộp")
    text = doc(GOC / "README.md")
    so_loi = 0
    for nhan in ["Họ và tên", "Mã học viên", "Lớp", "Nhóm", "Thành viên nhóm", "Sản phẩm AI của nhóm"]:
        if la_trong(gia_tri_nhan(text, nhan)):
            loi(f"chưa điền '{nhan}'"); so_loi += 1
    if so_loi == 0:
        dat("đủ thông tin")
    return so_loi


def kiem_dau_vao():
    print("\nngay-23/0-dau-vao.md · Nhiệm vụ 0")
    text = mo("0-dau-vao.md")
    if text is None:
        return 1
    so_loi, so_co = 0, 0
    for i in range(1, 7):
        h = tim_hang(phan(text, "A"), str(i))
        if h is None or len(h) < 5:
            loi(f"bảng A thiếu dòng {i}"); so_loi += 1; continue
        tt = bo_comment(h[2]).lower().strip("` .")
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
        dat(f"đủ 6 đầu vào ({so_co} có, {6 - so_co} chưa) và 4 chỉ số")
        if so_co:
            chu_y("điểm thưởng chỉ tính khi số thật từ file đã ghi xuất hiện đúng trong bảng chi phí, "
                  "cổng hoặc căn cứ kinh tế")
    return so_loi


def kiem_danh_sach_viec():
    print("\nngay-23/1-danh-sach-viec.md · Nhiệm vụ 1–2")
    text = mo("1-danh-sach-viec.md")
    if text is None:
        return 1
    so_loi = 0
    # Bảng 1
    viec = {}
    for h in cac_dong_bang(phan(text, "Bảng 1")):
        so = bo_comment(h[0])
        if not so.isdigit() or len(h) < 5 or all(la_trong(o) for o in h[1:5]):
            continue
        thieu = [ten for ten, o in zip(["việc", "kết quả", "giả thuyết", "chỉ số"], h[1:5]) if la_trong(o)]
        if thieu:
            loi(f"bảng 1, việc {so}: thiếu {', '.join(thieu)}"); so_loi += 1; continue
        viec[so] = h
        if "ta tin" not in bo_comment(h[3]).lower():
            chu_y(f"bảng 1, việc {so}: giả thuyết chưa theo mẫu 'Ta tin rằng … sẽ …'")
        if not co_so(h[4]):
            loi(f"bảng 1, việc {so}: chỉ số chưa có ngưỡng hoặc ngày bằng con số"); so_loi += 1
    if len(viec) < 5:
        loi(f"bảng 1 mới có {len(viec)} việc điền đủ, cần ít nhất 5"); so_loi += 1
    # Bảng 2
    ket_qua, cac_loi = tinh_uu_tien(text)
    for m in cac_loi:
        loi(f"bảng 2, {m}"); so_loi += 1
    theo_so = {k["so"]: k for k in ket_qua}
    lech = False
    for h in cac_dong_bang(phan(text, "Bảng 2")):
        so = bo_comment(h[0])
        if so not in theo_so:
            continue
        h = h + [""] * 12
        k = theo_so[so]
        if bo_comment(h[I_DIEM]) != viet_thap_phan(k["diem"]) or bo_comment(h[I_HANG]) != str(k["hang"]):
            lech = True
        chon = bo_comment(h[10]).strip("` .")
        if chon.lower() not in [c.lower() for c in LUA_CHON]:
            loi(f"bảng 2, việc {so}: cột Chọn phải là một trong {', '.join(LUA_CHON)}"); so_loi += 1
        if la_trong(h[11]):
            loi(f"bảng 2, việc {so}: chưa có Lý do"); so_loi += 1
        elif chon.lower() == "chờ" and not co_so(h[11]):
            loi(f"bảng 2, việc {so}: chọn Chờ thì Lý do phải có ngày xem lại"); so_loi += 1
    if lech:
        loi("bảng 2: cột Điểm hoặc Hạng chưa khớp công thức. Chạy python3 scripts/tinh_diem.py --ghi")
        so_loi += 1
    if len(ket_qua) < 5:
        loi(f"bảng 2 mới chấm {len(ket_qua)} việc, cần ít nhất 5"); so_loi += 1
    khong_co = [k["so"] for k in ket_qua if k["so"] not in viec]
    if khong_co:
        chu_y(f"bảng 2 chấm việc {', '.join(khong_co)} nhưng bảng 1 chưa có giả thuyết cho việc đó")
    if ket_qua and all(abs(k["vao"][2] - 1) < 1e-9 for k in ket_qua):
        chu_y("mọi việc đều tự tin 1: chỉ dùng 1 khi đã có số liệu đo; chưa thử thì tối đa 0,8")
    if la_trong(gia_tri_nhan(text, "Vì sao việc hạng 1 đứng đầu")):
        loi("chưa giải thích vì sao việc hạng 1 đứng đầu"); so_loi += 1
    if so_loi == 0:
        dat(f"bảng 1 có {len(viec)} việc; bảng 2 chấm {len(ket_qua)} việc, điểm và hạng khớp công thức")
    return so_loi


def kiem_muc_tu_dong():
    print("\nngay-23/2-muc-tu-dong.md · Nhiệm vụ 3")
    text = mo("2-muc-tu-dong.md")
    if text is None:
        return 1
    so_loi, cong_co_so = 0, 0
    for muc in "0123":
        h = tim_hang(phan(text, "A"), f"Mức {muc}")
        if h is None or len(h) < 7:
            loi(f"bảng A thiếu Mức {muc}"); so_loi += 1; continue
        ten_cot = ["AI làm gì", "Người làm gì", "Cổng", "Điều kiện cần", "% duyệt", "Ai duyệt"]
        thieu = [t for t, o in zip(ten_cot, h[1:7]) if la_trong(o)]
        if thieu:
            loi(f"Mức {muc}: thiếu {', '.join(thieu)}"); so_loi += 1
        if muc != "0" and not la_trong(h[3]):
            if co_so(h[3]):
                cong_co_so += 1
            if "xác nhận" not in bo_comment(h[3]).lower():
                chu_y(f"Mức {muc}: cổng chưa ghi người xác nhận")
    if cong_co_so < 2:
        loi(f"mới có {cong_co_so} cổng (Mức 1–3) có con số, cần ít nhất 2"); so_loi += 1
    hang, cac_loi = tinh_chi_phi(text)
    for m in cac_loi:
        loi(m); so_loi += 1
    if la_trong(gia_tri_nhan(phan(text, "B"), "Nguồn các số trên")):
        loi("mục B: chưa ghi nguồn các số"); so_loi += 1
    if hang:
        bang_c = phan(text, "C")
        for h in hang:
            o = tim_hang(bang_c, f"Mức {h[0]}")
            if o is None or [bo_comment(x) for x in (o + [""] * 4)[1:4]] != o_chi_phi(h):
                loi("bảng C chưa khớp công thức. Chạy python3 scripts/tinh_diem.py --ghi"); so_loi += 1
                break
        if not any(h[3] >= 0.6 - 1e-9 for h in hang):
            chu_y("chưa mức nào có biên ≥ 60%: giải thích ở dòng kết luận vì sao sản phẩm chấp nhận được")
    if la_trong(gia_tri_nhan(text, "Kết luận từ bảng C")):
        loi("chưa viết kết luận từ bảng C"); so_loi += 1
    if so_loi == 0:
        dat(f"đủ 4 mức, {cong_co_so} cổng có con số, bảng C khớp công thức")
    return so_loi


def kiem_ba_tang():
    print("\nngay-23/3-lo-trinh-ba-tang.md · Nhiệm vụ 4")
    text = mo("3-lo-trinh-ba-tang.md")
    if text is None:
        return 1
    so_loi = 0
    nhan = ["Việc chính", "Giả thuyết", "Chỉ số và ngưỡng", "Mức tự động", "Cổng đánh giá", "Điều kiện cần",
            "Căn cứ kinh tế", "Điều kiện dừng"]
    hang = {}
    for i, n in enumerate(nhan, 1):
        h = tim_hang(text, f"{i}.")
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
        dung = bo_comment(hang[8][1]).lower()
        if not co_so(dung):
            loi("điều kiện dừng tầng Bây giờ chưa có ngưỡng hoặc thời điểm bằng con số"); so_loi += 1
        elif not ("nếu" in dung and "thì" in dung):
            chu_y("điều kiện dừng tầng Bây giờ chưa theo mẫu NẾU – VÀO – THÌ")
    if any(NGAY_CU_THE.search(bo_comment(h[3])) for h in hang.values() if len(h) > 3):
        chu_y("tầng Sau này có vẻ ghi ngày cụ thể: tầng này chỉ ghi điều kiện, không hứa ngày")
    if la_trong(gia_tri_nhan(text, "Ngày ra quyết định của tầng Tiếp theo")):
        loi("chưa ghi ngày ra quyết định của tầng Tiếp theo"); so_loi += 1
    if so_loi == 0:
        dat("tầng Bây giờ đủ 8/8, tầng Tiếp theo có giả thuyết, chỉ số và ngày ra quyết định")
    return so_loi


def kiem_ra_soat():
    print("\nngay-23/4-ra-soat.md · Nhiệm vụ 4")
    text = mo("4-ra-soat.md")
    if text is None:
        return 1
    so_loi = 0
    dong_a = [h for h in cac_dong_bang(phan(text, "A")) if h[0].replace("*", "") != "Khi nào"]
    if len(dong_a) < 7:
        loi(f"lịch rà soát mới có {len(dong_a)} dòng, cần đủ 7 dòng của mẫu"); so_loi += 1
    for h in dong_a:
        h = h + [""] * 4
        thieu = [t for t, o in zip(["chỉ số", "quyết định", "ai quyết"], h[1:4]) if la_trong(o)]
        if thieu:
            loi(f"rà soát '{bo_comment(h[0])}': thiếu {', '.join(thieu)}"); so_loi += 1
    xu_ly = ["điều kiện dừng", "việc tầng bây giờ", "rủi ro theo dõi"]
    for i in range(1, 4):
        h = tim_hang(phan(text, "B"), str(i))
        if h is None or len(h) < 4 or any(la_trong(o) for o in h[1:4]):
            loi(f"khám nghiệm trước, lý do {i} chưa điền đủ"); so_loi += 1
        elif bo_comment(h[2]).lower().strip("` .") not in xu_ly:
            chu_y(f"khám nghiệm trước, lý do {i}: cột Xử lý nên là Điều kiện dừng, Việc tầng Bây giờ "
                  "hoặc Rủi ro theo dõi")
    if so_loi == 0:
        dat("lịch rà soát đủ dòng, khám nghiệm trước đủ 3 lý do")
    return so_loi


def kiem_slide():
    print("\nngay-23/5-slide-lanh-dao.md · Nhiệm vụ 5 (ở nhà)")
    text = mo("5-slide-lanh-dao.md")
    if text is None:
        return 1
    so_loi = 0
    for i, n in enumerate(["Kết luận", "Ba việc chính", "Cần gì", "Rủi ro lớn nhất", "Khi nào xem lại"], 1):
        h = tim_hang(phan(text, "A"), f"{i}.")
        if h is None or len(h) < 2 or la_trong(h[1]):
            loi(f"ô {i}. {n} còn trống"); so_loi += 1; continue
        so_chu = len(bo_comment(h[1]).replace("<br>", " ").split())
        if so_chu > 60:
            loi(f"ô {i}. {n} có {so_chu} chữ, tối đa 60"); so_loi += 1
    o1 = tim_hang(phan(text, "A"), "1.")
    if o1 and len(o1) > 1 and not la_trong(o1[1]) and not co_so(o1[1]):
        chu_y("ô 1 Kết luận chưa có con số: cần mục tiêu bằng số và ngày quyết định")
    link = gia_tri_nhan(text, "Link hoặc file slide")
    if la_trong(link):
        loi("chưa có link hoặc file slide"); so_loi += 1
    elif not URL.search(link) and not (GOC / link.strip("` ")).exists():
        loi(f"không thấy file '{link}' trong repo; dán link http(s) hoặc đường dẫn file đúng"); so_loi += 1
    for cau in ["Bao giờ xong", "Nếu sai thì sao"]:
        h = tim_hang(phan(text, "C"), cau)
        if h is None or len(h) < 2 or la_trong(h[1]):
            loi(f"chưa trả lời câu '{cau}?'"); so_loi += 1
    if so_loi == 0:
        dat("đủ 5 ô (mỗi ô tối đa 60 chữ), có slide, đã trả lời 2 câu hỏi")
    return so_loi


def kiem_ai_log():
    print("\nngay-23/AI_SUPPORT_LOG.md")
    text = mo("AI_SUPPORT_LOG.md")
    if text is None:
        return 1
    if any(re.fullmatch(r"`?không dùng ai trong bài này\.?`?", d.strip().lower())
           for d in bo_comment(text).splitlines()):
        dat("ghi không dùng AI"); return 0
    hang = [h for h in cac_dong_bang(text) if h and h[0].replace("*", "") != "Việc"]
    co_dong = [h for h in hang if not la_trong(h[0]) and sum(not la_trong(o) for o in h[1:]) >= 2]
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
    print("Script chỉ kiểm hình thức. Đọc lại các dòng `!`, rồi tự trả lời 8 câu tự soi ở RUBRIC.md.")
    return 1 if so_loi else 0


if __name__ == "__main__":
    sys.exit(main())
