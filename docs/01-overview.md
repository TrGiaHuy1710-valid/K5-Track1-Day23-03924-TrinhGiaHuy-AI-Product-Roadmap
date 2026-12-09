# Lab Ngày 23 · Lộ trình sản phẩm AI

60 phút thực hành · Bàn luận theo nhóm, mỗi người tự làm bài trên repo riêng · Nhiệm vụ 5 làm ở nhà · Mỗi người nộp link repo của mình trên LMS

Không cần API key, không cần biết code. Được dùng AI để phản biện bảng của bạn, miễn là khai trong AI log và bạn tự quyết sửa hay giữ.

## Đề bài

Câu hỏi trung tâm của buổi học (slide trang 8):

> "12 tháng tới sản phẩm AI này làm gì trước, làm gì sau? Dựa vào đâu? Khi nào được cho AI tự làm nhiều hơn? Khi nào thì dừng?"

Slide CS13 soạn cho lịch Khóa 4. Chỗ slide ghi "Ngày 22", "Ngày 23" hay "đã học ở Ngày …" là số buổi của K4, không phải buổi Day 23 của K5; bài lab này không dùng các số buổi đó.

Dùng lại sản phẩm AI nhóm đã làm ở các buổi trước. Chưa có sản phẩm thì lấy một sản phẩm AI nhóm muốn làm, viết một câu mô tả ở README mục 1.

| Nhiệm vụ | Khi nào | Bạn làm ra | File |
|---|---|---|---|
| 0 · Gom đầu vào | Trên lớp, 5 phút | 6 đầu vào có hay chưa; chỉ số Sao Bắc Đẩu và 3 chỉ số đầu vào | `0-dau-vao.md` |
| 1 · Giả thuyết | Trên lớp, 12 phút | 5–10 việc viết thành giả thuyết có chỉ số, ngưỡng, ngày | `1-danh-sach-viec.md` bảng 1 |
| 2 · Ưu tiên | Trên lớp, 15 phút | Điểm RICE × 3 hệ số AI, thứ hạng, Tự làm / Mua / Chờ / Không làm | `1-danh-sach-viec.md` bảng 2 |
| 3 · Mức tự động | Trên lớp, 13 phút | 4 mức, cổng bằng con số, chi phí và biên theo mức | `2-muc-tu-dong.md` |
| 4 · Lộ trình sống | Trên lớp, 12 phút | Bảng 3 tầng, điều kiện dừng, lịch rà soát 30/60/90. Rà soát theo sự kiện và khám nghiệm trước: hoàn thiện ở nhà | `3-lo-trinh-ba-tang.md`, `4-ra-soat.md` |
| 5 · Slide lãnh đạo | Ở nhà | 5 ô kết luận trước, 1 slide, câu trả lời "Bao giờ xong?" | `5-slide-lanh-dao.md` |

Các nhiệm vụ nối vào nhau:

```
Đầu vào (NV0) → Giả thuyết (NV1) → Điểm ưu tiên (NV2) ─┐
                                                       ├→ Bảng 3 tầng + dừng + rà soát (NV4) → Slide lãnh đạo (NV5)
                     Mức tự động + cổng + chi phí (NV3)┘
```

## Sáu luật của bài

1. **Mỗi việc là một giả thuyết**, không phải tên tính năng: kết quả, chỉ số, ngưỡng, ngày.
2. **Chấm theo bằng chứng đang có, không theo hy vọng.** Không chắc thì chọn mức thấp hơn; chưa có số liệu đo hoặc lý do rất chắc thì tự tin tối đa 0,8.
3. **Script tính, người quyết.** Điểm là điểm khởi đầu để thảo luận. Đổi thứ hạng là bình thường nhưng phải ghi lý do.
4. **Cổng có đủ 4 phần:** chỉ số, ngưỡng, cỡ mẫu, người xác nhận. 0 lỗi trên n ca chỉ chứng minh lỗi dưới khoảng 3/n.
5. **Chỉ tầng Bây giờ có ngày giao.** Điều kiện dừng viết theo mẫu NẾU – VÀO – THÌ, đo được ở quy mô thử.
6. **Không bịa số, repo Public.** Số từ buổi trước ghi nguồn; ước lượng ghi là ước lượng. Không đưa dữ liệu khách hàng thật.

## Lý thuyết ngày 23 dùng ở đâu

| Phần lý thuyết | Slide | Dùng ở |
|---|---|---|
| Năm đầu vào; chỉ số Sao Bắc Đẩu | trang 30–31 | Nhiệm vụ 0 |
| Mẫu câu giả thuyết; cây cơ hội – giải pháp; ví dụ từng bước | trang 23–25 | Nhiệm vụ 1 |
| Việc dễ bị "nuốt", việc bền | trang 18 | Nhiệm vụ 1–2 |
| RICE; ba hệ số AI; cách chấm; ví dụ tính điểm | trang 33, 35–38 | Nhiệm vụ 2 |
| Tự làm, mua sẵn hay chờ; năm lỗi khi chấm | trang 40–41 | Nhiệm vụ 2 |
| Bốn mức tự động; cổng đánh giá; cỡ mẫu | trang 47, 51–52 | Nhiệm vụ 3 |
| Điều kiện cần trước mỗi mức; Luật Trí tuệ nhân tạo | trang 54–55 | Nhiệm vụ 3 |
| Mức tự động quyết định chi phí mỗi việc | trang 57 | Nhiệm vụ 3 |
| Ba tầng; 8 dòng của tầng Bây giờ; bảng mẫu | trang 63–65 | Nhiệm vụ 4 |
| Điều kiện dừng; khám nghiệm trước; rà soát | trang 66–69 | Nhiệm vụ 4 (khám nghiệm trước là phần repo thêm, lấy từ lý thuyết trang 67) |
| Một slide cho lãnh đạo; "Bao giờ xong?" | trang 70–72 | Nhiệm vụ 5 |

## Thuật ngữ cần nhớ

| Thuật ngữ | Nghĩa |
|---|---|
| Giả thuyết | Điều ta tin là đúng nhưng chưa chứng minh, kèm chỉ số và ngưỡng |
| Chỉ số Sao Bắc Đẩu | Một chỉ số chính thể hiện giá trị sản phẩm mang lại cho khách |
| RICE | Độ phủ × Tác động × Mức tự tin ÷ Công sức |
| Sẵn sàng dữ liệu, đánh giá | Đã có dữ liệu được phép dùng; đã có bộ đề và cách đo đúng sai (0–1) |
| Rủi ro bị nuốt | Khả năng mô hình nền hoặc nền tảng lớn làm thay việc này trong 12 tháng (0–1) |
| Mức tự động | AI được tự làm đến đâu, con người còn làm gì: Gợi ý → Hỗ trợ có duyệt → Tự động một phần → Tự động có giám sát |
| Cổng đánh giá | Chỉ số, ngưỡng, cỡ mẫu, người xác nhận để được lên mức |
| Quy tắc ba | 0 lỗi trên n ca: tỷ lệ lỗi thật vẫn có thể đến khoảng 3/n |
| Điều kiện dừng | Một trạng thái đo được và một ngày; không đạt thì dừng, đổi hướng hoặc lùi mức |
| Khám nghiệm trước | Giả định dự án đã thất bại, tìm lý do trước khi bắt đầu |

Số thứ tự file trong `ngay-23/` khác số nhiệm vụ (Nhiệm vụ 3 ở file `2-…`, Nhiệm vụ 4 ở file `3-…` và `4-…`). Xem bảng file ở README.

Thang điểm ở [RUBRIC.md](../RUBRIC.md).
