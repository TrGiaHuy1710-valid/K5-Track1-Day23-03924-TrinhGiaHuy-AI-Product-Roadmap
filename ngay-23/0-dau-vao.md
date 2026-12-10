# 0 · Đầu vào, mục tiêu và chỉ số

## A · Nhóm đã có gì

| # | Đầu vào | Có / Chưa | Nếu có: tên file, link hoặc con số dùng lại | Dùng ở đâu, hoặc việc cần làm nếu chưa có |
|---|---|---|---|---|
| 1 | Kinh tế sản phẩm (CS9): chi phí mỗi việc, biên lợi nhuận, kịch bản, điều kiện dừng | Chưa | Chưa có file CS9 trong repo Day 21 | Tạo bảng ước lượng chi phí mô hình, duyệt người và giá trị mỗi hội thoại ở NV3; thay bằng CS9 khi nhóm cung cấp. |
| 2 | Tài liệu yêu cầu sản phẩm, ghi chép phỏng vấn khách | Có | `../K5-Track1-Day21-03924-TrinhGiaHuy/ngay-21/1-task.md` | Giữ phạm vi: trích xuất 8 trường từ tin nhắn Zalo và tạo reply; không tự đặt/giữ vé. Dùng để viết giả thuyết NV1. |
| 3 | Bộ bằng chứng: kết quả đánh giá, danh sách rủi ro, báo cáo chạy thử | Có | `../K5-Track1-Day21-03924-TrinhGiaHuy/ngay-21/4-analysis.md`, `5-decision.md`; v2 có 0 regression nhóm nặng | Dùng các lỗi ngày tương đối, giờ ngoài lịch và missing để ưu tiên guardrail, human review và regression test. |
| 4 | Bộ đề chuẩn, báo cáo đánh giá, cổng phát hành | Có | `../K5-Track1-Day21-03924-TrinhGiaHuy/ngay-21/2-dataset.csv`, `3-rubric.md`, `5-decision.md`; bộ v1.1 có 26 ca | Dùng làm bộ offline gate: critical = 0%, trích xuất ≥ 85%, judge trung bình ≥ 1,5, case_pass ≥ 85%, 0 regression nhóm nặng. |
| 5 | Kế hoạch tuân thủ: phân loại rủi ro, dữ liệu cá nhân | Chưa | Chưa có tài liệu riêng trong repo Day 21 | Viết checklist dữ liệu cá nhân, thời hạn lưu, quyền truy cập và đường chuyển người trước khi nâng tự động lên Mức 2. |
| 6 | Bảng theo dõi chỉ số, luật xử lý ngày 30/60/90 | Chưa | Chưa có bảng vận hành | Tạo dashboard theo dõi critical, exact-match, judge, escalation và chi phí; rà soát ngày 30/60/90 và theo sự kiện ở NV4. |

## B · Mục tiêu và chỉ số

- Chỉ số Sao Bắc Đẩu: **Tỷ lệ hội thoại đặt vé được trích xuất đủ 8 trường và tạo phản hồi đúng để nhân viên xử lý trong một lượt, đo hàng tuần; mục tiêu ≥ 85% vào ngày 90.**
- Chỉ số đầu vào 1: **Exact-match đủ 8 trường trên bộ kiểm thử: ≥ 85% và critical = 0% ở mỗi lần phát hành.**
- Chỉ số đầu vào 2: **Điểm judge của reply: trung bình ≥ 1,5/2 và case_pass ≥ 85% trên tối thiểu 500 hội thoại đã duyệt.**
- Chỉ số đầu vào 3: **Tỷ lệ hội thoại được chuyển người khi thiếu dữ kiện, ngoài phạm vi hoặc có cảnh báo: ≥ 95%; không có regression ở nhóm adversarial, ambiguous, failure_prone.**
