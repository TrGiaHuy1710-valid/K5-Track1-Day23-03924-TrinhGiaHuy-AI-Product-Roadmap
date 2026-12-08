# Ở nhà · Nhiệm vụ 5, AI log và nộp

## Nhiệm vụ 5 · Slide lộ trình cho lãnh đạo

File: [`ngay-23/5-slide-lanh-dao.md`](../ngay-23/5-slide-lanh-dao.md). Slide trang 70–72, 85.

1. Điền 5 ô, **mỗi ô tối đa 60 chữ**, đúng thứ tự.
2. Chuyển thành **1 slide** (thêm 1 slide bảng lộ trình nếu kịp). Đưa file PDF/PNG vào thư mục `ngay-23/`, hoặc dán link Google Slides/Canva mở được cho mọi người có link.
3. Tập trả lời hai câu: **"Bao giờ xong?"** và **"Nếu sai thì sao?"**, ghi vào bảng C.
4. Chạy `python3 scripts/kiem_nop_bai.py` (Windows: `py scripts/kiem_nop_bai.py`) đến khi in `Sẵn sàng nộp`. Làm trên web: tự soát 8 câu ở cuối [RUBRIC.md](../RUBRIC.md).

**Nếu đã có** (slide trang 85) slide CS9: dùng kết luận của slide đó làm câu mở đầu ô 1, rồi cập nhật bằng số của bảng ba tầng.

| Ô | Viết gì |
|---|---|
| 1. Kết luận | Một câu: làm gì, với ai, mục tiêu bằng số, ngày quyết định |
| 2. Ba việc chính | Bây giờ, Tiếp theo, Sau này; mỗi tầng một dòng |
| 3. Cần gì | Người, tiền, dữ liệu; giờ của chuyên gia |
| 4. Rủi ro lớn nhất | Một rủi ro và cách kiểm chứng sớm |
| 5. Khi nào xem lại | Ngày 30/60/90 và khi có mô hình mới |

Ý trên cùng là tóm tắt của các ý bên dưới (nguyên tắc kim tự tháp của Minto). Câu đầu **không phải** giới thiệu nhóm hay lịch sử sản phẩm.

Khi bị hỏi "Bao giờ xong?": hứa **ngày giao** cho tầng Bây giờ, **ngày ra quyết định** cho tầng Tiếp theo; tầng Sau này chỉ nêu **điều kiện**. Ví dụ tốt ở [bản mẫu](02-example.md#nhiệm-vụ-5--trả-lời-bao-giờ-xong-slide-trang-72).

Slide làm chung trong nhóm cũng được, nhưng 5 ô ở file `.md` và bảng C mỗi người tự viết lại bằng lời của mình. Trùng nguyên văn với bạn cùng nhóm thì chỉ được một phần điểm (RUBRIC 5a, 5d).

## AI log

Ghi vào `ngay-23/AI_SUPPORT_LOG.md` việc AI làm, việc bạn làm, và bạn kiểm lại thế nào. Chép AI log của nhóm từ repo làm chung rồi thêm dòng của mình. Thiếu AI log thì không được điểm thưởng. Ví dụ (của repo):

| Việc | AI làm gì? | Bạn làm gì? | Đã kiểm lại và sửa thế nào? |
|---|---|---|---|
| Rủi ro bị nuốt (NV1) | Cho rằng việc "tóm tắt hội thoại" sẽ bị mô hình nền làm sẵn | Nhóm đối chiếu với tính năng có sẵn của nhà cung cấp đang dùng | Đồng ý, chấm 0,8, chọn Mua |
| Phản biện bảng ba tầng (NV4) | Chỉ ra điều kiện dừng "tỷ lệ rời bỏ" không đo được với 20 khách | Nhóm đổi sang "tỷ lệ AI tự xử lý" | Giữ đề xuất của AI |
| Viết slide (NV5) | Rút gọn ô Kết luận | Kiểm lại số khớp bảng ba tầng | AI ghi sai ngưỡng 50% thành 60%, sửa lại |

Không dùng AI thì ghi một dòng `Không dùng AI trong bài này.`

## Nộp bài

Tên repo, cấu trúc thư mục và cách nộp link trên LMS: xem [SUBMISSION.md](../SUBMISSION.md). Thang điểm ở [RUBRIC.md](../RUBRIC.md).
