<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/python-3.9%2B-2e548a?style=flat-square">
  <img alt="Buổi" src="https://img.shields.io/badge/th%E1%BB%B1c%20h%C3%A0nh-60%20ph%C3%BAt-1a3355?style=flat-square">
  <img alt="Hình thức" src="https://img.shields.io/badge/b%C3%A0n%20nh%C3%B3m%20%C2%B7%20n%E1%BB%99p%20c%C3%A1%20nh%C3%A2n-kh%C3%B4ng%20c%E1%BA%A7n%20API%20key-2f8f5b?style=flat-square">
  <img alt="Track" src="https://img.shields.io/badge/AI20K-Track%201%20%C2%B7%20Day%2023-667085?style=flat-square">
</p>

<h3 align="center">Lab ngày 23 · Lộ trình sản phẩm AI<br><em>12 tháng tới sản phẩm AI này làm gì trước, làm gì sau? Dựa vào đâu? Khi nào được cho AI tự làm nhiều hơn? Khi nào thì dừng?</em></h3>

---

> **Lộ trình không tạo ra số liệu mới.** Nó sắp xếp các con số đã có thành thứ tự công việc và các điểm ra quyết định. Số nào lấy từ buổi trước thì ghi nguồn; số nào là ước lượng thì ghi rõ là ước lượng. Repo là Public: không đưa dữ liệu khách hàng thật hay thông tin cá nhân của người khác.

Bạn lấy sản phẩm AI nhóm đã làm ở các buổi trước, viết lại các việc định làm thành **giả thuyết đo được**, chấm điểm ưu tiên có **3 hệ số riêng của AI**, thiết kế **4 mức tự động** với cổng đánh giá bằng con số, rồi xếp tất cả vào bảng **Bây giờ / Tiếp theo / Sau này** có điều kiện dừng và lịch rà soát. Ở nhà, bạn viết **1 slide cho lãnh đạo** theo kiểu kết luận trước.

**Hình thức: bàn luận theo nhóm, mỗi người tự làm và nộp bài riêng.**
- **Nhóm:** chọn chung một sản phẩm, cùng bàn từng nhiệm vụ (danh sách việc, cách chấm hệ số, cổng, điều kiện dừng) và phản biện bài của nhau.
- **Cá nhân:** mỗi người có **repo riêng**, tự điền mọi file trong `ngay-23/`, tự chạy script, tự viết giả thuyết, lý do và kết luận bằng lời của mình, rồi tự nộp link trên LMS. Không có bài chung để chép: không có repo riêng thì không có điểm.
- Nhiệm vụ 0–4 làm trên lớp (60 phút); Nhiệm vụ 5 và phần còn dở làm ở nhà. TA chấm từng người, ở commit cuối trước hạn LMS.

**Dành cho ai:** không cần API key hay biết code. Bạn cần slide ngày 23 và, nếu có, file kinh tế sản phẩm (CS9), báo cáo đánh giá, tài liệu yêu cầu sản phẩm của nhóm. Python 3.9+ (không cài thêm thư viện) dùng để **tự tính điểm ưu tiên, chi phí mỗi việc** và tự kiểm. [Xem các chặng và điểm tự kiểm](CHECKPOINTS.md).

**Sau buổi học bạn làm được:**
- viết một việc trong lộ trình thành giả thuyết: kết quả, chỉ số, ngưỡng, ngày kiểm chứng;
- chấm điểm ưu tiên RICE × sẵn sàng × độ bền, rồi chọn tự làm, mua sẵn hay chờ, có lý do;
- thiết kế lộ trình tăng dần mức tự động, mỗi bước có cổng đánh giá đủ cỡ mẫu và người xác nhận;
- viết điều kiện dừng đo được, lịch rà soát theo lịch và theo sự kiện;
- trình bày lộ trình cho lãnh đạo: kết luận trước, cam kết ngày ra quyết định thay vì ngày giao cho việc chưa chắc.

## Trước buổi học

1. Tạo repo của bạn theo [hướng dẫn nộp bài](SUBMISSION.md), clone về máy rồi chạy:

```bash
python3 check_setup.py
```

Khi thấy `Sẵn sàng`, máy đã chạy được script tính điểm và tự kiểm.

Trên Windows, chạy trong PowerShell và bật UTF-8 để script in được tiếng Việt; nếu máy dùng lệnh `python`, thay `py` bằng `python`.

```powershell
$env:PYTHONUTF8 = "1"
py check_setup.py
```

Không muốn dùng máy? Bạn vẫn làm được bài trên giao diện GitHub (bút chì **Edit** → **Commit changes**), nhưng phải tự tính cột Điểm, Hạng và chi phí mỗi việc theo công thức ở [Nhiệm vụ 2](docs/05-nhiem-vu-2-uu-tien.md) và [Nhiệm vụ 3](docs/06-nhiem-vu-3-muc-tu-dong.md).

2. Đọc [đề bài và cách làm](docs/01-overview.md), rồi xem [bản mẫu: trợ lý AI trả lời tin nhắn cho cửa hàng nhỏ](docs/02-example.md).
3. Mở sẵn những gì nhóm đã có: file kinh tế sản phẩm (CS9), tài liệu yêu cầu sản phẩm, bộ đề và báo cáo đánh giá, kế hoạch tuân thủ, bảng theo dõi chỉ số. Chưa có cũng được: mỗi nhiệm vụ đều có lối "chưa có thì làm mới".

## Lịch thực hành (60 phút, sau phần lý thuyết)

```mermaid
flowchart LR
    N0["0:00 Cách làm<br/>NV0 đầu vào"] --> N1["0:05 NV1<br/>giả thuyết"]
    N1 --> N2["0:17 NV2<br/>chấm ưu tiên"]
    N2 --> N3["0:32 NV3<br/>mức tự động, cổng"]
    N3 --> N4["0:45 NV4<br/>3 tầng, rà soát"]
    N4 --> C["0:57 Commit"]
    C --> H["Ở nhà<br/>NV5 slide, nộp"]
```

| Giờ | Phần | Bạn làm ra |
|---|---|---|
| 0:00–0:05 | [Nhiệm vụ 0 · Gom đầu vào](docs/03-nhiem-vu-0-dau-vao.md) | README (mục 1), [`ngay-23/0-dau-vao.md`](ngay-23/0-dau-vao.md) |
| 0:05–0:17 | [Nhiệm vụ 1 · Danh sách việc theo giả thuyết](docs/04-nhiem-vu-1-gia-thuyet.md) | Bảng 1 trong [`ngay-23/1-danh-sach-viec.md`](ngay-23/1-danh-sach-viec.md) |
| 0:17–0:32 | [Nhiệm vụ 2 · Chấm điểm ưu tiên](docs/05-nhiem-vu-2-uu-tien.md) | Bảng 2 trong [`ngay-23/1-danh-sach-viec.md`](ngay-23/1-danh-sach-viec.md) |
| 0:32–0:45 | [Nhiệm vụ 3 · Các mức tự động và cổng đánh giá](docs/06-nhiem-vu-3-muc-tu-dong.md) | [`ngay-23/2-muc-tu-dong.md`](ngay-23/2-muc-tu-dong.md) |
| 0:45–0:57 | [Nhiệm vụ 4 · Bảng ba tầng, điều kiện dừng, rà soát 30/60/90](docs/07-nhiem-vu-4-lo-trinh.md) | [`ngay-23/3-lo-trinh-ba-tang.md`](ngay-23/3-lo-trinh-ba-tang.md), [`ngay-23/4-ra-soat.md`](ngay-23/4-ra-soat.md) |
| 0:57–1:00 | Mỗi người commit bài trên repo của mình | |
| Ở nhà | Hoàn thiện rà soát theo sự kiện, khám nghiệm trước; [Nhiệm vụ 5 · Slide cho lãnh đạo, AI log, nộp](docs/08-nhiem-vu-5-va-nop-bai.md) | [`ngay-23/5-slide-lanh-dao.md`](ngay-23/5-slide-lanh-dao.md), [`AI_SUPPORT_LOG.md`](ngay-23/AI_SUPPORT_LOG.md) |

Giờ tính từ lúc bắt đầu thực hành; trên lịch của slide (trang 78) là 3:00–4:00. Số thứ tự file trong `ngay-23/` khác số nhiệm vụ: nhìn cột cuối của bảng này.

## Vai trò khi bàn trong nhóm

Đổi vai sau mỗi nhiệm vụ (slide trang 77). Vai chỉ dùng lúc bàn; ai cũng tự điền bài của mình.

| Vai | Làm gì |
|---|---|
| Điều phối | Giữ giờ, dẫn bàn từng nhiệm vụ, nhắc mọi người commit |
| Tính số | So điểm và chi phí script ra ở máy từng người; chỗ lệch nhiều là chỗ cần bàn |
| Phản biện | Hỏi AI tìm chỗ yếu của bảng; nhóm tự quyết sửa hay giữ |
| Ghi chép | Tóm ý nhóm đã thống nhất và chỗ còn khác nhau, để mỗi người tự viết lý do |

## Thứ tự cần giữ

1. **Đầu vào trước, điểm sau.** Thiếu đầu vào nào (bộ đề, dữ liệu, phân loại rủi ro) thì việc tạo ra đầu vào đó vào tầng Bây giờ.
2. **Giả thuyết trước, chấm điểm sau.** Việc chưa có chỉ số và ngưỡng thì chưa chấm.
3. **Không gõ tay cột Điểm, Hạng, Chi phí, Biên.** Chạy `python3 scripts/tinh_diem.py --ghi` (Windows: `py scripts/tinh_diem.py --ghi`) để script điền.
4. **Chưa qua cổng thì chưa lên mức**, kể cả khi đã tới ngày dự kiến.
5. **Chỉ tầng Bây giờ có ngày giao.** Tầng Tiếp theo có ngày ra quyết định; tầng Sau này chỉ có điều kiện, không có ngày.
6. **Không bịa số.** Số lấy từ buổi trước thì ghi nguồn; không có thì ghi là ước lượng và để mức tự tin thấp.

## Cấu trúc repo

| Thư mục, file | Dùng để |
|---|---|
| [`README.md`](README.md) | **Mục 1** của bài nộp: thông tin người nộp, nhóm, sản phẩm, và mục lục |
| [`ngay-23/`](ngay-23/) | Bài làm: **Nhiệm vụ 0–5** theo đúng thứ tự, cộng AI log |
| [`docs/`](docs/) | Hướng dẫn từng nhiệm vụ và bản mẫu |
| [`scripts/`](scripts/) | `tinh_diem.py` tự tính điểm ưu tiên và chi phí mỗi việc; `kiem_nop_bai.py` tự kiểm trước khi nộp |
| [RUBRIC.md](RUBRIC.md) · [SUBMISSION.md](SUBMISSION.md) · [CHECKPOINTS.md](CHECKPOINTS.md) | Thang 100 điểm · cách nộp · điểm tự kiểm từng chặng |

## 1. Thông tin người nộp

- Họ và tên: <!-- Điền -->
- Mã học viên: <!-- Điền -->
- Lớp: <!-- Điền -->
- Nhóm: <!-- Điền: tên hoặc số nhóm -->
- Thành viên nhóm: <!-- Điền: những người cùng bàn, chỉ họ tên, cách nhau bằng dấu ;. Làm một mình thì ghi tên mình -->
- Sản phẩm AI của nhóm: <!-- Điền: một câu, sản phẩm làm gì, cho ai -->

| Nhiệm vụ | File |
|---|---|
| 0. Đầu vào, mục tiêu và chỉ số | [`ngay-23/0-dau-vao.md`](ngay-23/0-dau-vao.md) |
| 1–2. Danh sách việc theo giả thuyết, chấm điểm ưu tiên | [`ngay-23/1-danh-sach-viec.md`](ngay-23/1-danh-sach-viec.md) |
| 3. Các mức tự động và cổng đánh giá | [`ngay-23/2-muc-tu-dong.md`](ngay-23/2-muc-tu-dong.md) |
| 4. Bảng Bây giờ / Tiếp theo / Sau này | [`ngay-23/3-lo-trinh-ba-tang.md`](ngay-23/3-lo-trinh-ba-tang.md) |
| 4. Lịch rà soát và khám nghiệm trước | [`ngay-23/4-ra-soat.md`](ngay-23/4-ra-soat.md) |
| 5. Slide cho lãnh đạo (ở nhà) | [`ngay-23/5-slide-lanh-dao.md`](ngay-23/5-slide-lanh-dao.md) |
| AI log | [`ngay-23/AI_SUPPORT_LOG.md`](ngay-23/AI_SUPPORT_LOG.md) |
