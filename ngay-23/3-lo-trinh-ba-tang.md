# 4 · Bảng Bây giờ / Tiếp theo / Sau này

| Dòng | Bây giờ (0–3 tháng) | Tiếp theo (3–6 tháng) | Sau này (6–12 tháng) |
|---|---|---|---|
| 1. Việc chính | Bổ sung guardrail lịch tuyến, regression 26 ca và hàng đợi duyệt. | Shadow mode với ≥ 500 hội thoại để đánh giá Mức 2. | Khám phá Mức 3 có giám sát trên các tuyến/ngôn ngữ mới. |
| 2. Giả thuyết | Ta tin rằng khóa giờ/tuyến và chuyển ca mơ hồ cho người sẽ giữ critical = 0% mà vẫn đạt exact-match ≥ 85%. | Ta tin rằng shadow mode cho phép tự gửi ca an toàn mà không tăng khiếu nại. | Ta tin rằng monitoring drift và mẫu giám sát giúp mở rộng tự động mà vẫn giữ an toàn. |
| 3. Chỉ số và ngưỡng | 26 ca: critical = 0%, exact-match ≥ 85%, judge ≥ 1,5/2, 0 regression nhóm nặng. | ≥ 1.000 ca: critical = 0%, case_pass ≥ 90%, escalation đúng ≥ 95%, median ≤ 5 phút. | ≥ 2.000 ca: critical = 0%, case_pass ≥ 95%, escalation ≥ 98%, khiếu nại ≤ 1%. |
| 4. Mức tự động | Từ Mức 0 lên Mức 1; nhân viên duyệt 100%. | Từ Mức 1 lên Mức 2 cho ca đủ điều kiện; mẫu 10% và ca cờ vẫn do người duyệt. | Từ Mức 2 lên Mức 3 chỉ khi hội đồng phát hành chấp thuận; mẫu 5% và cảnh báo realtime. |
| 5. Cổng đánh giá | Trên ≥ 500 ca duyệt: critical = 0%, exact-match ≥ 85%, judge ≥ 1,5/2; trưởng ca xác nhận. | Trên ≥ 1.000 ca: critical = 0%, case_pass ≥ 90%, escalation ≥ 95%; QA và vận hành xác nhận. | Trên ≥ 2.000 ca: critical = 0%, case_pass ≥ 95%, escalation ≥ 98%, khiếu nại ≤ 1%; hội đồng phát hành xác nhận. |
| 6. Điều kiện cần | Bộ 26 ca, prompt/lịch tuyến đã version hóa, log, giao diện sửa, nhân viên duyệt và checklist dữ liệu cá nhân. | Dashboard, phân quyền, rollback, chính sách lưu/xóa dữ liệu, ca cờ đỏ có người trực. | Audit log bất biến, cảnh báo drift, lịch trực, quy trình sự cố và kiểm tra công bằng theo tuyến/ngôn ngữ. |
| 7. Căn cứ kinh tế | Ước lượng mô hình + hạ tầng 1.500 đồng/ca; Mức 1 3.500 đồng/ca, biên 82,5% trên giá trị 20.000 đồng. | Mức 2 2.300 đồng/ca, biên 88,5%; chỉ triển khai sau cổng 1.000 ca. | Mức 3 1.900 đồng/ca, biên 90,5%; giá trị và chi phí đều là ước lượng, cần thay bằng CS9. |
| 8. Điều kiện dừng | **NẾU** đến ngày 2027-01-10 critical > 0% hoặc exact-match < 85% **THÌ** dừng nâng mức, sửa guardrail và lùi về Mức 0. | **NẾU** tại ngày 2027-02-09 case_pass < 90% hoặc escalation < 95% **THÌ** không lên Mức 2, giữ Mức 1 và mở phân tích lỗi. | **NẾU** drift theo tuyến vượt 5% hoặc khiếu nại > 1% trong hai kỳ **THÌ** không mở rộng, lùi Mức 1 và đánh giá lại điều kiện. |

- Ngày giao của tầng Bây giờ: **ngày 30, 2027-01-10**
- Ngày ra quyết định của tầng Tiếp theo: **ngày 60, 2027-02-09**
