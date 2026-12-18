# Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH

> **Nhóm chuyên môn:** Nhân sự, Lao động, Lương & BHXH 2026 | **Kho độc lập:** `vbc-official/hr-service-vs-labor-reclassification` | **Giấy phép:** MIT

Đánh giá rủi ro pháp lý, phân biệt bản chất Hợp đồng dịch vụ, Hợp đồng cộng tác viên (CTV), Hợp đồng khoán việc với Hợp đồng lao động để phòng tránh nguy cơ bị thanh tra lao động, BHXH và thuế tái phân loại, truy thu và xử phạt.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Khi doanh nghiệp thuê freelancer, cộng tác viên bán hàng, chuyên gia tư vấn, tài xế, nhân sự thời vụ theo Hợp đồng dịch vụ/CTV.
- Khi chuẩn bị đón đoàn thanh tra liên ngành Lao động - BHXH - Thuế hoặc thực hiện kiểm toán tuân thủ nhân sự (HR Compliance Audit).
- Khi cần tái cấu trúc mô hình sử dụng nhân sự thuê ngoài sang đúng bản chất pháp lý.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hr-service-vs-labor-reclassification` để thực hiện: Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Rà soát phân biệt Hợp đồng dịch vụ/CTV và HĐLĐ tránh truy thu BHXH."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Bộ luật Lao động 2019 (Điều 13 khoản 1: bất kỳ thỏa thuận nào có việc làm, tiền lương và sự quản lý, điều hành, giám sát của một bên đều là HĐLĐ bất kể tên gọi).
- Bộ luật Dân sự 2015 (Điều 513 về Hợp đồng dịch vụ).
- Luật BHXH 2024 (số 41/2024/QH15) và quy định xử phạt hành chính về trốn đóng, chậm đóng BHXH.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Mẫu Hợp đồng dịch vụ / CTV hiện tại** | Toàn văn hợp đồng, phụ lục công việc và cách thức nghiệm thu thanh toán. |
| **Thực tế vận hành công việc** | Lịch làm việc, chấm công, cấp phát đồng phục/email công ty, báo cáo hàng ngày, áp dụng nội quy. |
| **Cơ cấu thù lao** | Trả theo tháng cố định hay theo kết quả đầu ra/sản phẩm hoàn thành. |
| **Chứng từ thuế và thanh toán** | Khấu trừ thuế TNCN 10% vãng lai hay biểu lũy tiến, có hóa đơn hộ kinh doanh/cá nhân kinh doanh hay không. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Mẫu Hợp đồng dịch vụ / CTV hiện tại": "<Toàn văn hợp đồng, phụ lục công việc và cách thứ>",
  "Thực tế vận hành công việc": "<Lịch làm việc, chấm công, cấp phát đồng phục/ema>",
  "Cơ cấu thù lao": "<Trả theo tháng cố định hay theo kết quả đầu ra/s>",
  "Chứng từ thuế và thanh toán": "<Khấu trừ thuế TNCN 10% vãng lai hay biểu lũy tiế>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra 3 dấu hiệu nhận diện HĐLĐ theo Điều 13 BLLĐ
  - Dấu hiệu 1 - Việc làm: Có giao đầu việc cụ thể hay phân công nhiệm vụ thường xuyên theo vị trí chức danh.
  - Dấu hiệu 2 - Tiền lương: Trả thù lao định kỳ hàng tháng giống lương hay trả theo kết quả nghiệm thu dịch vụ.
  - Dấu hiệu 3 - Quản lý, điều hành, giám sát: Có bắt buộc chấm công, tuân thủ nội quy lao động, xin phép nghỉ, chịu kỷ luật hay không.

### Bước 2: Chấm điểm mức độ rủi ro tái phân loại (Red Flags)
  - Rà soát các từ ngữ nhạy cảm trong hợp đồng CTV/dịch vụ như 'nhân viên', 'lương cơ bản', 'chấm công', 'nghỉ phép', 'thử việc', 'sa thải'.
  - Kiểm tra thực tế cấp tài khoản nội bộ, thẻ nhân viên, đồng phục, bảo hiểm tai nạn hoặc tham gia du lịch công ty như nhân viên chính thức.

### Bước 3: Tính toán mức độ phơi nhiễm tài chính nếu bị truy thu
  - Ước tính số tiền truy thu BHXH, BHYT, BHTN, kinh phí công đoàn 2% cho toàn bộ thời gian làm việc thực tế.
  - Cộng thêm tiền lãi chậm đóng BHXH và nguy cơ bị chuyển từ khấu trừ thuế 10% sang tính lại theo biểu lũy tiến.

### Bước 4: Đề xuất phương án khắc phục và chuyển đổi
  - Nhóm rủi ro cao (thực chất là nhân viên làm việc cố định dưới sự điều hành): chuyển sang ký HĐLĐ và đóng BHXH đầy đủ.
  - Nhóm dịch vụ thực chất: sửa lại hợp đồng theo hướng giao khoán kết quả đầu ra (deliverables), nghiệm thu theo biên bản bàn giao sản phẩm, không chấm công và không áp dụng nội quy lao động.

### Bước 5: Chuẩn hóa quy trình quản lý CTV/Nhà thầu độc lập
  - Thiết lập bộ tiêu chí tuyển chọn và nghiệm thu riêng cho CTV/Freelancer tách biệt hoàn toàn với quy trình HR nội bộ.
  - Lưu trữ đầy đủ biên bản nghiệm thu kết quả, hóa đơn/chứng từ khấu trừ thuế TNCN 10% theo từng lần chi trả.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc 'Bản chất quyết định hình thức' (Điều 13 BLLĐ 2019): Hợp đồng tên là 'Dịch vụ' hoặc 'CTV' nhưng có trả công + có sự quản lý, điều hành, giám sát thì vẫn bị kết luận là HĐLĐ.
- Ngưỡng khấu trừ thuế TNCN vãng lai: Cá nhân không ký HĐLĐ (hoặc HĐLĐ dưới 03 tháng) có thu nhập từ 2.000.000 đồng/lần trở lên phải khấu trừ 10% thuế TNCN trước khi chi trả.
- Chỉ ký Hợp đồng dịch vụ an toàn khi bên cung ứng tự chủ thời gian, địa điểm, phương tiện làm việc và chịu trách nhiệm về kết quả đầu ra cuối cùng.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Nghĩ rằng chỉ cần ghi tên 'Hợp đồng cộng tác viên' và khấu trừ 10% thuế TNCN là không phải đóng BHXH.
- [!] Bắt CTV chấm công vân tay 8 tiếng/ngày, xin phép nghỉ ốm qua hệ thống HR nhưng vẫn ký hợp đồng dịch vụ.
- [!] Ký hợp đồng thời vụ dưới 1 tháng liên tục nhiều lần nối tiếp nhau cho cùng một người để né đóng BHXH.

### Checklist đầu ra bắt buộc
- [ ] Báo cáo ma trận chấm điểm rủi ro tái phân loại cho từng nhóm nhân sự thuê ngoài.
- [ ] Danh sách các điều khoản cần xóa bỏ hoặc sửa đổi trong mẫu Hợp đồng dịch vụ/CTV.
- [ ] Lộ trình chuyển đổi sang HĐLĐ cho các trường hợp rủi ro cao kèm dự toán chi phí BHXH.
- [ ] Bộ mẫu Hợp đồng dịch vụ chuẩn pháp lý kèm Biên bản nghiệm thu kết quả công việc.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hr-service-vs-labor-reclassification.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hr-service-vs-labor-reclassification` (Windows) hoặc `~/.gemini/config/plugins/hr-service-vs-labor-reclassification` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hr-service-vs-labor-reclassification/` vào `.agents/skills/hr-service-vs-labor-reclassification` hoặc `.claude/skills/hr-service-vs-labor-reclassification`.

### Cấu trúc tệp trong Repository
```text
hr-service-vs-labor-reclassification/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hr-service-vs-labor-reclassification/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
