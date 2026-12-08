# Nhiệm vụ 4 · Bảng ba tầng, điều kiện dừng, lịch rà soát (12 phút)

File: [`ngay-23/3-lo-trinh-ba-tang.md`](../ngay-23/3-lo-trinh-ba-tang.md) và [`ngay-23/4-ra-soat.md`](../ngay-23/4-ra-soat.md). Slide trang 63–69, 83.

## Làm gì

1. Điền bảng: mỗi tầng 1–2 việc lấy từ danh sách việc và các mức tự động.
2. Dòng "Căn cứ kinh tế": lấy số từ CS9 và biên theo mức ở bảng C của Nhiệm vụ 3.
3. Điều kiện dừng tầng Bây giờ: **thời điểm + chỉ số + ngưỡng**, đo được với quy mô thử nghiệm.
4. Lịch rà soát: trên lớp điền 3 dòng ngày 30/60/90. Bốn dòng theo sự kiện hoàn thiện ở nhà.
5. Ở nhà: khám nghiệm trước, 3 lý do dự án có thể thất bại, mỗi lý do đưa vào lộ trình.
6. Ghi **ngày giao** của tầng Bây giờ và **ngày ra quyết định** của tầng Tiếp theo ở hai dòng dưới bảng.

**Hết giờ thì ưu tiên:** (1) 8 dòng tầng Bây giờ, nhất là dòng 8 điều kiện dừng; (2) ngày giao và ngày ra quyết định; (3) rà soát ngày 30/60/90. Phần còn lại làm ở nhà, trước hạn nộp.

## Ba tầng, ba mức cam kết

| Tầng | Cam kết | Viết gì |
|---|---|---|
| Bây giờ · 0–3 tháng | Cam kết, có ngày giao | Đủ 8 dòng |
| Tiếp theo · 3–6 tháng | Định hướng | Giả thuyết, chỉ số, **ngày ra quyết định**; chưa hứa ngày giao |
| Sau này · 6–12 tháng | Khám phá | Ít chi tiết, **không ghi ngày**; điều kiện để xem lại hoặc bỏ |

Càng xa càng khó đoán: lúc mới có ý tưởng, ước lượng có thể sai 4 lần về mỗi phía. Với AI còn thêm mô hình, dữ liệu và chất lượng đầu ra chưa đo.

## Tám dòng của tầng Bây giờ

| Dòng | Câu hỏi |
|---|---|
| 1. Việc chính | Làm gì trong 3 tháng? |
| 2. Giả thuyết | Ta tin điều gì? |
| 3. Chỉ số và ngưỡng | Đo bằng gì, bao nhiêu là đạt? |
| 4. Mức tự động | Từ mức nào lên mức nào? |
| 5. Cổng đánh giá | Điều kiện để lên mức? |
| 6. Điều kiện cần | Dữ liệu, hạ tầng, tuân thủ gì phải có trước? |
| 7. Căn cứ kinh tế | Vì sao đáng làm? Số liệu nào? |
| 8. Điều kiện dừng | Khi nào dừng hoặc đổi hướng? |

## Điều kiện dừng: một trạng thái và một ngày

> **NẾU** [chỉ số] [vượt hoặc không đạt ngưỡng] **VÀO** [ngày] **THÌ** [dừng / đổi hướng / lùi mức]

| Viết chưa tốt | Viết tốt |
|---|---|
| "Nếu không hiệu quả thì sẽ xem lại." | "NẾU hết tháng thứ 3 doanh thu bình quân dưới 951 nghìn mỗi cửa hàng, hoặc AI xử lý dưới 30% tin nhắn, THÌ dừng mở rộng và thiết kế lại gói giá." |
| "Đo tỷ lệ rời bỏ với 30 cửa hàng trong 3 tháng." | Quá ít cửa hàng, quá ít thời gian để tỷ lệ rời bỏ có ý nghĩa. Chọn chỉ số đo được ở quy mô thử. |

## Lịch rà soát

| Khi nào | Nhìn gì |
|---|---|
| Ngày 30 | AI xử lý được bao nhiêu? |
| Ngày 60 | Đã qua cổng chưa? |
| Ngày 90 | Đi tiếp, sửa, đổi hướng hay dừng? |
| Có mô hình mới hoặc mô hình bị báo ngừng | Chạy lại bộ đề, tính lại chi phí mỗi việc (5 bước ở [bản mẫu](02-example.md#nhiệm-vụ-4--khi-có-mô-hình-mới-slide-trang-69)) |
| Giá đổi | Tính lại biên theo mức; có nên hạ giá hay lên mức sớm hơn? |
| Đối thủ, nền tảng ra tính năng tương tự | Bỏ việc bị nuốt, hoặc chuyển sang Mua |
| Quy định mới | Thêm biện pháp kiểm soát và bằng chứng; ghi hạn tuân thủ thành mốc cứng |

Mỗi mô hình có "hạn dùng" khoảng 1–1,5 năm (slide trang 17). Đổi mô hình chắc chắn sẽ xảy ra, nên phải có tên trong lộ trình, có người làm.

## Khám nghiệm trước

Phần repo thêm, lấy từ lý thuyết slide trang 67; làm ở nhà. Giả định 12 tháng sau dự án đã thất bại. Mỗi người tự viết vài lý do, rồi chọn 3 (repo đặt số 3 cho vừa bài). Mỗi lý do đưa vào đúng một chỗ:

- lý do lớn nhất → **điều kiện dừng**;
- lý do có thể phòng → **việc ở tầng Bây giờ**;
- lý do ngoài tầm → **rủi ro theo dõi** (một dòng rà soát theo sự kiện).

## Bảy lỗi hay gặp

| Lỗi | Sửa |
|---|---|
| Lộ trình là danh sách tính năng | Viết lại theo mẫu câu giả thuyết |
| Cổng chung chung: "khi AI đủ tốt" | Thêm chỉ số, ngưỡng, cỡ mẫu, người xác nhận |
| Hứa ngày cho tầng Sau này | Bỏ ngày; ghi điều kiện để xem lại |
| Bỏ quên việc chìm | Ghi dữ liệu, hạ tầng, tuân thủ thành việc |
| Không có điều kiện dừng | Viết NẾU – VÀO – THÌ |
| Điều kiện dừng không đo được ở quy mô thử | Chọn chỉ số đo được với số khách thử |
| Chỉ rà soát cuối năm | Thêm rà soát theo sự kiện |

## Tự kiểm

- [ ] Đủ 8/8 ô của tầng Bây giờ
- [ ] Điều kiện dừng tầng Bây giờ có chỉ số, ngưỡng, thời điểm
- [ ] Tầng Tiếp theo có ngày ra quyết định; tầng Sau này không có ngày
- [ ] Có dòng ngày giao (tầng Bây giờ) và ngày ra quyết định (tầng Tiếp theo)
- [ ] Trên lớp: rà soát 30/60/90 có chỉ số, quyết định, người quyết
- [ ] Commit repo làm chung trước khi hết giờ
- [ ] Ở nhà: đủ 7 dòng rà soát và 3 lý do khám nghiệm trước
