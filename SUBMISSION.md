# Nộp bài · Ngày 23

**Bàn luận theo nhóm, mỗi người nộp bài riêng.** Mỗi người một repo, tự điền mọi file, tự nộp link trên LMS. TA chấm từng người.

1. Từ repo lớp [VinUni-AI20k/K5-Track1-Day23-AI-Product-Roadmap](https://github.com/VinUni-AI20k/K5-Track1-Day23-AI-Product-Roadmap), chọn **Use this template → Create a new repository**. Tạo repo **Public** tên `K5-Track1-Day23-MaHocVien-HoVaTen-AI-Product-Roadmap` (thêm tên lab vào cuối), viết không dấu, không cách; ví dụ `K5-Track1-Day23-2501234-NguyenVanAn-AI-Product-Roadmap`. Không có nút template thì tạo repo riêng rồi sao chép nội dung repo lớp. Clone về máy và chạy `python3 check_setup.py` (Windows: `py check_setup.py`).
2. Làm trên nhánh `main` của repo bạn. Không mở pull request vào repo đề bài.
3. **Trên lớp:** nhóm ngồi cùng nhau để bàn từng nhiệm vụ, nhưng mỗi người điền bài trên repo của mình. Được dùng chung sản phẩm và số liệu đầu vào (ví dụ file CS9 của nhóm); giả thuyết, điểm hệ số, lý do, cổng, điều kiện dừng, kết luận thì tự viết. Hết giờ, mỗi người commit.
4. **Ở nhà, trước hạn nộp:** hoàn thiện 4 dòng rà soát theo sự kiện, khám nghiệm trước, Nhiệm vụ 5 và AI log trên repo của mình. Không chép file của bạn khác.
5. Trước khi đẩy lần cuối:

```bash
python3 scripts/tinh_diem.py --ghi
python3 scripts/kiem_nop_bai.py
```

Windows (PowerShell):

```powershell
$env:PYTHONUTF8 = "1"
py scripts/tinh_diem.py --ghi
py scripts/kiem_nop_bai.py
```

6. Dán link repo vào bài **Lab Submission** của ngày 23 trên LMS, trước hạn hiển thị trên LMS. TA chấm commit cuối cùng trước hạn đó. Link có dạng `https://github.com/ten-github-cua-ban/K5-Track1-Day23-2501234-NguyenVanAn-AI-Product-Roadmap`.

| Mốc | File phải có | Chấm |
|---|---|---|
| Cuối giờ thực hành | Repo của bạn đã commit `ngay-23/0` đến `3`, và dòng 30/60/90 của `4-ra-soat.md` | Giảng viên xem tiến độ trên lớp, không chấm điểm |
| Hạn nộp trên LMS, repo của bạn | README mục 1; `ngay-23/0` đến `4` đầy đủ; `5-slide-lanh-dao.md`; slide (file hoặc link); `AI_SUPPORT_LOG.md` | [Lab 23, 100 điểm](RUBRIC.md#lab-23-100-điểm-cộng-tối-đa-10-điểm-thưởng) |

Cấu trúc sau khi làm xong:

```
K5-Track1-Day23-2501234-NguyenVanAn-AI-Product-Roadmap/
├── README.md                    ← mục 1: họ tên, mã HV, lớp, nhóm, thành viên, sản phẩm
└── ngay-23/
    ├── 0-dau-vao.md             ← NV0: đầu vào, chỉ số
    ├── 1-danh-sach-viec.md      ← NV1 bảng 1, NV2 bảng 2
    ├── 2-muc-tu-dong.md         ← NV3: 4 mức, cổng, chi phí theo mức
    ├── 3-lo-trinh-ba-tang.md    ← NV4: Bây giờ / Tiếp theo / Sau này
    ├── 4-ra-soat.md             ← NV4: lịch rà soát, khám nghiệm trước
    ├── 5-slide-lanh-dao.md      ← NV5 (ở nhà)
    ├── slide-lanh-dao.pdf       ← NV5, nếu không dùng link
    └── AI_SUPPORT_LOG.md
```

Mở link repo (và link slide, nếu có) bằng cửa sổ ẩn danh trước khi nộp để chắc chắn giảng viên đọc được. Repo Public: không đưa dữ liệu khách hàng thật, số điện thoại hay thông tin cá nhân của người khác. Mã học viên chỉ ghi của bạn; thành viên nhóm chỉ ghi họ tên.
