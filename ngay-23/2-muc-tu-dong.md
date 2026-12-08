# 3 · Các mức tự động và cổng đánh giá

> Điền theo [Nhiệm vụ 3](../docs/06-nhiem-vu-3-muc-tu-dong.md). Mức được định nghĩa theo **người làm gì**, không theo độ "thông minh" của AI. Cổng đánh giá đủ 4 phần: **chỉ số, ngưỡng, cỡ mẫu, người xác nhận**.

## A · Bốn mức tự động của sản phẩm

Cột "% việc có người duyệt" ghi số phần trăm, ví dụ `25%`. Mức 0 là điểm xuất phát nên không cần cổng.

| Mức | AI làm gì | Người làm gì | Cổng để lên mức này | Điều kiện cần: dữ liệu, hạ tầng, tuân thủ, con người | % việc có người duyệt | Ai duyệt |
|---|---|---|---|---|---|---|
| Mức 0 · Gợi ý | <!-- Điền --> | <!-- Điền --> | Không cần: điểm xuất phát | <!-- Điền --> | 100% | <!-- Điền --> |
| Mức 1 · Hỗ trợ có duyệt | <!-- Điền --> | <!-- Điền --> | <!-- Điền: chỉ số + ngưỡng + cỡ mẫu + người xác nhận. Ví dụ: 0 lỗi nghiêm trọng trên 1.000 ca (lỗi thật < 0,3%), trưởng nhóm sản phẩm xác nhận --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> |
| Mức 2 · Tự động một phần | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> |
| Mức 3 · Tự động có giám sát | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> | <!-- Điền --> |

## B · Số đầu vào để tính chi phí mỗi việc

Ghi số, đơn vị đồng (hoặc đổi tất cả sang cùng một đơn vị). Viết `80.000`, `80k` hoặc `80 nghìn`; đừng viết `80` khi ý là 80 nghìn. "Việc" là một đơn vị công việc AI xử lý, ví dụ một hội thoại, một hồ sơ.

- Chi phí mô hình mỗi việc: <!-- Điền: số -->
- Chi phí hạ tầng, công cụ khác mỗi việc: <!-- Điền: số -->
- Số phút mỗi lần duyệt: <!-- Điền: số -->
- Chi phí một giờ của người duyệt: <!-- Điền: số -->
- Doanh thu hoặc giá trị mỗi việc: <!-- Điền: số. Không có doanh thu: phút tiết kiệm ÷ 60 × chi phí giờ, ghi là ước lượng ở dòng Nguồn -->
- Nguồn các số trên: <!-- Điền: file CS9 của nhóm (dòng nào) hoặc "ước lượng của nhóm: …" -->

## C · Chi phí mỗi việc và biên lợi nhuận theo mức

Để trống: chạy `python3 scripts/tinh_diem.py --ghi`. Công thức: chi phí = mô hình + hạ tầng + % duyệt × (phút ÷ 60 × chi phí giờ); biên = 1 − chi phí ÷ doanh thu.

| Mức | % duyệt | Chi phí mỗi việc | Biên lợi nhuận |
|---|---|---|---|
| Mức 0 | | | |
| Mức 1 | | | |
| Mức 2 | | | |
| Mức 3 | | | |

- Kết luận từ bảng C: <!-- Điền: biên đạt mức nhóm cần từ mức nào; vậy mức nào phải ngắn, mức nào là đích -->
