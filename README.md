# Báo cáo Đồ án: Hệ thống Quản lý Khách sạn & Homestay LuxStay

Kho lưu trữ tài liệu báo cáo đồ án chuyên ngành (~70 trang chuẩn A4) về **Phân tích, thiết kế và xây dựng Hệ thống Quản lý Khách sạn & Homestay LuxStay** trên nền tảng **ASP.NET Core MVC (.NET 8.0)**, **Entity Framework Core 8.0** và **Microsoft SQL Server**, bám sát và mở rộng từ mã nguồn nền tảng `HOMETSAY-LUXURY`.

---

## Tải xuống và đọc báo cáo

| Định dạng | Đường dẫn | Mô tả |
| :--- | :--- | :--- |
| **Word (`.docx`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.docx`](report/BaoCao_QuanLy_KhachSan_Homestay.docx) | Bản chuẩn nộp đồ án A4 (Liberation Serif / Times New Roman 13pt, giãn dòng 1.5, trang bìa đóng khung, mục lục, bảng biểu, 12 sơ đồ độ phân giải cao). |
| **PDF (`.pdf`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.pdf`](report/BaoCao_QuanLy_KhachSan_Homestay.pdf) | Bản xuất trực tiếp từ `.docx` (~70 trang), giữ nguyên định dạng in ấn. |
| **Markdown (`.md`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.md`](report/BaoCao_QuanLy_KhachSan_Homestay.md) | Bản đọc trực tiếp trên GitHub kèm đầy đủ sơ đồ minh họa, bảng biểu và mã nguồn C#/T-SQL. |

---

## Cấu trúc nội dung báo cáo

1. **Trang bìa chính, Trang bìa phụ, Lời cảm ơn, Lời cam đoan, Mục lục, Danh mục Hình vẽ – Bảng biểu – Từ viết tắt**
2. **Mở đầu:** Lý do chọn đề tài, mục tiêu, đối tượng & phạm vi, phương pháp nghiên cứu, bố cục báo cáo.
3. **Chương 1 — Tổng quan về đề tài và khảo sát hiện trạng:** Thị trường lưu trú Việt Nam, quy trình nghiệp vụ thực tế, hạn chế quản lý thủ công, bảng so sánh OTA/PMS (Airbnb, Booking.com, EzCloud, KiotViet Hotel) và giải pháp đề xuất **LuxStay**.
4. **Chương 2 — Cơ sở lý thuyết và công nghệ sử dụng:** .NET 8.0 & ASP.NET Core MVC, EF Core Code-First, Microsoft SQL Server (ACID & Indexing), mẫu thiết kế Repository/Unit of Work/DI, Bootstrap 5.3 Luxury Theme và bảo mật OWASP Top 10.
5. **Chương 3 — Phân tích và thiết kế hệ thống:** 24 yêu cầu chức năng (FR-01..FR-24), 10 yêu cầu phi chức năng (NFR-01..NFR-10), Sơ đồ Use Case & đặc tả chi tiết 10 Use Case trọng tâm, Activity/Sequence/State Diagrams, Kiến trúc phân tầng, Sơ đồ ERD 13 bảng chuẩn 3NF, Sơ đồ lớp `Core.Database` và giao diện UI/UX.
6. **Chương 4 — Xây dựng và triển khai hệ thống:** Cấu trúc Solution `homestayweb.sln`, mã nguồn Entity Models, `ApplicationDbContext` (Fluent API), `Repository<T>`/`UnitOfWork`, `Program.cs`, thuật toán đặt phòng chống Overbooking (`IsolationLevel.Serializable`), tính giá động cuối tuần/Voucher/VAT, Controllers/Views và hướng dẫn Migration.
7. **Chương 5 — Kiểm thử và đánh giá hệ thống:** Chiến lược kiểm thử đa tầng, 20 kịch bản kiểm thử chi tiết (TC-01..TC-20), kiểm thử bảo mật (RBAC, CSRF, XSS, SQLi) và kết quả kiểm thử tải (50–500 CCU).
8. **Chương 6 — Kết luận và hướng phát triển:** Tổng kết kết quả, hạn chế và lộ trình mở rộng (VNPay/MoMo, Channel Manager OTA, Mobile App, AI Dynamic Pricing, Smart Lock IoT).
9. **Tài liệu tham khảo & Phụ lục:** Danh mục 30 cơ sở Homestay mẫu 3 miền Bắc – Trung – Nam, Script T-SQL tối ưu chỉ mục & báo cáo doanh thu, Danh mục Routes/Endpoints toàn hệ thống.

---

## Hệ thống sơ đồ minh họa (`report/diagrams/`)

- `fig01_system_architecture.png` — Kiến trúc phân tầng tổng thể hệ thống LuxStay
- `fig02_usecase_overview.png` — Sơ đồ Use Case tổng quát (4 tác nhân, 14 Use Case)
- `fig03_usecase_booking.png` — Sơ đồ Use Case chi tiết phân hệ Đặt phòng & Thanh toán
- `fig04_activity_booking.png` — Sơ đồ hoạt động quy trình Đặt phòng, Check-in & Check-out
- `fig05_sequence_booking.png` — Sơ đồ tuần tự nghiệp vụ Đặt phòng & Chống Overbooking
- `fig06_sequence_search.png` — Sơ đồ tuần tự Tìm kiếm & Lọc phòng trống
- `fig07_erd.png` — Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu `LuxStayDb` (13 bảng)
- `fig08_class_diagram.png` — Sơ đồ lớp tầng `Core.Database` (Repository & Unit of Work)
- `fig09_state_booking.png` — Sơ đồ trạng thái Đơn đặt phòng & Tình trạng phòng
- `fig10_ui_homepage_wireframe.png` — Giao diện Trang chủ & Danh sách Homestay LuxStay
- `fig11_ui_admin_dashboard.png` — Giao diện Quản trị Dashboard & Sơ đồ phòng Room Rack
- `fig12_analytics_performance.png` — Biểu đồ Doanh thu/Công suất 2026 & Kiểm thử tải ASP.NET Core 8

---

## Cách tự động biên dịch lại báo cáo

```bash
python3 scripts/generate_diagrams.py
python3 scripts/build_report.py
```
