# Các chặng và điểm tự kiểm · Ngày 23

Mỗi chặng có một điểm kiểm tra. Chưa qua thì ghi lại chỗ vướng và làm tiếp; giảng viên đi vòng các nhóm ở phút 0:17, 0:32 và 0:45. Script chỉ dùng thư viện chuẩn Python 3.9+; trên Windows dùng `py` thay `python3` và chạy `$env:PYTHONUTF8 = "1"` trước. Làm trên web thì dùng cách tự kiểm trong ngoặc.

| Giờ | Chặng | Ra được | Điểm kiểm tra |
|---|---|---|---|
| Trước buổi | Chuẩn bị | Repo đã tạo và clone; mở sẵn file CS9, báo cáo đánh giá nếu có; nhóm chọn trước repo làm chung | `python3 check_setup.py` in `Sẵn sàng` |
| 0:00–0:05 | [NV0 · Đầu vào](docs/03-nhiem-vu-0-dau-vao.md) | README mục 1; `0-dau-vao.md` đủ 6 dòng và 4 chỉ số | Mỗi dòng ghi `Có` hoặc `Chưa`; dòng `Chưa` có việc cần làm |
| 0:05–0:17 | [NV1 · Giả thuyết](docs/04-nhiem-vu-1-gia-thuyet.md) | Bảng 1 có ít nhất 5 việc | Không việc nào chỉ là tên tính năng; mỗi chỉ số có ngưỡng bằng con số |
| 0:17–0:32 | [NV2 · Ưu tiên](docs/05-nhiem-vu-2-uu-tien.md) | Bảng 2 có điểm, hạng, lựa chọn, lý do | `python3 scripts/tinh_diem.py --ghi` chạy không lỗi (làm trên web: tự tính theo công thức, làm tròn 2 chữ số); giải thích được việc số 1 |
| 0:32–0:45 | [NV3 · Mức tự động](docs/06-nhiem-vu-3-muc-tu-dong.md) | Bảng A 4 mức; mục B 5 số; bảng C do script điền | Ít nhất 2 cổng đủ chỉ số, ngưỡng bằng số, cỡ mẫu, người xác nhận; ít nhất 1 mức biên ≥ 60% (hoặc giải thích) |
| 0:45–0:57 | [NV4 · Ba tầng, rà soát](docs/07-nhiem-vu-4-lo-trinh.md) | `3-lo-trinh-ba-tang.md`; dòng 30/60/90 trong `4-ra-soat.md` | Tầng Bây giờ đủ 8/8; điều kiện dừng có ngưỡng và thời điểm; có ngày giao và ngày ra quyết định |
| 0:57–1:00 | Commit | Repo làm chung đã commit | Mọi thành viên đã có link repo làm chung |
| Ở nhà | [Chép bài nhóm](SUBMISSION.md); hoàn thiện NV4 | Bài nhóm trong repo của bạn; 4 dòng rà soát theo sự kiện; khám nghiệm trước | Đủ 7 dòng rà soát và 3 lý do |
| Ở nhà | [NV5 · Slide, nộp](docs/08-nhiem-vu-5-va-nop-bai.md) | `5-slide-lanh-dao.md`, slide, `AI_SUPPORT_LOG.md` | `python3 scripts/kiem_nop_bai.py` in `Sẵn sàng nộp` (làm trên web: tự soát 8 câu ở cuối [RUBRIC](RUBRIC.md)) |

`tinh_diem.py` tính cột Điểm, Hạng (Nhiệm vụ 2) và bảng chi phí theo mức (Nhiệm vụ 3). Không có `--ghi` thì chỉ in kết quả ra màn hình, không sửa file.

`kiem_nop_bai.py` chỉ kiểm **hình thức**: đủ file, không còn ô trống, điểm và chi phí khớp công thức, điều kiện dừng có ngưỡng và thời điểm. Dòng `✗` là lỗi phải sửa; dòng `!` là cảnh báo dấu hiệu dễ mất điểm, đọc lại rồi quyết định; dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết giả thuyết có hợp lý hay số liệu có thật. Phần đó nhóm tự kiểm và giảng viên chấm.
