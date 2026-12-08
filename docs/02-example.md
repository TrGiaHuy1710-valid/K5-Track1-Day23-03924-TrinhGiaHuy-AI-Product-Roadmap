# Bản mẫu · Trợ lý AI trả lời tin nhắn cho cửa hàng nhỏ

Ví dụ từ slide ngày 23, nối tiếp bài kinh tế sản phẩm (CS9). Mọi con số dưới đây lấy từ slide; chỗ nào slide không có số thì để trống, không bổ sung. Đây là bản để đối chiếu cách điền, không phải đáp án để chép: sản phẩm của nhóm bạn khác, số của nhóm bạn khác.

## Nhiệm vụ 0 · Chỉ số (slide trang 31)

- Chỉ số Sao Bắc Đẩu: số câu hỏi của khách được trả lời đúng trong 5 phút mỗi tuần.
- Chỉ số đầu vào: tỷ lệ AI tự xử lý, tỷ lệ đúng, thời gian phản hồi, số cửa hàng hoạt động.

## Nhiệm vụ 1 · Một việc viết thành giả thuyết (slide trang 25)

Slide trang 25 gọi đây là "việc số 1" trong file mẫu; trên bảng điểm ở slide trang 38, việc này xếp hạng 2.

| # | Việc, cho ai | Kết quả muốn đạt | Giả thuyết | Chỉ số, ngưỡng, ngày kiểm chứng |
|---|---|---|---|---|
| 2 | Tự trả lời câu hỏi giá và tồn kho cho cửa hàng nhỏ | Giảm 50% tin nhắn chủ cửa hàng phải tự trả lời | Ta tin rằng câu hỏi giá, tồn kho chiếm hơn nửa tin nhắn; AI trả lời đúng sẽ giải phóng thời gian của chủ cửa hàng | AI tự xử lý ≥ 50% tin nhắn, sai < 3%, ở mốc ngày 90 của thử nghiệm |

Thiếu cột cuối thì chưa đạt: không có chỉ số, ngưỡng và ngày thì không biết khi nào xong, khi nào dừng.

## Nhiệm vụ 2 · Chấm điểm (slide trang 37–38)

Công thức: **Điểm = Độ phủ × Tác động × Tự tin ÷ Công sức × (0,5 + 0,5 × Sẵn sàng trung bình) × (1 − 0,5 × Rủi ro bị nuốt)**

| Việc | Điểm cơ bản | Nhân hệ số AI | Điểm |
|---|---|---|---|
| A · Gợi ý câu trả lời cho nhân viên duyệt | 5 × 4 × 1 ÷ 1 = 20 | 20 × (0,5 + 0,5 × 0,75) × (1 − 0,5 × 0,3) | 14,88 |
| B · Tự trả lời câu hỏi giá, tồn kho | 5 × 5 × 0,8 ÷ 2 = 10 | 10 × (0,5 + 0,5 × 0,7) × (1 − 0,5 × 0,2) | 7,65 |

Slide chỉ cho **sẵn sàng trung bình** (0,75 và 0,7), không tách riêng dữ liệu và đánh giá. Trong bài của bạn, chấm riêng hai cột; script lấy trung bình.

Bảng điểm đầy đủ của bản mẫu (slide trang 38). Slide không công bố đầu vào của việc 3–7, chỉ có điểm và lý do:

| Việc | Điểm | Hạng | Chọn | Vì sao |
|---|---|---|---|---|
| Gợi ý câu trả lời cho nhân viên duyệt | 14,88 | 1 | Tự làm | Công sức thấp, mức tự tin cao |
| Tự trả lời câu hỏi giá, tồn kho | 7,65 | 2 | Tự làm | Dữ liệu giá, tồn kho riêng của từng cửa hàng: khó bị nuốt |
| Kiểm chứng phí vượt hạn mức với khách dùng nhiều | 6,59 | 3 | Tự làm | Kiểm chứng biến nguy hiểm nhất của CS9; gần như không phải xây |
| Tóm tắt hội thoại cuối ngày | 3,26 | 4 | Mua | Rủi ro bị nuốt 0,8: dùng tính năng có sẵn của mô hình nền |
| Gửi tin chăm sóc lại khách cũ | 1,70 | 5 | Tự làm | Để sau: cần dữ liệu mua hàng và tuân thủ quy định gửi tin |
| Chốt đơn tự động trong hội thoại | 1,58 | 6 | Chờ | Cần Mức 2 ổn định và tích hợp kho, đơn hàng |
| Trợ lý trả lời mọi câu hỏi chung | 0,36 | 7 | Không làm | Chỉ số không có ngưỡng; rủi ro bị nuốt 0,9 |

Để ý: việc hạng 4 được chọn **Mua** chứ không tự làm. Thứ hạng không tự quyết định lựa chọn; cột lý do mới là thứ lãnh đạo sẽ hỏi.

## Nhiệm vụ 3 · Bốn mức và chi phí theo mức (slide trang 47, 51, 57, 65)

| Mức | AI làm gì | Người làm gì | Cổng để lên mức này | % duyệt |
|---|---|---|---|---|
| Mức 0 · Gợi ý | Soạn sẵn câu trả lời | Đọc, sửa, quyết định gửi mọi tin | Không cần | 100% |
| Mức 1 · Hỗ trợ có duyệt | Tự gửi câu hỏi giá, tồn kho | Duyệt mẫu 20% và mọi ca AI không chắc | Nhân viên phải sửa < 15% trên ≥ 500 hội thoại; sai giá = 0 | 25% |
| Mức 2 · Tự động một phần | Tự xử lý 3 nhóm câu hỏi, tự chuyển người khi không chắc | Xử lý ca chuyển lên; kiểm tra ngẫu nhiên 5% | Đúng ≥ 97% trên ≥ 500 ca của bộ đề | 10% |
| Mức 3 · Tự động có giám sát | Tự chốt đơn đơn giản | Theo dõi bảng số liệu, xử lý ngoại lệ | So sánh với nhóm không dùng | 5% |

Cột % duyệt lấy từ bảng chi phí ở slide trang 57. Mức 1 ghi duyệt mẫu 20% (slide trang 47) nhưng % duyệt là 25% (slide trang 57): phần chênh có thể là các ca AI không chắc, slide không tách hai phần này. Cổng Mức 2 và Mức 3 lấy từ slide trang 65; ô "Không cần" của Mức 0 là repo ghi. Slide trang 51 nói cổng phải có người xác nhận; bản mẫu chưa ghi người xác nhận, bài của bạn phải ghi.

Chi phí mỗi việc (slide trang 57): 73 đ + 190 đ + % duyệt × 1.500 đ (mỗi lần duyệt 1,5 phút × 60.000 đ/giờ). Slide chỉ ghi "73 + 190", số liệu từ CS9; repo hiểu 73 đ là mô hình, 190 đ là hạ tầng.

| Mức | Chi phí mỗi việc | Biên lợi nhuận |
|---|---|---|
| Mức 0 · duyệt 100% | ≈ 1.763 đ | −12% |
| Mức 1 · duyệt 25% | ≈ 638 đ | 59% |
| Mức 2 · duyệt 10% | ≈ 413 đ | 74% |
| Mức 3 · duyệt 5% | ≈ 338 đ | 78% |

Kết luận của bản mẫu: biên ≥ 60% chỉ có từ Mức 2, nên Mức 0–1 phải ngắn và nhỏ. Slide không ghi doanh thu mỗi việc. Suy ngược từ bốn biên đã làm tròn thì doanh thu nằm trong khoảng 1.568–1.572 đ; chạy thử script với 1.570 đ sẽ ra đúng cả bốn biên ở bảng trên. Đây là số suy ra, không phải số của slide.

## Nhiệm vụ 4 · Bảng ba tầng (slide trang 64–66)

| Dòng | Bây giờ (0–3 tháng) | Tiếp theo (3–6 tháng) | Sau này (6–12 tháng) |
|---|---|---|---|
| 1. Việc chính | Gợi ý + tự trả lời giá, tồn kho + kiểm chứng phí vượt hạn mức | AI tự xử lý 3 nhóm câu hỏi, tự chuyển người khi khó | Nhắn tin chăm sóc khách cũ; thử chốt đơn tự động |
| 2. Giả thuyết | Giải phóng thời gian chủ cửa hàng thì họ trả tiền đều | | |
| 3. Chỉ số và ngưỡng | AI xử lý ≥ 50% tin giá, tồn kho; nhân viên sửa < 15% | | |
| 4. Mức tự động | Mức 0 → 1 | Mức 2 | Mức 2–3 |
| 5. Cổng đánh giá | ≥ 500 hội thoại; sửa < 15%; sai giá = 0 | Đúng ≥ 97% trên ≥ 500 ca của bộ đề | So sánh với nhóm không dùng |
| 6. Điều kiện cần | Kết nối Zalo OA; kho giá; bộ đề 200 ca; báo khách đang trò chuyện với AI | | |
| 7. Căn cứ kinh tế | Mức 1 biên 59%; kịch bản xấu hết tiền ở tháng thứ 10 → chỉ thử 30 cửa hàng | Mở rộng khi lên Mức 2 (biên 74%) và doanh thu bình quân ≥ 951 nghìn | Chỉ làm nếu giữ biên lợi nhuận ≥ 60% |
| 8. Điều kiện dừng | NẾU hết tháng thứ 3 doanh thu bình quân dưới 951 nghìn mỗi cửa hàng, hoặc AI xử lý dưới 30% tin nhắn, THÌ dừng mở rộng và thiết kế lại gói giá | Khiếu nại > 2% → lùi về Mức 1 | Đối thủ ra tính năng miễn phí → bỏ |

Ô trống là chỗ slide không ghi. Bài của bạn phải điền đủ 8 dòng tầng Bây giờ; tầng Tiếp theo cần giả thuyết, chỉ số và ngày ra quyết định.

## Nhiệm vụ 4 · Khi có mô hình mới (slide trang 69)

1. Chạy lại bộ đề và tập giữ kín trên mô hình mới (kỹ sư).
2. Tính lại chi phí mỗi việc và biên theo từng mức (quản lý sản phẩm).
3. Xem lại rủi ro bị nuốt: mô hình mới có làm sẵn việc nào trong danh sách không (quản lý sản phẩm).
4. Chấm lại các việc bị ảnh hưởng, cập nhật bảng lộ trình, ghi lý do đổi (cả nhóm).
5. Báo người dùng khi hành vi thay đổi; theo dõi khiếu nại 2 tuần (vận hành).

## Nhiệm vụ 5 · Trả lời "Bao giờ xong?" (slide trang 72)

- **Chưa tốt:** "Tháng 9 xong tự động chốt đơn." Hứa ngày cho việc ở tầng Sau này, chưa qua cổng nào.
- **Tốt:** "Ngày 90 có quyết định mở rộng nếu qua cổng: AI tự xử lý ≥ 50%, sai giá = 0 trên 500 hội thoại. Chưa qua thì ngày 60 em báo trước; mức lỗ tối đa là [số tiền]."
