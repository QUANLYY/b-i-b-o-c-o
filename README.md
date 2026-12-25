# Báo cáo Đồ án Chuyên ngành: Hệ thống Quản lý Khách sạn và Homestay LuxStay

**Trường Đại học Kinh tế Công nghiệp Long An (DLA) – Khoa Kỹ thuật Công nghệ**  
**Giảng viên hướng dẫn:** ThS. Ngô Văn Linh  
**Nhóm thực hiện (Lớp `24TH`):** Nguyễn Hoàng Phúc (`2452010030` – `phucnh24th-crypto`) & Huỳnh Gia Huy (`2452010008` – `hyuber`)

Kho lưu trữ tài liệu báo cáo phân tích, thiết kế, triển khai và kiểm thử **Hệ thống Quản lý Khách sạn và Homestay LuxStay** (trọn vẹn từ Trang bìa đến hết Tài liệu tham khảo), trình bày theo đúng quy chuẩn định dạng đồ án Microsoft Word của **ThS. Ngô Văn Linh – Khoa Kỹ thuật Công nghệ, Trường Đại học Kinh tế Công nghiệp Long An (DLA)**.

## Tài liệu trong kho lưu trữ

- **File Word (`.docx`):** [`report/BaoCao_QuanLy_KhachSan_Homestay.docx`](report/BaoCao_QuanLy_KhachSan_Homestay.docx)
- **File PDF (`.pdf`):** [`report/BaoCao_QuanLy_KhachSan_Homestay.pdf`](report/BaoCao_QuanLy_KhachSan_Homestay.pdf)
- **Bản xem nhanh Markdown (`.md`):** [`report/BaoCao_QuanLy_KhachSan_Homestay.md`](report/BaoCao_QuanLy_KhachSan_Homestay.md)
- **Thư mục hình ảnh, sơ đồ & khung giao diện:** [`report/diagrams/`](report/diagrams/)

## Cấu trúc nội dung báo cáo (76 trang khổ A4)

1. **Phần thủ tục đầu (không đánh số trang):** Trang bìa chính (Logo DLA chính thức, khung viền Art `basicWideMidline` 18 pt áp dụng riêng Section bìa, căn Tab không dùng bảng), Trang bìa phụ, Lời cảm ơn, Lời cam đoan & Bảng phân công công việc nhóm, Nhận xét GVHD (`ThS. Ngô Văn Linh`), Nhận xét GVPB.
2. **Danh mục đầu (đánh số La Mã `i–vii`, góc phải dưới trang):** Mục lục tự động (`TOC Options`: `Heading 1–3` & `Phan`), Danh mục từ viết tắt, Danh mục hình ảnh – đồ thị – bảng biểu (gồm 3 danh mục tự động: `8 Hình`, `12 Sơ đồ`, `28 Bảng`).
3. **Phần Mở đầu (bắt đầu số Ả Rập `1`):** Lý do chọn đề tài, mục tiêu, đối tượng – phạm vi, phương pháp nghiên cứu và bố cục báo cáo.
4. **Chương 1 – Tổng quan về đề tài và khảo sát hiện trạng:** Tổng quan mô hình Khách sạn & Homestay, quy trình nghiệp vụ thực tế, hạn chế quản lý thủ công, đối chiếu một số nền tảng hiện có và giải pháp đề xuất.
5. **Chương 2 – Cơ sở lý thuyết và công nghệ sử dụng:** Phân tích thiết kế UML 2.5, ASP.NET Core MVC (.NET 8), Entity Framework Core, mẫu Repository – Unit of Work, Microsoft SQL Server (chuẩn hóa 3NF), giao diện Responsive và an toàn thông tin cơ bản (kèm trích dẫn học thuật chuẩn ISO 690 `(1)–(10)`).
6. **Chương 3 – Phân tích và thiết kế hệ thống:** 22 yêu cầu chức năng (`FR-01` đến `FR-22`), Ma trận phân quyền RBAC 4 vai trò, 8 yêu cầu phi chức năng (`NFR-01` đến `NFR-08`), 9 sơ đồ UML – kiến trúc – ERD (`Sơ đồ 3.1` đến `Sơ đồ 3.9`), 4 bảng đặc tả Use Case cốt lõi (`UC-01`, `UC-04`, `UC-05`, `UC-08`) + 1 bảng tổng hợp 6 Use Case bổ trợ (`Bảng 3.8`), CSDL `LuxStayDb` 13 bảng chuẩn 3NF (`Bảng 3.9`–`Bảng 3.18`), quy tắc chống trùng lịch – tính hóa đơn và 6 khung giao diện chức năng phân mục rõ ràng `a)–f)` (`Hình 3.1` đến `Hình 3.6`).
7. **Chương 4 – Xây dựng và triển khai hệ thống:** Tổ chức giải pháp đa dự án (`Sơ đồ 4.1`), cài đặt 13 thực thể & ràng buộc Fluent API, mẫu Repository – Unit of Work, đường ống Middleware Pipeline – Scoped DI & bảo mật phiên (`Sơ đồ 4.2`), chống Overbooking bằng `Serializable Transaction`, thuật toán tính giá động (`Bảng 4.1`), phân công Controllers/RBAC (`Bảng 4.2`) và quy trình triển khai 4 giai đoạn (`Sơ đồ 4.3`).
8. **Chương 5 – Kiểm thử và đánh giá hệ thống:** Chiến lược kiểm thử đa tầng, 20 kịch bản kiểm thử chức năng – bảo mật (`TC-01` đến `TC-20`), biểu đồ mô phỏng doanh thu – công suất & kiểm thử chịu tải (`Hình 5.1`, `50–500 CCU`, SLA `< 300 ms`) và đánh giá mức độ hoàn thành.
9. **Phần Kết luận:** Kết quả đạt được, những hạn chế còn tồn tại và hướng phát triển tương lai.
10. **Phụ lục & Tài liệu tham khảo (số La Mã nối tiếp `viii–xii`):** Phụ lục A (30 cơ sở lưu trú mẫu), Phụ lục B (đặc tả chỉ mục & tiêu chí báo cáo), Phụ lục C (danh mục định tuyến URL & phân quyền), Tài liệu tham khảo tự động (`ISO 690 - Numerical Reference`, 10 nguồn tích hợp sẵn trong Word `Manage Sources`).

## Lưu ý khi chỉnh sửa trên Microsoft Word

- Mở file [`report/BaoCao_QuanLy_KhachSan_Homestay.docx`](report/BaoCao_QuanLy_KhachSan_Homestay.docx) bằng **Microsoft Word**: đã cài sẵn List Style `MucLuc` (`CHƯƠNG 1:`, `1.1.`, `1.1.1.`), Quick Style `Phan` hiển thị trực tiếp trên thanh Styles Gallery, `Heading 1/2/3`, `Normal`, `Caption` (`Hình`, `Sơ đồ`, `Bảng`), cùng đầy đủ 10 nguồn trong **References → Manage Sources** (`Style: ISO 690 - Numerical Reference`) và 22 trường trích dẫn `(1)–(10)` tự động.
- Sau khi chỉnh sửa nội dung, nhấn `Ctrl + A` rồi nhấn phím `F9` (chọn **Update entire table**) để Word tự động cập nhật lại số trang cho Mục lục, Danh mục hình ảnh/sơ đồ/bảng biểu và danh sách Tài liệu tham khảo.
