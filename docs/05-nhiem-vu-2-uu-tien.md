# Nhiệm vụ 2 · Chấm điểm ưu tiên (15 phút)

File: bảng 2 trong [`ngay-23/1-danh-sach-viec.md`](../ngay-23/1-danh-sach-viec.md). Slide trang 33–41, 81.

## Làm gì

1. Chấm **Độ phủ, Tác động, Công sức** theo thang 1–5 và **Tự tin** theo 0,5 / 0,8 / 1.
2. Chấm **Sẵn sàng dữ liệu** và **Sẵn sàng đánh giá** (0–1).
3. Chấm **Rủi ro bị nuốt** (0–1), dùng câu trả lời của AI ở Nhiệm vụ 1 làm một nguồn tham khảo.
4. Chạy script để điền cột Điểm và Hạng:

```bash
python3 scripts/tinh_diem.py --ghi
```

Windows: chạy `$env:PYTHONUTF8 = "1"` một lần, rồi `py scripts/tinh_diem.py --ghi`.

5. Nhóm có đồng ý với thứ hạng không? Ghi **Chọn** (`Tự làm`, `Mua`, `Chờ`, `Không làm`) và **Lý do**. Đổi hoặc bỏ việc thì lý do phải nói vì sao. Chọn `Chờ` thì ghi ngày xem lại, để "chờ" không thành "quên".
6. Viết 1–2 câu vì sao việc hạng 1 đứng đầu, ở dòng cuối file.

Nên để 2–3 người chấm riêng rồi so; chỗ chênh nhiều là chỗ cần bàn.

**Nếu đã có** (slide trang 81): số trong file CS9 dùng để chấm Tác động; báo cáo đánh giá dùng để chấm Sẵn sàng đánh giá. **Chưa có** thì tự tin 0,5 và ghi việc đo vào tầng Bây giờ.

## Công thức

**Điểm cơ bản** = Độ phủ × Tác động × Tự tin ÷ Công sức

**Điểm** = Điểm cơ bản × (0,5 + 0,5 × Sẵn sàng trung bình) × (1 − 0,5 × Rủi ro bị nuốt)

Sẵn sàng trung bình = (Sẵn sàng dữ liệu + Sẵn sàng đánh giá) ÷ 2. Mỗi hệ số AI giảm điểm tối đa một nửa, để việc quan trọng chưa sẵn sàng vẫn còn trong danh sách. Đây là **quy ước của khóa học**, không phải chuẩn công bố.

Làm trên web, không chạy được script: tự tính theo công thức, làm tròn 2 chữ số, ghi dấu phẩy thập phân (ví dụ `14,88`).

## Thang chấm

| Yếu tố | Thang |
|---|---|
| Độ phủ (1–5) | Bao nhiêu người hoặc sự kiện bị ảnh hưởng trong một quý; 5 là gần như mọi khách |
| Tác động (1–5) | Mức thay đổi trên chỉ số kết quả với mỗi người được phủ |
| Tự tin | Chỉ dùng 1, 0,8 hoặc 0,5. 1 = đã có số liệu đo hoặc lý do rất chắc; 0,8 = vừa; 0,5 = ước lượng. Chưa có số đo và không có lý do rất chắc thì tối đa 0,8 (slide trang 41) |
| Công sức (1–5) | 1 là vài ngày một người; 5 là nhiều người-tháng |

Mốc thang 1–5 ở trên là gợi ý của repo, vì slide không kèm mốc. Nhóm thống nhất mốc trước khi chấm.

| Hệ số AI | Thấp (0–0,3) | Vừa (0,4–0,7) | Cao (0,8–1) |
|---|---|---|---|
| Sẵn sàng dữ liệu | Chưa có dữ liệu, hoặc chưa được phép dùng | Có nhưng bẩn, thiếu, cập nhật bằng tay | Sạch, tự cập nhật, đã có quyền dùng |
| Sẵn sàng đánh giá | Chưa có bộ đề, chưa định nghĩa "đúng" | Bộ đề dưới 200 ca, hoặc người chấm chưa thống nhất | Bộ đề từ 200 ca, có tiêu chí và cổng phát hành |
| Rủi ro bị nuốt | Dựa trên dữ liệu, quy trình riêng; khách trả tiền vì kết quả | Một phần chung, một phần riêng | Việc chung mà mô hình nền đã làm khá tốt |

Chấm theo bằng chứng đang có, không theo hy vọng. Không chắc thì chọn mức thấp hơn.

## Quyết định không chỉ theo điểm

| Chọn | Khi |
|---|---|
| Tự làm | Việc dựa trên dữ liệu, quy trình riêng; là phần khác biệt khách trả tiền; cần kiểm soát chất lượng và chi phí từng việc |
| Mua | Việc chung, rủi ro bị nuốt cao, đã có sản phẩm đo được chất lượng |
| Chờ | Năng lực mô hình đang lên, giá đang giảm, chậm vài tháng không mất khách. **Ghi ngày xem lại** |
| Không làm | Ghi lý do để không bị đề xuất lại mỗi quý |

Việc có **hạn cứng** (luật sắp có hiệu lực, mô hình đang dùng sắp bị ngừng, mùa cao điểm) thì đẩy lên dù điểm không cao nhất, vì chi phí của sự chậm trễ rất lớn. Ghi lý do ở cột Lý do.

## Năm lỗi hay gặp

- **Giả chính xác:** tranh luận phần lẻ của 7,43. Thang thô thì kết quả cũng thô.
- **Chọn trước, chấm sau:** chỉnh điểm để việc mình thích lên đầu.
- **Một người chấm.**
- **Tự tin 100% khi chưa thử.**
- **Quên chi phí vận hành:** chỉ tính công xây, quên người duyệt và hạ tầng mỗi việc.

## Tự kiểm

- [ ] Ít nhất 5 việc đã có điểm (script đã điền, không gõ tay)
- [ ] Mỗi việc có Chọn và Lý do; việc `Chờ` có ngày xem lại
- [ ] Giải thích được vì sao việc số 1 đứng đầu
