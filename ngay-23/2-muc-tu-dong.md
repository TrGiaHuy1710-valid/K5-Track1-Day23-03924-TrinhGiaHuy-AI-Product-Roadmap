# 3 · Các mức tự động và cổng đánh giá

## A · Bốn mức tự động của sản phẩm

| Mức | AI làm gì | Người làm gì | Cổng để lên mức này | Điều kiện cần: dữ liệu, hạ tầng, tuân thủ, con người | % việc có người duyệt | Ai duyệt |
|---|---|---|---|---|---:|---|
| Mức 0 · Gợi ý | Đọc tin nhắn, điền 8 trường và soạn reply nháp; không gửi hay xác nhận vé. | Nhân viên đọc toàn bộ tin nhắn, sửa mọi trường và tự gửi khách. | Không cần: điểm xuất phát | Bộ đề chuẩn, log đầy đủ, nhân viên có giao diện sửa và quyền bỏ qua AI. | 100% | Nhân viên đặt vé |
| Mức 1 · Hỗ trợ có duyệt | Trích xuất và đề xuất reply; đánh dấu ca ngoài phạm vi, thiếu trường hoặc giờ không hợp lệ. | Nhân viên duyệt mọi output trước khi gửi. | Trên ≥ 500 hội thoại đã duyệt: exact-match đủ 8 trường ≥ 85%, judge trung bình ≥ 1,5/2, critical = 0%, người quản lý vận hành xác nhận. | Bộ 26 ca + ≥ 500 ca thật đã ẩn danh; log phiên bản; checklist dữ liệu cá nhân; đủ nhân viên duyệt. | 25% | Trưởng ca và QA |
| Mức 2 · Tự động một phần | Tự gửi các ca đạt điều kiện an toàn: đủ trường, tuyến/giờ trong bảng, không có cờ mơ hồ; đẩy ca khác vào hàng đợi. | Nhân viên duyệt 100% ca bị gắn cờ và mẫu ngẫu nhiên 10% ca tự gửi. | Trên ≥ 1.000 hội thoại: critical = 0%, case_pass ≥ 90%, escalation đúng ≥ 95%, median xử lý ≤ 5 phút; bác sĩ sản phẩm/QA và trưởng vận hành cùng xác nhận. | Dataset gắn nhãn, kiểm soát truy cập, monitoring và rollback; chính sách lưu/xóa dữ liệu; ca cờ đỏ có người trực. | 10% | QA + trưởng vận hành |
| Mức 3 · Tự động có giám sát | Tự xử lý ca trong phạm vi đã khóa, tự chuyển ca rủi ro và báo cáo drift; không bao giờ tự đặt/giữ vé. | Người giám sát xem dashboard, mẫu 5% và mọi cảnh báo; có thể lùi ngay về Mức 1. | Trên ≥ 2.000 hội thoại trong shadow/production: critical = 0%, case_pass ≥ 95%, escalation đúng ≥ 98%, khiếu nại do reply ≤ 1%; hội đồng phát hành xác nhận. | Audit log bất biến, cảnh báo realtime, quyền thu hồi, đánh giá drift theo tuyến và ngôn ngữ; lịch trực và quy trình sự cố. | 5% | Hội đồng phát hành sản phẩm |

## B · Số đầu vào để tính chi phí mỗi việc

- Chi phí mô hình mỗi việc: **1.200 đồng**
- Chi phí hạ tầng, công cụ khác mỗi việc: **300 đồng**
- Số phút mỗi lần duyệt: **4 phút**
- Chi phí một giờ của người duyệt: **120.000 đồng**
- Doanh thu hoặc giá trị mỗi việc: **20.000 đồng**
- Nguồn các số trên: **ước lượng của nhóm để lập kế hoạch, chưa có CS9; mô hình 1.200 + hạ tầng 300 đồng/hội thoại, 4 phút duyệt và 120.000 đồng/giờ; giá trị 20.000 đồng/hội thoại là ước lượng thời gian tổng đài tiết kiệm, cần thay bằng CS9 khi có.**

## C · Chi phí mỗi việc và biên lợi nhuận theo mức

| Mức | % duyệt | Chi phí mỗi việc | Biên lợi nhuận |
|---|---:|---:|---:|
| Mức 0 | 100% | 9.500 | 53% |
| Mức 1 | 25% | 3.500 | 83% |
| Mức 2 | 10% | 2.300 | 89% |
| Mức 3 | 5% | 1.900 | 91% |

- Kết luận từ bảng C: **Với giá trị ước lượng 20.000 đồng, cả bốn mức có biên dương; Mức 0 chỉ là baseline có biên khoảng 52,5%, Mức 1 là đích ngắn hạn vì còn duyệt toàn bộ output, còn Mức 2–3 chỉ triển khai sau khi qua cổng an toàn.**
