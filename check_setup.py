"""Kiểm môi trường cho Lab 23: Python 3.9+, đủ thư mục và file khung."""
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

goc = Path(__file__).resolve().parent
ok = True
if sys.version_info < (3, 9):
    print(f"✗ Cần Python 3.9+, đang dùng {sys.version.split()[0]}"); ok = False
for p in ["README.md", "ngay-23/0-dau-vao.md", "ngay-23/1-danh-sach-viec.md", "ngay-23/2-muc-tu-dong.md",
          "ngay-23/3-lo-trinh-ba-tang.md", "ngay-23/4-ra-soat.md", "ngay-23/5-slide-lanh-dao.md",
          "ngay-23/AI_SUPPORT_LOG.md", "scripts/tinh_diem.py", "scripts/kiem_nop_bai.py"]:
    if not (goc / p).exists():
        print(f"✗ Thiếu {p}"); ok = False
if ok:
    chay = subprocess.run([sys.executable, str(goc / "scripts" / "tinh_diem.py")], cwd=goc, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", timeout=30)
    if "Traceback" in chay.stderr:
        print("✗ scripts/tinh_diem.py chạy lỗi:\n" + chay.stderr.strip().splitlines()[-1]); ok = False
try:
    origin = subprocess.run(["git", "remote", "get-url", "origin"], cwd=goc, capture_output=True,
                            text=True, timeout=10).stdout
except (OSError, subprocess.SubprocessError):
    origin = ""
if "VinUni-AI20k/K5-Track1-Day23-AI-Product-Roadmap" in origin:
    print("! Đây là repo đề của lớp, bạn sẽ không push được. Tạo repo của bạn bằng "
          "Use this template theo SUBMISSION.md rồi clone repo đó.")
print("Sẵn sàng" if ok else "Chưa sẵn sàng: kiểm lại repo đã tạo từ template chưa")
sys.exit(0 if ok else 1)
