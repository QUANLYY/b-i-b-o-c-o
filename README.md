# Báo cáo Đồ án Chuyên ngành: Hệ thống Quản lý Khách sạn & Homestay LuxStay

**Trường Đại học Kinh tế Công nghiệp Long An (DLA) — Khoa Công nghệ Thông tin**  
**Nhóm thực hiện:** 2 thành viên đồng tác giả (`phucnh24th-crypto` & Thành viên 2)

Kho lưu trữ tài liệu báo cáo đồ án chuẩn Microsoft Word (~70 trang khổ A4) theo đúng quy chuẩn trình bày đồ án tốt nghiệp / chuyên ngành của **Trường Đại học Kinh tế Công nghiệp Long An (DLA)** (hướng dẫn *Mr. Ngô Linh - Computer Science*): trang bìa có Logo DLA & khung viền đôi, phân chia Section & đánh số trang La Mã (`i, ii, iii...`) / Ả Rập (`1, 2, 3...`), hệ thống `Heading 1/2/3`, nhãn chú thích tự động `SEQ Hình` / `SEQ Bảng`, **Mục lục tự động (`TOC`)**, **Danh mục hình ảnh tự động (`TOF`)**, **Danh mục bảng biểu tự động (`LOT`)** điền sẵn số trang thực, cùng **16 sơ đồ và khung giao diện chức năng độ phân giải cao**.

---

## Tải xuống và mở báo cáo

| Định dạng | Đường dẫn | Mô tả |
| :--- | :--- | :--- |
| **Microsoft Word (`.docx`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.docx`](report/BaoCao_QuanLy_KhachSan_Homestay.docx) | Bản Word chuẩn DLA (Times New Roman 13pt, A4 lề 3,5–2,0 cm, Logo DLA, Heading 1–3, Mục lục & Danh mục tự động `F9` có sẵn số trang thực, bảng phân công 2 thành viên). |
| **PDF (`.pdf`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.pdf`](report/BaoCao_QuanLy_KhachSan_Homestay.pdf) | Bản xuất trực tiếp từ `.docx` (~70 trang A4), giữ nguyên bố cục in ấn và mục lục chấm dẫn. |
| **Markdown (`.md`)** | [`report/BaoCao_QuanLy_KhachSan_Homestay.md`](report/BaoCao_QuanLy_KhachSan_Homestay.md) | Bản đọc trực tiếp trên GitHub kèm đầy đủ 16 sơ đồ, khung giao diện chức năng và bảng biểu. |

---

## Bộ 6 khung hình ảnh giao diện chức năng & 10 sơ đồ phân tích thiết kế (`report/diagrams/`)

### Khung giao diện chức năng (UI/UX Mockups)
- `fig10_ui_homepage_wireframe.png` — Trang chủ & Tìm kiếm nhanh Khách sạn – Homestay
- `fig13_ui_room_detail_booking.png` — Chi tiết Phòng/Homestay, Tiện nghi & Biểu mẫu Đặt phòng (Voucher + VAT)
- `fig15_ui_customer_bookings_review.png` — Khách hàng: Lịch sử đặt phòng, Hủy phòng & Đánh giá sao
- `fig11_ui_admin_dashboard.png` — Quản trị Dashboard & Sơ đồ trạng thái phòng trực quan (Room Rack)
- `fig14_ui_checkin_checkout_invoice.png` — Lễ tân: Check-in / Check-out, Dịch vụ phát sinh & Hóa đơn điện tử
- `fig16_ui_login_register_rbac.png` — Đăng nhập tài khoản & Quản lý Phân quyền người dùng (RBAC)

### Sơ đồ Kiến trúc, UML, Cơ sở dữ liệu & Thống kê
- `logo_dla.png` — Logo Trường Đại học Kinh tế Công nghiệp Long An (DLA)
- `fig01_system_architecture.png` — Kiến trúc phân tầng tổng thể hệ thống LuxStay
- `fig02_usecase_overview.png` — Sơ đồ Use Case tổng quát (4 tác nhân, 14 Use Case)
- `fig03_usecase_booking.png` — Sơ đồ Use Case chi tiết phân hệ Đặt phòng & Thanh toán
- `fig04_activity_booking.png` — Sơ đồ hoạt động quy trình Đặt phòng, Check-in & Check-out
- `fig05_sequence_booking.png` — Sơ đồ tuần tự nghiệp vụ Đặt phòng & Chống Overbooking
- `fig06_sequence_search.png` — Sơ đồ tuần tự Tìm kiếm & Lọc phòng trống
- `fig07_erd.png` — Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu `LuxStayDb` (13 bảng chuẩn 3NF)
- `fig08_class_diagram.png` — Sơ đồ lớp tầng `Core.Database` (Repository & Unit of Work)
- `fig09_state_booking.png` — Sơ đồ trạng thái Đơn đặt phòng & Tình trạng phòng
- `fig12_analytics_performance.png` — Biểu đồ Doanh thu/Công suất 2026 & Kiểm thử tải ASP.NET Core 8

---

## Hướng dẫn nhanh khi chỉnh sửa trên Microsoft Word

1. Tải file [`report/BaoCao_QuanLy_KhachSan_Homestay.docx`](report/BaoCao_QuanLy_KhachSan_Homestay.docx) và mở bằng **Microsoft Word**.
2. Điền thông tin cá nhân của **2 thành viên**, **Giảng viên hướng dẫn**, **Lớp/Khóa** vào các ô `[...]` ở **Trang bìa chính**, **Trang bìa phụ** và bảng **Phân công công việc nhóm**.
3. Nếu bạn chỉnh sửa thêm nội dung làm thay đổi số trang, chỉ cần nhấn `Ctrl + A` rồi nhấn phím `F9` → chọn **Update entire table** để Word tự động cập nhật lại **Mục lục**, **Danh mục hình ảnh** và **Danh mục bảng biểu**.

---

## Cách tự động biên dịch lại báo cáo từ mã nguồn script

```bash
python3 scripts/generate_dla_logo.py
python3 scripts/generate_diagrams.py
python3 scripts/generate_ui_screens.py
python3 scripts/build_report.py
```
