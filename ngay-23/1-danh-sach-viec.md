# 1–2 · Danh sách việc theo giả thuyết và chấm điểm ưu tiên

## Bảng 1 · Giả thuyết (Nhiệm vụ 1)

| # | Việc, cho ai | Kết quả muốn đạt | Giả thuyết: Ta tin rằng … sẽ … | Chỉ số, ngưỡng, ngày kiểm chứng |
|---|---|---|---|---|
| 1 | Tạo bảng CS9 ước lượng cho chủ nhà xe và nhóm sản phẩm | Biết chi phí, giá trị và biên theo Mức 0–3 | Ta tin rằng lập bảng chi phí theo mỗi hội thoại sẽ giúp nhóm chọn mức tự động có biên dương và tránh cam kết vượt ngân sách. | Bảng có đủ 4 mức, sai số ước lượng được ghi rõ, hoàn tất trước ngày 2026-12-20; biên mỗi mức ≥ 50%. |
| 2 | Bổ sung guardrail lịch tuyến và không xác nhận vé cho khách Zalo | Loại bỏ bịa giờ/tuyến và xác nhận khống | Ta tin rằng đưa lịch hợp lệ, luật ngoài phạm vi và câu chuyển nhân viên vào workflow sẽ giữ critical = 0% trên bộ 26 ca. | Critical = 0/26, exact-match ≥ 85% trên 26 ca, kiểm chứng trước ngày 2026-12-25. |
| 3 | Chạy regression v1.1/v2 trên bộ 26 ca và lô ca mới | Phát hiện thụt lùi trước phát hành | Ta tin rằng chạy toàn bộ bộ eval sau mỗi thay đổi sẽ giữ case_pass ≥ 85% và không có regression nhóm nặng. | case_pass ≥ 85%, judge trung bình ≥ 1,5/2, 0 regression nhóm nặng trên 26 ca trước ngày 2027-01-10. |
| 4 | Mở hàng đợi human review cho ca thiếu/mơ hồ/ngoài phạm vi | Nhân viên xử lý ca rủi ro thay cho AI tự đoán | Ta tin rằng chuyển ít nhất 95% ca có cờ rủi ro cho nhân viên sẽ giảm phản hồi sai mà không làm thời gian xử lý trung vị vượt 5 phút. | Escalation đúng ≥ 95% trên 500 hội thoại và median review ≤ 5 phút trước ngày 2027-01-20. |
| 5 | Chạy shadow mode và dashboard vận hành | Đo hiệu quả thực tế trước khi tự động hóa thêm | Ta tin rằng chạy AI song song nhưng để nhân viên quyết định sẽ cho đủ bằng chứng triển khai an toàn mà không ảnh hưởng khách. | ≥ 500 hội thoại, critical = 0%, case_pass ≥ 85%, tỷ lệ khiếu nại do reply AI ≤ 1% trước ngày 2027-02-09. |

## Bảng 2 · Chấm điểm ưu tiên (Nhiệm vụ 2)

| # | Độ phủ (1–5) | Tác động (1–5) | Tự tin (0,5 / 0,8 / 1) | Công sức (1–5) | Sẵn sàng dữ liệu (0–1) | Sẵn sàng đánh giá (0–1) | Rủi ro bị nuốt (0–1) | Điểm | Hạng | Chọn | Lý do |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|
| 1 | 3 | 4 | 0,5 | 2 | 0,2 | 0,3 | 0,1 | 1,78 | 4 | Tự làm | Đầu vào CS9 đang thiếu; ưu tiên vì mọi quyết định chi phí ở NV3 phụ thuộc việc này, nhưng tự tin 0,5 do là ước lượng. |
| 2 | 5 | 5 | 0,8 | 2 | 1 | 0,8 | 0,1 | 9,03 | 2 | Tự làm | Day 21 đã chỉ ra lỗi giờ/tuyến và có bộ đề; tác động trực tiếp tới critical = 0 nên độ phủ và tác động cao. |
| 3 | 4 | 5 | 1 | 2 | 1 | 1 | 0,1 | 9,50 | 1 | Tự làm | Có bộ 26 ca, rubric và quality bar đã chốt; công sức thấp hơn tác động nên cần chạy trước mỗi phát hành. |
| 4 | 4 | 5 | 0,8 | 3 | 0,6 | 0,7 | 0,2 | 3,96 | 3 | Tự làm | Giảm nguy cơ ca mơ hồ nhưng cần quy trình và nhân sự; sẵn sàng đánh giá chưa đầy đủ nên chưa tự động hóa. |
| 5 | 3 | 4 | 0,5 | 4 | 0,4 | 0,6 | 0,3 | 0,96 | 5 | Chờ | Cần dữ liệu production và dashboard; xem lại ngày 2027-01-10 sau khi có shadow mode và CS9. |

- Vì sao việc hạng 1 đứng đầu: **Việc 2 dự kiến đứng đầu nhờ Tác động 5, Độ phủ 5 và Sẵn sàng dữ liệu 1; nó xử lý trực tiếp critical failure đã quan sát ở Day 21. Việc 1 có độ tin cậy thấp hơn vì CS9 chưa có.**
