# Chấm điểm · Ngày 23

Chấm cách nhóm dùng số và giả thuyết để ra quyết định, không chấm sản phẩm nào "hay" hơn. Một lộ trình ghi rõ "ước lượng, tự tin 0,5" và có điều kiện dừng đo được thì tốt hơn một lộ trình đầy số đẹp mà không biết từ đâu ra. Thang 100 điểm; ngưỡng đạt do TA công bố.

Năm phần và số điểm theo slide (trang 2 và 84). Tiêu chí con dưới đây là cách repo chi tiết hoá năm phần đó để chấm nhất quán.

## Lab 23 (100 điểm, cộng tối đa 10 điểm thưởng)

Mỗi tiêu chí con (số điểm trong ngoặc) chấm ba mức: **Đủ** (100%), **Một phần** (50%), **Không** (0). Cột "Không có điểm khi" chỉ áp vào tiêu chí con được nêu.

| Phần | Điểm | Tiêu chí con | Không có điểm khi |
|---|---|---|---|
| Kết quả và giả thuyết (NV0, NV1) | 20 | Bảng đầu vào đủ 6 dòng, dòng `Chưa` có việc cần làm (3); chỉ số Sao Bắc Đẩu có đơn vị, chu kỳ, cộng 3 chỉ số đầu vào (3); ít nhất 5 việc, mỗi việc viết thành giả thuyết "Ta tin rằng … sẽ …" nối về một kết quả (6); mỗi chỉ số có ngưỡng bằng con số và ngày kiểm chứng (6); danh sách có việc "chìm" (dữ liệu, bộ đề, tuân thủ) khi Nhiệm vụ 0 có dòng `Chưa` (2) | Việc chỉ là tên tính năng: không tính vào 5 việc. Ngưỡng bằng chữ ("tốt hơn", "cao"): tiêu chí (6) là Một phần nếu 1–2 việc, Không nếu từ 3 việc |
| Ưu tiên (NV2) | 20 | Ít nhất 5 việc chấm đủ 7 yếu tố, Điểm và Hạng đúng công thức (6); hệ số chấm có căn cứ: tự tin tối đa 0,8 khi chưa có số đo, rủi ro bị nuốt khớp tính chất việc (5); mỗi việc có Chọn và Lý do, việc `Chờ` có ngày xem lại, đổi thứ hạng có lý do (5); giải thích được vì sao việc hạng 1 đứng đầu (4) | Điểm gõ tay lệch công thức: tiêu chí (6) là Một phần. Mọi việc đều tự tin 1 mà không dẫn số đo: tiêu chí (5) là Không |
| Mức tự động và cổng (NV3) | 25 | Bốn mức phân biệt bằng việc người làm (5); cổng của Mức 1–3 đủ chỉ số, ngưỡng, cỡ mẫu, người xác nhận, ít nhất 2 cổng bằng con số (8); cỡ mẫu khớp quy tắc ba với mức lỗi cổng muốn chứng minh (4); điều kiện cần mỗi mức có dữ liệu, hạ tầng, tuân thủ, con người (4); bảng chi phí và biên có nguồn số, kết luận chỉ ra mức nào đạt biên cần thiết (4) | Cổng "khi AI đủ tốt": cổng đó không tính. Cổng "0 lỗi trên 50 ca" cho lỗi nghiêm trọng mà không giải thích: tiêu chí (4) là Không |
| Điều kiện và rủi ro (NV4) | 15 | Tầng Bây giờ đủ 8 dòng; Tiếp theo có ngày ra quyết định; Sau này không hứa ngày giao (5); điều kiện dừng tầng Bây giờ theo NẾU – VÀO – THÌ, đo được ở quy mô thử (4); lịch rà soát đủ dòng theo lịch và theo sự kiện, mỗi dòng có chỉ số, quyết định, người quyết (3); khám nghiệm trước 3 lý do, mỗi lý do đã đưa vào lộ trình (3) | Điều kiện dừng không có ngưỡng hoặc không có thời điểm: tiêu chí (4) là Không. Tầng Sau này có ngày giao cụ thể: tiêu chí (5) là Một phần |
| Slide lãnh đạo (NV5) | 20 | Ô 1 là kết luận: làm gì, với ai, mục tiêu bằng số, ngày quyết định (6); đủ 5 ô đúng thứ tự, mỗi ô tối đa 60 chữ, số khớp bảng ba tầng (5); có slide mở được (4); câu trả lời "Bao giờ xong?" và "Nếu sai thì sao?" đúng nguyên tắc ba tầng, có điều kiện dừng hoặc mức lỗ tối đa (5) | Câu đầu là giới thiệu nhóm hoặc lịch sử sản phẩm: tiêu chí (6) là Không. Hứa ngày giao cho việc ở tầng Sau này: tiêu chí (5) cuối là Không |
| Điểm thưởng | +10 | Dùng số thật từ buổi trước (CS9, báo cáo đánh giá, bộ bằng chứng), có ghi file hoặc link ở Nhiệm vụ 0, và số đó xuất hiện đúng trong bảng chi phí, cổng hoặc căn cứ kinh tế | Tổng không quá 100 |

**Làm nhóm, nộp cá nhân.** Nhiệm vụ 0–4 là bài chung của nhóm, các thành viên được chấm giống nhau ở bốn phần đó nếu nội dung giống nhau. Nhiệm vụ 5 mỗi người tự viết 5 ô và bảng C; slide có thể làm chung.

**AI log** bắt buộc có (script kiểm), không tính điểm riêng. Đưa số liệu AI gợi ý vào bài mà không kiểm thì chấm như số không có nguồn.

**Trừ điểm nặng.** Số liệu ghi là lấy từ buổi trước nhưng file đó không có con số ấy: mất điểm thưởng và tiêu chí chứa con số đó là Không.

**Quy tắc khác.**
- Chép nguyên văn bản mẫu ([docs/02-example.md](docs/02-example.md)) vào bài: phần chép không được điểm.
- Vắng buổi học: làm một mình đủ Nhiệm vụ 0–5, ghi rõ ở README mục 1 "Nhóm: làm một mình".
- TA chấm commit cuối cùng trước hạn nộp trên LMS.

## Tự soi trước khi nộp

| # | Câu hỏi |
|---|---|
| 1 | Có việc nào trong danh sách chỉ là tên tính năng, không có giả thuyết? |
| 2 | Mỗi chỉ số có ngưỡng bằng con số và ngày kiểm chứng? |
| 3 | Có hệ số nào nhóm chấm theo hy vọng thay vì bằng chứng đang có? |
| 4 | Thứ hạng cuối khác thứ hạng của điểm ở đâu, và đã ghi lý do chưa? |
| 5 | Cổng nào chưa có cỡ mẫu hoặc người xác nhận? Cỡ mẫu đủ chứng minh mức lỗi mình muốn chưa? |
| 6 | Điều kiện dừng có đo được với số khách thử trong 3 tháng không? |
| 7 | Có ngày giao nào nằm ở tầng Sau này? |
| 8 | Người chỉ nghe câu đầu của slide có biết phải quyết định gì không? |

`python3 scripts/kiem_nop_bai.py` kiểm tự động phần hình thức và tính lại điểm, chi phí. Script không biết giả thuyết có hợp lý hay số có thật hay không. Các câu trên bạn tự trả lời.
