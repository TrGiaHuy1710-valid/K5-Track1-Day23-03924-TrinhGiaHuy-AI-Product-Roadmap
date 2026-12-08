"""Hàm dùng chung cho script Lab 23. Chỉ dùng thư viện chuẩn."""
import os
import re
import sys
import unicodedata
from pathlib import Path

GOC = Path(__file__).resolve().parent.parent
NGAY = GOC / "ngay-23"
URL = re.compile(r"https?://[^\s|)>\]<]+")
O_TRONG = {"", "-", "—", "–", ".", "…", "...", "?"}
LUA_CHON = ["Tự làm", "Mua", "Chờ", "Không làm"]
NHAN_CHI_PHI = [
    "Chi phí mô hình mỗi việc",
    "Chi phí hạ tầng, công cụ khác mỗi việc",
    "Số phút mỗi lần duyệt",
    "Chi phí một giờ của người duyệt",
    "Doanh thu hoặc giá trị mỗi việc",
]
# Lệnh gọi Python hiển thị trong lời nhắc: Windows dùng `py`.
PY = "py" if os.name == "nt" else "python3"
LENH_GHI = f"{PY} scripts/tinh_diem.py --ghi"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def doc(duong_dan):
    """Đọc file văn bản, chuẩn hóa NFC. File không phải UTF-8 thì dừng với lời nhắc dễ hiểu."""
    p = Path(duong_dan)
    du_lieu = p.read_bytes()
    try:
        if du_lieu[:2] in (b"\xff\xfe", b"\xfe\xff"):
            text = du_lieu.decode("utf-16")
        else:
            text = du_lieu.decode("utf-8-sig")
    except UnicodeDecodeError:
        print(f"  ✗ {p.relative_to(GOC)} không lưu dạng UTF-8. Mở file, chọn Save As, "
              "chọn Encoding: UTF-8 rồi lưu lại và chạy lại script.")
        sys.exit(1)
    return unicodedata.normalize("NFC", text)


def bo_comment(text):
    """Bỏ comment HTML gợi ý để biết ô còn trống hay không."""
    return re.sub(r"<!--.*?-->", "", text or "", flags=re.S).strip()


def sach(o):
    """Nội dung ô đã bỏ comment, dấu ** và ` ở hai đầu."""
    return bo_comment(o).replace("**", "").strip("` ")


def la_trong(o):
    """Ô coi là trống khi chỉ còn comment gợi ý, hoặc cả ô chỉ là '-', '.', '…'."""
    return bo_comment(o) in O_TRONG


def tach_o(dong):
    """Tách một dòng bảng Markdown thành list ô đã strip; không phải dòng bảng thì trả về None."""
    dong = dong.strip()
    if not dong.startswith("|") or set(dong) <= set("|-: "):
        return None
    dong = dong[1:]
    if dong.endswith("|") and not dong.endswith("\\|"):
        dong = dong[:-1]
    return [o.strip() for o in re.split(r"(?<!\\)\|", dong)]


def ghep_o(o):
    """Ghép list ô lại thành một dòng bảng Markdown."""
    return "| " + " | ".join(o) + " |"


def cac_dong_bang(text):
    """Danh sách hàng (list ô) của mọi bảng Markdown trong text, bỏ dòng kẻ."""
    return [h for h in (tach_o(d) for d in text.splitlines()) if h is not None]


def vi_tri_phan(dong, dau):
    """Chỉ số dòng [đầu, cuối) của mục '## <dau>…'; mục dừng ở tiêu đề kế tiếp (mọi cấp)."""
    bat_dau = None
    for i, d in enumerate(dong):
        if re.match(r"#{1,6}\s", d):
            if bat_dau is not None:
                return bat_dau, i
            if d.startswith("## ") and d[3:].strip().startswith(dau):
                bat_dau = i + 1
    return (bat_dau, len(dong)) if bat_dau is not None else (None, None)


def phan(text, dau):
    """Nội dung của mục '## <dau>…'. Không có thì trả về ''."""
    dong = text.splitlines()
    a, b = vi_tri_phan(dong, dau)
    return "\n".join(dong[a:b]) if a is not None else ""


def thieu_tieu_de(text, ten_file, cac_dau):
    """Danh sách lời báo cho các tiêu đề '## <dau>' bắt buộc mà file không có."""
    dong = text.splitlines()
    return [f"{ten_file}: không thấy tiêu đề '## {d} ·'. Giữ nguyên các tiêu đề có sẵn của mẫu"
            for d in cac_dau if vi_tri_phan(dong, d)[0] is None]


def doc_bang(dong, dau, cuoi, ten):
    """Đọc bảng đầu tiên trong dòng [dau, cuoi).

    Trả về (số cột, [(chỉ số dòng, list ô)], [lời báo lỗi cấu trúc]). Lỗi cấu trúc: hàng thừa hoặc thiếu ô
    so với dòng tiêu đề (thường do dấu | trong ô), dòng bị xuống dòng giữa bảng.
    """
    so_cot, hang, cac_loi = None, [], []
    for i in range(dau, cuoi):
        d = dong[i].strip()
        if not d:
            if so_cot is not None and hang:
                break
            continue
        if not d.startswith("|"):
            if so_cot is not None:
                sau = next((x.strip() for x in dong[i + 1:cuoi] if x.strip()), "")
                if sau.startswith("|"):
                    cac_loi.append(f"{ten}, dòng {i + 1} của file nằm giữa bảng nhưng không bắt đầu bằng |: "
                                   "ô bị xuống dòng. Viết cả ô trên một dòng, cần ngắt thì dùng <br>")
                    continue
                break
            continue
        o = tach_o(d)
        if o is None:
            continue
        if so_cot is None:
            so_cot = len(o)
            continue
        if len(o) != so_cot:
            cac_loi.append(f"{ten}, hàng '{sach(o[0])}': có {len(o)} ô, tiêu đề có {so_cot}. "
                           "Thường do dấu | trong ô (thay bằng ·) hoặc xóa, thêm cột")
        hang.append((i, o))
    return so_cot, hang, cac_loi


def tim_hang(text, dau_o):
    """Hàng đầu tiên có ô đầu bắt đầu bằng `dau_o` (không phân biệt hoa thường, bỏ **)."""
    for h in cac_dong_bang(text):
        if h[0].replace("*", "").lower().startswith(dau_o.lower()):
            return h
    return None


def gia_tri_nhan(text, nhan):
    """Giá trị sau '- <nhan>:' (nhận cả '*', '+', nhãn in đậm). Không có dòng thì trả về None."""
    for dong in text.splitlines():
        s = re.sub(r"^[-*+]\s+", "- ", dong.strip()).replace("**", "")
        if s.startswith(f"- {nhan}:"):
            return bo_comment(s.split(":", 1)[1])
    return None


HE_SO = {"k": 1e3, "nghìn": 1e3, "ngàn": 1e3, "triệu": 1e6, "tr": 1e6}
SO = re.compile(r"(?<![\w.,])(-?\d[\d.,]*)\s*(%|k\b|nghìn|ngàn|triệu|tr\b)?", flags=re.I)


def doc_so(o, phan_tram=False):
    """Đọc đúng một số trong ô. Trả về (giá trị, lỗi); lỗi là None khi đọc được.

    Nhận '0,8', '0.8', '1.500', '1.500,5', '80 000', '80k', '16 triệu', '25%'. Số kèm chữ như 'CS9', 'Q3'
    không tính. Báo lỗi khi ô không có số, có từ hai số, hoặc viết kiểu '4,000' (không rõ 4 hay 4 nghìn).
    `phan_tram=True`: '25' hoặc '25%' đều thành 0.25.
    """
    s = bo_comment(o).replace(" ", " ").replace("−", "-")
    s = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "", s)
    cac_so = SO.findall(s)
    if not cac_so:
        return None, "chưa có số"
    if len(cac_so) > 1:
        return None, f"ô có {len(cac_so)} số ('{bo_comment(o)}'): chỉ ghi một số, giải thích để ở chỗ khác"
    t, hau_to = cac_so[0]
    t = t.rstrip(".,")
    if re.fullmatch(r"-?\d{1,3}(,\d{3})+", t):
        return None, f"'{t}' không rõ là số thập phân hay hàng nghìn: viết {t.replace(',', '.')} hoặc {t.replace(',', '')}"
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        v = float(t)
    except ValueError:
        return None, f"không đọc được số '{t}'"
    hau_to = hau_to.lower()
    if hau_to == "%":
        v /= 100
    elif hau_to:
        v *= HE_SO[hau_to]
    elif phan_tram and v > 1:
        v /= 100
    return v, None


def viet_thap_phan(v, so_le=2):
    """14.875 -> '14,88' (làm tròn nửa lên, dấu phẩy thập phân)."""
    v = round(v + (1e-9 if v >= 0 else -1e-9), so_le)
    return f"{v:.{so_le}f}".replace(".", ",")


def viet_tien(v):
    """1763.0 -> '1.763'."""
    return f"{round(v):,}".replace(",", ".")


def viet_phan_tram(v):
    """0.595 -> '60%'; -0.12 -> '-12%'; dưới 1% giữ một chữ số lẻ: 0.005 -> '0,5%'."""
    if 0 < abs(v) < 0.01:
        return viet_thap_phan(v * 100, 1) + "%"
    return f"{round(v * 100 + (1e-9 if v >= 0 else -1e-9)):d}%"


def co_so(text):
    return re.search(r"\d", bo_comment(text)) is not None


THOI_DIEM = re.compile(r"ngày\s*\d+|\d{1,2}/\d{1,2}|tháng\s*(thứ\s*)?\d+|tuần\s*(thứ\s*)?\d+|quý\s*[1-4]|"
                       r"\bq[1-4]\b|\d+\s*(ngày|tuần|tháng)|20\d\d", flags=re.I)
NGUONG = re.compile(r"[<>≤≥=]|%|\bdưới\b|\btrên\b|\bvượt\b|\bkhông đạt\b|\bít hơn\b|\bnhiều hơn\b|"
                    r"\btối thiểu\b|\btối đa\b|\bthấp hơn\b|\bcao hơn\b", flags=re.I)
CUM_MO_HO = ["đủ tốt", "không hiệu quả", "đáng kể", "rõ rệt", "hài lòng", "ổn định", "tốt hơn"]


def co_thoi_diem(text):
    return THOI_DIEM.search(bo_comment(text)) is not None


def co_nguong(text):
    """Có dấu so sánh, %, hoặc chữ chỉ ngưỡng, và có ít nhất một chữ số."""
    t = bo_comment(text)
    return co_so(t) and NGUONG.search(t) is not None


def loi(msg):
    print(f"  ✗ {msg}")


def dat(msg):
    print(f"  ✓ {msg}")


def chu_y(msg):
    print(f"  ! {msg}")
