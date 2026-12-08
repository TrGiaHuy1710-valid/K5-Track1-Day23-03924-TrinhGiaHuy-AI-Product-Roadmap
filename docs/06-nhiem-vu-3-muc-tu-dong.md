# Nhiệm vụ 3 · Các mức tự động và cổng đánh giá (13 phút)

File: [`ngay-23/2-muc-tu-dong.md`](../ngay-23/2-muc-tu-dong.md). Slide trang 45–57, 82.

Chọn **một việc chính** mà AI trực tiếp làm (thường là việc hạng 1 hoặc 2 có lựa chọn `Tự làm`) và thiết kế 4 mức tự động cho việc đó. Slide trang 82 mô tả 4 mức cho cả sản phẩm; repo thu hẹp về một việc cho vừa 13 phút. Việc hạng 1 là việc chìm (bộ đề, dữ liệu, tuân thủ) thì lấy việc AI làm có hạng cao nhất.

## Làm gì

1. **Bảng A:** mô tả 4 mức cho sản phẩm của nhóm: AI làm gì, người làm gì.
2. Viết **cổng đánh giá** cho Mức 1, 2, 3: chỉ số + ngưỡng + cỡ mẫu + người xác nhận.
3. Ghi **điều kiện cần** ở mỗi mức: dữ liệu, hạ tầng, tuân thủ, con người.
4. Ghi **% việc có người duyệt** và ai duyệt.
5. **Mục B:** điền 5 số đầu vào và nguồn. Chạy script để điền bảng C:

```bash
python3 scripts/tinh_diem.py --ghi
```

Windows: `py scripts/tinh_diem.py --ghi`. Làm trên web: tự tính theo công thức ở cuối trang, làm tròn đến đồng, biên làm tròn đến %.

6. Viết kết luận từ bảng C: biên đạt mức nhóm cần từ mức nào.

**Hết giờ thì ưu tiên:** cổng Mức 1–2 và mục B; điều kiện cần của Mức 3 viết ngắn.

**Nếu đã có** (slide trang 82): sơ đồ người duyệt từ buổi trước thì mức tự động phải khớp sơ đồ đó. **Chưa có bộ đề** thì xây bộ đề là việc đầu tiên của tầng Bây giờ.

## Bốn mức của khóa học

| Mức | AI làm gì | Người làm gì |
|---|---|---|
| Mức 0 · Gợi ý | Soạn sẵn | Đọc, sửa, quyết định mọi việc |
| Mức 1 · Hỗ trợ có duyệt | Tự làm phần dễ đã qua cổng | Duyệt mẫu và mọi ca AI không chắc |
| Mức 2 · Tự động một phần | Tự làm phần lớn, tự chuyển người khi không chắc | Xử lý ca chuyển lên; kiểm tra ngẫu nhiên |
| Mức 3 · Tự động có giám sát | Làm trọn trong phạm vi | Theo dõi bảng số liệu, xử lý ngoại lệ |

Mức được định nghĩa theo **vai trò của con người**, không theo độ thông minh của công nghệ. Mỗi chức năng (thu thập, phân tích, chọn quyết định, thực hiện) có thể ở mức khác nhau.

## Cổng đánh giá đủ 4 phần

> Ví dụ: lên Mức 1 khi tỷ lệ nhân viên phải sửa < 15% trên ≥ 500 hội thoại và sai giá = 0. Người xác nhận: trưởng nhóm sản phẩm, ghi ngày và bộ đề đã dùng. (Ngưỡng lấy từ slide trang 51; người xác nhận là ví dụ của repo.)

| Phần | Viết gì |
|---|---|
| Chỉ số | Tỷ lệ người phải sửa, tỷ lệ trả lời đúng, tỷ lệ khiếu nại |
| Ngưỡng | Chốt **trước** khi đo: < 15%, ≥ 97%, < 1% |
| Cỡ mẫu | Theo mức lỗi cần chứng minh (bảng dưới) |
| Người xác nhận | Vai trò chịu trách nhiệm ký đạt cổng. Repo Public: ghi vai trò, không cần ghi tên thật |

**Quy tắc ba:** không thấy lỗi nào trong n ca thì tỷ lệ lỗi thật vẫn có thể lên tới khoảng 3/n (độ tin cậy 95%).

| Số ca không lỗi | Lỗi thật có thể đến | Dùng cho |
|---|---|---|
| 100 | ≈ 3% | Chỉ đủ loại bản quá kém |
| 300 | ≈ 1% | Lỗi thường ở Mức 1 |
| 500 | ≈ 0,6% | Lỗi nghiêm trọng ở Mức 1 |
| 1.000 | ≈ 0,3% | Lỗi nghiêm trọng khi lên Mức 2–3 |
| 3.000 | ≈ 0,1% | Lỗi rất nghiêm trọng khi gần như không còn người duyệt |

Với tỷ lệ đúng: 97% trên 200 ca có khoảng tin cậy 93,6–98,6%; muốn chắc trên 95% cần khoảng 500 ca.

Cổng nên đo cả **chất lượng và sự hài lòng**, không chỉ chi phí (bài học Klarna, slide trang 58), và luôn có **đường lùi** về mức trước.

## Điều kiện cần trước mỗi mức

| Nhóm | Ví dụ |
|---|---|
| Dữ liệu | Bộ đề lớn dần: 200 ca cho Mức 1, 500 ca cho Mức 2; dữ liệu tự cập nhật; quyền dùng dữ liệu khách |
| Hạ tầng | Nhật ký từng lượt AI, bảng giám sát, hàng chờ cho người duyệt, lưu vết |
| Tuân thủ | Báo người dùng đang tương tác với AI ngay từ Mức 0 (Luật Trí tuệ nhân tạo, Điều 11); phân loại rủi ro trước Mức 2 (Điều 9); đồng ý xử lý dữ liệu cá nhân |
| Con người | Ai duyệt, ai trực ca chuyển lên, ai có quyền dừng hệ thống; kế hoạch giữ kỹ năng cho người duyệt |

Người duyệt bấm đồng ý 99% có thể vì AI tốt, cũng có thể vì họ không đọc (thiên lệch tự động). Cách đo gợi ý: cài sẵn vài ca đã biết là sai vào hàng chờ duyệt, đo tỷ lệ người duyệt bắt được.

## Chi phí mỗi việc theo mức

**Chi phí** = mô hình + hạ tầng + % duyệt × (phút mỗi lần duyệt ÷ 60 × chi phí giờ)

**Biên** = 1 − chi phí ÷ doanh thu mỗi việc

Lấy số từ file CS9 của nhóm. Không có thì ước lượng và ghi rõ ở dòng "Nguồn các số trên". Dùng số của bản mẫu thì ghi nguồn "bản mẫu, slide trang 57". Sản phẩm không có doanh thu (công cụ nội bộ, phi lợi nhuận): giá trị mỗi việc = phút tiết kiệm ÷ 60 × chi phí giờ, ghi là ước lượng. Số tiền ghi đầy đủ (`80.000`) hoặc có đơn vị (`80k`, `80 nghìn`); đừng viết `80` khi ý là 80 nghìn. Người duyệt là nhân viên của khách (không phải người của mình) thì chi phí của mình không tăng, nhưng ghi rõ giả định đó.

## Tự kiểm

- [ ] Ít nhất 2 mức có cổng đủ 4 phần: chỉ số, ngưỡng bằng số, cỡ mẫu, người xác nhận
- [ ] Mỗi mức ghi rõ người làm gì
- [ ] Ít nhất 1 mức có biên ≥ 60% (hoặc giải thích vì sao sản phẩm chấp nhận biên thấp hơn)
