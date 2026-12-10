# Quyết định lộ trình trợ lý đặt vé Zalo

## Kết luận

Duyệt Mức 1 đến ngày 2027-01-10: critical = 0%, exact-match ≥ 85% trên 26 ca. Quyết định Mức 2 ngày 2027-02-09 sau shadow ≥ 1.000 ca.

## Ba việc chính

- Bây giờ: guardrail lịch tuyến, regression và hàng đợi nhân viên.
- Tiếp theo: shadow mode, đo escalation và thời gian duyệt.
- Sau này: Mức 3 có giám sát, chỉ mở sau cổng 2.000 ca.

## Cần gì

QA, trưởng vận hành, dashboard, quyền rollback và 4 phút duyệt mỗi ca. Chi phí nền ước lượng 1.500 đồng/ca; cần thay bằng CS9.

## Rủi ro và kiểm chứng

AI bịa giờ/tuyến hoặc xác nhận khống. Kiểm critical trên từng lô; một lỗi là dừng nâng mức và lùi về Mức 0.

## Lịch quyết định

Rà ngày 30, 60, 90 và ngay khi model bị ngừng, giá đổi, đối thủ ra tính năng tương tự hoặc có quy định mới.
