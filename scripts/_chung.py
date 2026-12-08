"""Hàm dùng chung cho script Lab 23. Chỉ dùng thư viện chuẩn."""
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


def phan(text, dau):
    """Nội dung của mục '## <dau>…' tới trước tiêu đề '## ' kế tiếp. Không có thì trả về ''."""
    dong = text.splitlines()
    bat_dau = None
    for i, d in enumerate(dong):
        if d.startswith("## "):
            if bat_dau is not None:
                return "\n".join(dong[bat_dau:i])
            if d[3:].strip().startswith(dau):
                bat_dau = i + 1
    return "\n".join(dong[bat_dau:]) if bat_dau is not None else ""


def vi_tri_phan(dong, dau):
    """Chỉ số dòng [đầu, cuối) của mục '## <dau>…' trong list dòng."""
    bat_dau = None
    for i, d in enumerate(dong):
        if d.startswith("## "):
            if bat_dau is not None:
                return bat_dau, i
            if d[3:].strip().startswith(dau):
                bat_dau = i + 1
    return (bat_dau, len(dong)) if bat_dau is not None else (None, None)


def tim_hang(text, dau_o):
    """Hàng đầu tiên có ô đầu bắt đầu bằng `dau_o` (không phân biệt hoa thường, bỏ **)."""
    for h in cac_dong_bang(text):
        if h[0].replace("*", "").lower().startswith(dau_o.lower()):
            return h
    return None


def gia_tri_nhan(text, nhan):
    """Giá trị sau '- <nhan>:' trong danh sách; nhận cả nhãn in đậm. Không có dòng thì trả về None."""
    for dong in text.splitlines():
        sach = dong.strip().replace("*", "")
        if sach.startswith(f"- {nhan}:"):
            return bo_comment(sach.split(":", 1)[1])
    return None


def doc_so(o, phan_tram=False):
    """Đọc số kiểu Việt Nam hoặc kiểu Anh: '0,8', '0.8', '1.500', '1.500,5', '25%'.

    `phan_tram=True`: '25' hoặc '25%' đều thành 0.25; '0,25' giữ 0.25. Không có số thì trả về None.
    """
    s = bo_comment(o).replace(" ", "").replace(" ", "").replace("−", "-")
    m = re.search(r"-?\d[\d.,]*%?", s)
    if not m:
        return None
    t = m.group(0)
    co_phan_tram = t.endswith("%")
    t = t.rstrip("%").rstrip(".,")
    if "," in t:
        t = t.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", t):
        t = t.replace(".", "")
    try:
        v = float(t)
    except ValueError:
        return None
    if co_phan_tram or (phan_tram and v > 1):
        v /= 100
    return v


def viet_thap_phan(v, so_le=2):
    """14.875 -> '14,88' (làm tròn nửa lên, dấu phẩy thập phân)."""
    v = round(v + (1e-9 if v >= 0 else -1e-9), so_le)
    return f"{v:.{so_le}f}".replace(".", ",")


def viet_tien(v):
    """1763.0 -> '1.763'."""
    return f"{round(v):,}".replace(",", ".")


def viet_phan_tram(v):
    """0.595 -> '60%'; -0.12 -> '-12%'."""
    return f"{round(v * 100 + (1e-9 if v >= 0 else -1e-9)):d}%"


def co_so(text):
    return re.search(r"\d", bo_comment(text)) is not None


def loi(msg):
    print(f"  ✗ {msg}")


def dat(msg):
    print(f"  ✓ {msg}")


def chu_y(msg):
    print(f"  ! {msg}")
