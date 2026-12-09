# Chấm điểm · Ngày 23

Chấm cách nhóm dùng số và giả thuyết để ra quyết định, không chấm sản phẩm nào "hay" hơn. Một lộ trình ghi rõ "ước lượng, tự tin 0,5" và có điều kiện dừng đo được thì tốt hơn một lộ trình đầy số đẹp mà không biết từ đâu ra. Thang 100 điểm; ngưỡng đạt do TA công bố.

Năm phần và số điểm theo slide (trang 2 và 84). Tiêu chí con dưới đây là cách repo chi tiết hoá năm phần đó để chấm nhất quán.

## Lab 23 (100 điểm, cộng tối đa 10 điểm thưởng)

Mỗi tiêu chí con chấm ba mức: **Đủ** (100%), **Một phần** (50%), **Không** (0). Mỗi tiêu chí có mã (1a, 1b, …); mọi quy tắc trên trang này chỉ áp vào mã được nêu.

### 1 · Kết quả và giả thuyết (NV0, NV1) · 20 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 1a | 3 | Bảng đầu vào đủ 6 dòng ghi `Có`/`Chưa`; dòng `Có` có file, link hoặc số; dòng 3, 4, 5 nếu `Chưa` thì có việc tương ứng | Đủ 6 dòng nhưng việc cần làm mơ hồ ("bổ sung sau") | Thiếu dòng |
| 1b | 3 | Sao Bắc Đẩu là giá trị cho khách, có đơn vị và chu kỳ; 3 chỉ số đầu vào đội tác động được | Sao Bắc Đẩu là doanh thu hoặc số người dùng, hoặc thiếu đơn vị hay chu kỳ | Chỉ là khẩu hiệu |
| 1c | 6 | ≥ 5 việc viết thành giả thuyết "Ta tin rằng … sẽ …", có "cho ai" và nối về một kết quả đo được | 3–4 việc đạt | ≤ 2 việc đạt. Việc chỉ là tên tính năng không tính |
| 1d | 6 | Mọi chỉ số có ngưỡng bằng con số và ngày kiểm chứng | 1–2 việc có ngưỡng bằng chữ ("tốt hơn", "tăng rõ") hoặc thiếu ngày | Từ 3 việc |
| 1e | 2 | Dòng 3, 4 hoặc 5 của NV0 là `Chưa` thì danh sách có việc "chìm" tương ứng (bộ bằng chứng, bộ đề, phân loại rủi ro). Không dòng nào `Chưa` thì Đủ | Có việc chìm nhưng thiếu cho một đầu vào `Chưa` | Có `Chưa` mà không có việc chìm nào |

### 2 · Ưu tiên (NV2) · 20 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 2a | 6 | ≥ 5 việc chấm đủ 7 yếu tố; Điểm và Hạng đúng công thức | Điểm gõ tay lệch công thức, hoặc chỉ 3–4 việc | < 3 việc |
| 2b | 5 | Tự tin 1 chỉ khi dẫn được số đo hoặc lý do rất chắc; Sẵn sàng khớp NV0 (bộ đề `Chưa` thì Sẵn sàng đánh giá ≤ 0,3); rủi ro bị nuốt cao cho việc chung, thấp cho việc dựa trên dữ liệu riêng | 1–2 việc lệch | ≥ 3 việc lệch, hoặc mọi việc tự tin 1 mà không dẫn số đo |
| 2c | 5 | Mỗi việc có Chọn và Lý do dẫn về hệ số, dữ liệu hoặc hạn cứng; việc `Chờ` có ngày xem lại; mỗi lần đổi thứ hạng có lý do | Lý do chung chung ("xu hướng", "chiến lược", "hiện đại") ở ≥ 2 việc, hoặc đổi thứ hạng không có lý do | Thiếu Lý do ở ≥ 2 việc |
| 2d | 4 | Giải thích vì sao việc hạng 1 đứng đầu, nêu ít nhất một hệ số kèm giá trị | Chỉ nói "điểm cao nhất" | Trống |

**Đổi thứ hạng** là khi việc hạng 1–3 không chọn `Tự làm`, hoặc việc hạng thấp hơn được đưa vào tầng Bây giờ trước việc hạng cao hơn. Lý do ghi ở cột Lý do hoặc dòng "Vì sao".

### 3 · Mức tự động và cổng (NV3) · 25 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 3a | 5 | Bốn mức phân biệt bằng việc người làm; có % duyệt và ai duyệt | Hai mức liền nhau mô tả gần như giống nhau | Thiếu mức |
| 3b | 8 | Cả 3 cổng (Mức 1–3) đủ 4 phần: chỉ số, ngưỡng bằng số, cỡ mẫu, người xác nhận | 2 cổng đủ 4 phần | ≤ 1 cổng đủ. Cổng "khi AI đủ tốt" không tính |
| 3c | 4 | Cổng dạng "0 lỗi" có n ≥ 3 ÷ mức lỗi muốn chứng minh, và ghi mức lỗi đó; cổng dạng tỷ lệ có n theo bảng ở [docs/06](docs/06-nhiem-vu-3-muc-tu-dong.md#cổng-đánh-giá-đủ-4-phần) (≥ 500 ca để chắc trên 95%) | Một cổng có cỡ mẫu không đủ | Không cổng nào có cỡ mẫu; hoặc "0 lỗi trên 50 ca" cho lỗi nghiêm trọng mà không giải thích |
| 3d | 4 | Cả bảng phủ đủ 4 nhóm điều kiện (dữ liệu, hạ tầng, tuân thủ, con người); mỗi mức từ Mức 1 có ít nhất 2 nhóm | Phủ 2–3 nhóm | Phủ ≤ 1 nhóm |
| 3e | 4 | Mục B có nguồn (CS9 hoặc "ước lượng: …" có lập luận); bảng C khớp công thức; kết luận nêu mức nào đạt biên cần thiết | Nguồn chung chung ("theo thị trường"), hoặc kết luận không nêu mức | Không có nguồn, hoặc bảng C trống |

### 4 · Điều kiện và rủi ro (NV4) · 15 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 4a | 5 | Tầng Bây giờ đủ 8 dòng và có ngày giao; Tiếp theo có giả thuyết, chỉ số và ngày ra quyết định; Sau này không hứa ngày | Thiếu 1–2 ô tầng Bây giờ, thiếu ngày giao hoặc ngày ra quyết định, hoặc tầng Sau này có ngày giao cụ thể | Thiếu ≥ 3 ô tầng Bây giờ |
| 4b | 4 | Điều kiện dừng tầng Bây giờ theo NẾU – VÀO – THÌ: có thời điểm, ngưỡng bằng số, hành động (dừng, đổi hướng, lùi mức); đo được ở quy mô thử | Đủ ba phần nhưng chỉ số không đo được ở quy mô thử, hoặc hành động mơ hồ ("xem lại") | Thiếu ngưỡng hoặc thiếu thời điểm |
| 4c | 3 | 7 dòng rà soát, mỗi dòng có chỉ số kèm ngưỡng, quyết định, người quyết | Đủ dòng nhưng ≥ 3 dòng không có ngưỡng | < 5 dòng |
| 4d | 3 | 3 lý do khám nghiệm trước, mỗi lý do trỏ tới một ô có nội dung tương ứng trong lộ trình | Cả 3 chỉ trỏ chung "theo dõi", hoặc ô được trỏ không có nội dung đó | Trống |

Trên lớp chỉ cần dòng 30/60/90 của 4c; bốn dòng theo sự kiện và 4d hoàn thiện ở nhà. TA chấm cả phần 4 ở bản nộp trước hạn LMS.

### 5 · Slide lãnh đạo (NV5) · 20 điểm

| Mã | Điểm | Đủ | Một phần | Không |
|---|---|---|---|---|
| 5a | 6 | Ô 1 là kết luận: làm gì, với ai, mục tiêu bằng số, ngày quyết định | Thiếu số hoặc ngày; hoặc trùng nguyên văn với bạn cùng nhóm | Câu đầu là giới thiệu nhóm hoặc lịch sử sản phẩm |
| 5b | 5 | 5 ô đúng thứ tự, mỗi ô ≤ 60 chữ, mọi số khớp bảng ba tầng | Không có số nào, hoặc 1 số lệch | Sai thứ tự hoặc thiếu ô |
| 5c | 4 | Slide mở được ở cửa sổ ẩn danh, ô 1 ở trên cùng | Mở được nhưng thiếu ô hoặc khác file `.md` | Không mở được, hoặc phải xin quyền |
| 5d | 5 | "Bao giờ xong?" hứa ngày giao cho tầng Bây giờ, ngày ra quyết định cho tầng Tiếp theo, điều kiện cho tầng Sau này; "Nếu sai thì sao?" có điều kiện dừng hoặc mức lỗ tối đa | Một trong hai câu chưa đạt; hoặc trùng nguyên văn với bạn cùng nhóm | Hứa ngày giao cho việc ở tầng Sau này, hoặc trống |

### Điểm thưởng

| Thưởng | Khi |
|---|---|
| +5 | Ít nhất một số thật từ file đã ghi ở Nhiệm vụ 0 (CS9, báo cáo đánh giá, bộ bằng chứng) xuất hiện đúng ở **một** trong ba chỗ: mục B của NV3, cổng đánh giá, căn cứ kinh tế |
| +10 | Số thật xuất hiện đúng ở **từ hai** chỗ trên |

Điểm thưởng chỉ bù phần bị trừ, tổng không quá 100. Thiếu AI log, hoặc AI log chỉ một dòng kiểu "dùng ChatGPT": không được điểm thưởng.

**Cách TA kiểm số thật.** Mở link ở Nhiệm vụ 0 bằng cửa sổ ẩn danh, đối chiếu một con số.
- Link không mở được, hoặc repo riêng tư: không cộng thưởng, không trừ.
- File có con số đó nhưng khác do làm tròn: vẫn cộng.
- File mở được mà không có con số đó: áp mục trừ nặng bên dưới.

## Bàn nhóm, nộp cá nhân

- Mỗi người được chấm riêng trên repo của mình, ở cả năm phần. README mục 1 ghi `Nhóm:` theo số nhóm coach phát và tên những người cùng bàn.
- Được giống bạn cùng nhóm: sản phẩm, số liệu đầu vào có nguồn (CS9, báo cáo đánh giá), danh sách việc đã bàn chung.
- Phải tự viết: giả thuyết, điểm hệ số, Chọn và Lý do, cổng, điều kiện dừng, kết luận, 5 ô và bảng C của slide. Ô viết trùng nguyên văn với người khác: mã chứa ô đó là Một phần. Cả file trùng nguyên văn: cả phần chứa file đó là Không, và TA báo giảng viên.
- Slide (file hoặc link) có thể làm chung, nhưng 5 ô ở `5-slide-lanh-dao.md` vẫn tự viết.
- Vắng buổi học: làm một mình đủ Nhiệm vụ 0–5, ghi ở README mục 1 "Nhóm: làm một mình", "Thành viên nhóm" ghi tên mình.
- TA chấm commit cuối cùng trước hạn nộp trên LMS.

## Trừ điểm nặng

| Trường hợp | Hệ quả |
|---|---|
| **Bịa**: số ghi là lấy từ buổi trước nhưng file đó mở được mà không có con số ấy | Mất điểm thưởng; mã chứa con số đó là Không |
| **Chép lệch**: số có trong file nhưng chép sai (không phải do làm tròn) | Mã chứa con số đó là Một phần |
| **Link chết**: link nguồn không mở được | Không cộng thưởng; không trừ thêm |

Đưa số liệu AI gợi ý vào bài mà không kiểm thì chấm như số không có nguồn.

## Chép bản mẫu

- Ô trùng nguyên văn [bản mẫu](docs/02-example.md): mã chứa ô đó là Không.
- Dùng sản phẩm của bản mẫu (trợ lý tin nhắn cho cửa hàng nhỏ) chỉ được khi CS9 của nhóm là sản phẩm đó.
- Dùng số chi phí của bản mẫu thì ghi nguồn "bản mẫu, slide trang 57": không trừ, không thưởng.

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

`python3 scripts/kiem_nop_bai.py` (Windows: `py scripts/kiem_nop_bai.py`) kiểm hình thức và tính lại điểm, chi phí. Dòng `✓` chỉ nói phần đó đã điền đủ, không nói đã đạt. Script không biết giả thuyết có hợp lý hay số có thật hay không: các câu trên bạn tự trả lời.
