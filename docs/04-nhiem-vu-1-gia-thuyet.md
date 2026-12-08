# Nhiệm vụ 1 · Danh sách việc theo giả thuyết (12 phút)

File: bảng 1 trong [`ngay-23/1-danh-sach-viec.md`](../ngay-23/1-danh-sach-viec.md). Slide trang 18, 23–25, 80.

## Làm gì

1. Liệt kê **5–10 việc** cho sản phẩm. Nguồn: tài liệu yêu cầu, ghi chép phỏng vấn, lỗi trong báo cáo đánh giá, khoảng trống tuân thủ, các dòng `Chưa` ở Nhiệm vụ 0.
2. Mỗi việc: kết quả muốn đạt + giả thuyết "Ta tin rằng … sẽ …".
3. Chỉ số thành công có **ngưỡng cụ thể** và **ngày kiểm chứng**.
4. Người phản biện hỏi AI: *"Việc nào trong danh sách này có thể bị mô hình miễn phí làm thay trong 12 tháng tới? Vì sao?"* Ghi câu trả lời vào AI log; nhóm tự quyết có tin không. Kết quả dùng để chấm cột Rủi ro bị nuốt ở Nhiệm vụ 2.

## Mẫu câu

> Ta tin rằng **[làm X]** cho **[ai]** sẽ **[đạt kết quả Y]**. Ta biết mình đúng khi **[chỉ số]** đạt **[ngưỡng]** trước **[ngày]**.

| Viết chưa tốt | Viết tốt |
|---|---|
| "Quý 2 làm tóm tắt." | "Ta tin rằng tự trả lời câu hỏi giá, tồn kho cho cửa hàng nhỏ sẽ giảm 50% tin chủ cửa hàng phải tự trả lời. Ta biết mình đúng khi AI tự xử lý ≥ 50% tin, sai < 3%, trước ngày 90." |
| "Tăng hài lòng của khách." | Có kết quả nhưng không có chỉ số, ngưỡng, ngày: chưa biết khi nào xong, khi nào dừng. |

## Việc nào cũng phải nối về một kết quả

Theo cây cơ hội – giải pháp (slide trang 24): **Kết quả mong muốn → Cơ hội → Giải pháp → Thử giả định.** Việc nào không nối ngược được về một kết quả thì hỏi lại: làm để làm gì? Kết quả ở gốc cây thường là một chỉ số đầu vào ở Nhiệm vụ 0, không phải chính chỉ số Sao Bắc Đẩu.

## Đừng quên việc "chìm"

Xây bộ đề, làm sạch và xin quyền dùng dữ liệu, phân loại rủi ro, nhật ký và bảng giám sát cũng là việc, cũng viết thành giả thuyết. Ví dụ: "Ta tin rằng bộ đề 200 ca hỏi giá có đáp án sẽ cho phép đo tỷ lệ đúng trước khi bật cho khách. Đúng khi 2 người chấm khớp ≥ 90% trên 200 ca, trước ngày 30 (ví dụ của repo)."

## Góc thực tế

Sản phẩm chỉ là lớp vỏ mỏng quanh mô hình dễ bị nhà cung cấp mô hình làm thay. Lộ trình nên xoay quanh phần khác biệt: dữ liệu riêng, kênh phân phối, quy trình nghiệp vụ.

## Tự kiểm

- [ ] Ít nhất 5 việc, không việc nào chỉ là tên tính năng
- [ ] Mỗi việc có giả thuyết dạng "Ta tin rằng … sẽ …"
- [ ] Mỗi chỉ số có ngưỡng bằng con số và ngày kiểm chứng
