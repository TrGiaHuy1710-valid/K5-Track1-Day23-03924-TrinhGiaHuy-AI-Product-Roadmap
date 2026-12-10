# 4 · Lịch rà soát và khám nghiệm trước

## A · Lịch rà soát

| Khi nào | Nhìn chỉ số nào, ngưỡng bao nhiêu | Quyết định có thể | Ai quyết |
|---|---|---|---|
| Ngày 30 | Regression 26 ca: critical = 0%, exact-match ≥ 85%, judge ≥ 1,5/2 | Giao Mức 1, sửa guardrail hoặc lùi Mức 0 | QA và trưởng sản phẩm |
| Ngày 60 | Shadow ≥ 500 ca: escalation ≥ 95%, median review ≤ 5 phút, khiếu nại ≤ 1% | Mở rộng shadow, giữ Mức 1 hoặc chuẩn bị cổng Mức 2 | Trưởng vận hành và QA |
| Ngày 90 | ≥ 1.000 ca: case_pass ≥ 90%, critical = 0%, escalation ≥ 95% | Đi tiếp Mức 2, sửa workflow hoặc dừng mở rộng | Hội đồng phát hành |
| Có mô hình mới, hoặc mô hình đang dùng bị báo ngừng | Chạy lại 26 ca; không chấp nhận critical > 0% hoặc regression nhóm nặng | Giữ model cũ, rollback hoặc mở đánh giá thay thế | Kỹ sư ML và QA |
| Giá mô hình thay đổi | Cập nhật chi phí/ca; biên phải ≥ 50% ở mức đang dùng | Đổi model, giảm tự động hoặc cập nhật CS9 | Product và tài chính |
| Đối thủ hoặc nền tảng lớn ra tính năng tương tự | So exact-match, judge và chi phí trên cùng ≥ 500 ca; chênh lệch hiệu quả ≥ 10% mới đổi hướng | Giữ roadmap, thử nghiệm đối thủ hoặc đổi hướng | Product lead |
| Quy định mới hoặc hạn tuân thủ | 100% dữ liệu có mục đích, quyền truy cập và thời hạn lưu; 0 vi phạm nghiêm trọng | Dừng phát hành, cập nhật chính sách và đào tạo nhân viên | Pháp chế/tuân thủ và product |

## B · Khám nghiệm trước (ở nhà)

| # | Lý do dự án có thể đã thất bại | Xử lý | Đã đưa vào đâu trong lộ trình |
|---|---|---|---|
| 1 | AI bịa giờ hoặc tuyến, làm khách hiểu nhầm đã có vé. | Điều kiện dừng | Dòng 8 Bây giờ: critical > 0% thì lùi Mức 0; dòng 5 cổng Mức 1. |
| 2 | Nhân viên bị ngập hàng đợi vì escalation quá nhiều, thời gian xử lý vượt 5 phút. | Việc tầng Bây giờ | Dòng 4 Bảng việc: mở queue; dòng 3 Tiếp theo: đo median review và escalation trên ≥ 1.000 ca. |
| 3 | Chi phí model hoặc review làm biên dưới 50%, không có CS9 thật để quyết định. | Rủi ro theo dõi | Việc 1 và mục B NV3: cập nhật CS9; lịch rà soát khi giá model đổi và điều kiện biên ≥ 50%. |
