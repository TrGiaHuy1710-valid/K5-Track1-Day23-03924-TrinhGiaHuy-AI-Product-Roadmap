# 5 · Slide lộ trình cho lãnh đạo

## A · Năm ô của slide

| Ô | Nội dung |
|---|---|
| 1. Kết luận | Duyệt Mức 1 cho trợ lý Zalo đến ngày 2027-01-10: giữ critical = 0%, exact-match ≥ 85% trên 26 ca; quyết định Mức 2 vào ngày 2027-02-09 sau ≥ 1.000 ca. |
| 2. Ba việc chính | Bây giờ: guardrail + regression + hàng đợi người duyệt. · Tiếp theo: shadow ≥ 1.000 ca để xét Mức 2. · Sau này: Mức 3 có giám sát khi đạt cổng 2.000 ca. |
| 3. Cần gì | 1 QA, 1 trưởng vận hành, 4 phút duyệt/ca, dashboard và quyền rollback; chi phí nền 1.500 đồng/ca, các số kinh tế hiện là ước lượng vì chưa có CS9. |
| 4. Rủi ro lớn nhất | AI bịa giờ/tuyến hoặc xác nhận khống. Kiểm chứng bằng critical = 0% trên mỗi lô; chỉ một lỗi là dừng nâng mức và lùi về Mức 0. |
| 5. Khi nào xem lại | Rà ngày 30, 60, 90; rà ngay khi model bị ngừng, giá đổi, đối thủ ra tính năng tương tự hoặc có quy định mới. |

## B · Slide

- Link hoặc file slide: [Slide lãnh đạo](slide-lanh-dao.md)

## C · Tập trả lời hai câu hỏi của lãnh đạo

| Câu hỏi | Câu trả lời của tôi |
|---|---|
| Bao giờ xong? | Tầng Bây giờ giao ngày 2027-01-10; ngày 2027-02-09 quyết định có lên Mức 2 sau shadow và ≥ 1.000 ca. Tầng Sau này chỉ mở khi đạt cổng 2.000 ca, không cam kết ngày giao. |
| Nếu sai thì sao? | Nếu critical > 0%, case_pass dưới 90%, escalation dưới 95% hoặc khiếu nại vượt 1% thì dừng nâng mức, báo QA và lùi Mức 1/0; giới hạn chi phí theo biên tối thiểu 50%. |
