# BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH: HỆ THỐNG QUẢN LÝ KHÁCH SẠN & HOMESTAY LUXSTAY

> **Trường:** Trường Đại học Kinh tế Công nghiệp Long An (DLA) — Khoa Công nghệ Thông tin  
> **Đề tài:** Phân tích, thiết kế Hệ thống Quản lý Khách sạn & Homestay LuxStay  
> **Nhóm thực hiện:** 2 thành viên (đồng tác giả)  
> **Tài liệu đính kèm:** [Bản Word chuẩn DLA (.docx)](BaoCao_QuanLy_KhachSan_Homestay.docx) | [Bản PDF (.pdf)](BaoCao_QuanLy_KhachSan_Homestay.pdf)

---

## MỤC LỤC

- **MỞ ĐẦU**
  - 1. Lý do chọn đề tài
  - 2. Mục tiêu của đề tài
  - 3. Đối tượng và phạm vi nghiên cứu
  - 4. Phương pháp nghiên cứu
  - 5. Bố cục của báo cáo
- **CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG**
  - 1.1. Bối cảnh thị trường du lịch và lưu trú Khách sạn – Homestay tại Việt Nam
  - 1.2. Khảo sát quy trình nghiệp vụ thực tế tại các cơ sở lưu trú
  - 1.3. Phân tích những hạn chế của phương thức quản lý truyền thống
  - 1.4. Khảo sát và đánh giá các hệ thống hiện có trên thị trường
  - 1.5. Đề xuất giải pháp và mục tiêu hệ thống LuxStay
- **CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG**
  - 2.1. Tổng quan nền tảng .NET 8.0 và ASP.NET Core MVC
  - 2.2. Entity Framework Core 8.0 và phương pháp tiếp cận Code-First
  - 2.3. Hệ quản trị cơ sở dữ liệu Microsoft SQL Server
  - 2.4. Các mẫu thiết kế kiến trúc phần mềm áp dụng
  - 2.5. Công nghệ giao diện người dùng (Frontend) và Thiết kế Responsive
  - 2.6. Cơ sở lý thuyết về bảo mật ứng dụng Web
  - 2.7. Môi trường phát triển và công cụ quản lý mã nguồn
- **CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG**
  - 3.1. Phân tích yêu cầu chức năng
  - 3.2. Phân tích yêu cầu phi chức năng
  - 3.3. Mô hình hóa chức năng bằng sơ đồ Use Case
  - 3.4. Mô hình hóa quy trình nghiệp vụ và hành vi hệ thống
  - 3.5. Thiết kế kiến trúc tổng thể hệ thống
  - 3.6. Thiết kế cơ sở dữ liệu LuxStayDb
  - 3.7. Thiết kế lớp và Thiết kế giao diện người dùng (UI/UX)
- **CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG**
  - 4.1. Tổ chức cấu trúc Solution và các Project
  - 4.2. Cài đặt các lớp thực thể (Entity Models) trong Core.Database
  - 4.3. Cài đặt ApplicationDbContext với Fluent API
  - 4.4. Cài đặt Repository Pattern và Unit of Work
  - 4.5. Cấu hình Dependency Injection, Pipeline và Kết nối CSDL
  - 4.6. Cài đặt tầng nghiệp vụ trọng tâm: Chống Overbooking và Tính giá động
  - 4.7. Xây dựng Controllers và Giao diện Razor Views
  - 4.8. Hướng dẫn cài đặt, chạy Migration và triển khai hệ thống
- **CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG**
  - 5.1. Chiến lược, phạm vi và môi trường kiểm thử
  - 5.2. Danh sách kịch bản kiểm thử chi tiết (Test Cases)
  - 5.3. Đánh giá hiệu năng và mô phỏng kết quả vận hành
  - 5.4. Đánh giá mức độ hoàn thành so với mục tiêu đề ra
- **CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN**
  - 6.1. Kết quả đạt được
  - 6.2. Những hạn chế còn tồn tại
  - 6.3. Hướng phát triển trong tương lai
- **TÀI LIỆU THAM KHẢO**
- **PHỤ LỤC**
  - Phụ lục A: Danh mục 30 cơ sở Homestay tiêu biểu trên hệ thống LuxStay
  - Phụ lục B: Script T-SQL tối ưu chỉ mục và truy vấn báo cáo doanh thu
  - Phụ lục C: Danh mục định tuyến (Routes & Endpoints) toàn hệ thống

---


# MỞ ĐẦU


## 1. Lý do chọn đề tài

Trong bối cảnh nền kinh tế số phát triển mạnh mẽ sau giai đoạn phục hồi du lịch toàn cầu, ngành dịch vụ lưu trú tại Việt Nam — đặc biệt là phân khúc khách sạn boutique, biệt thự nghỉ dưỡng và homestay cao cấp — đang chứng kiến tốc độ tăng trưởng vượt bậc. Các điểm đến trọng điểm như Sa Pa, Hạ Long, Hà Nội, Ninh Bình, Huế, Đà Nẵng, Hội An, Nha Trang, Đà Lạt, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo và Phú Quốc thu hút hàng chục triệu lượt khách nội địa và quốc tế mỗi năm. Nhu cầu của du khách hiện đại không chỉ dừng lại ở việc tìm một nơi nghỉ qua đêm, mà hướng tới những trải nghiệm lưu trú mang bản sắc văn hóa địa phương, không gian kiến trúc tinh tế, tiện nghi đẳng cấp và quy trình đặt phòng nhanh chóng, minh bạch trên môi trường trực tuyến.

Tuy nhiên, qua khảo sát thực tế tại nhiều khách sạn quy mô vừa và nhỏ cũng như các chuỗi homestay tại Việt Nam, công tác quản lý vận hành hiện vẫn còn nhiều bất cập. Phần lớn cơ sở vẫn sử dụng phương pháp thủ công như ghi chép sổ sách, quản lý lịch phòng bằng bảng tính Excel rời rạc hoặc chốt đơn thủ công qua tin nhắn Facebook, Zalo và điện thoại. Cách làm này dẫn đến hàng loạt vấn đề nghiêm trọng: tình trạng trùng lịch đặt phòng (overbooking) vào mùa cao điểm gây mất uy tín thương hiệu; sai sót khi tính tiền phòng kết hợp phụ thu, dịch vụ phát sinh và mã khuyến mãi; khó theo dõi trạng thái dọn dẹp buồng phòng theo thời gian thực; và đặc biệt là chủ cơ sở thiếu các báo cáo thống kê trực quan về công suất phòng, doanh thu theo khu vực và phản hồi của khách hàng để đưa ra quyết định kinh doanh kịp thời.

Mặt khác, các phần mềm quản lý khách sạn (Property Management System – PMS) thương mại trên thị trường thường có chi phí thuê bao hàng tháng cao, kiến trúc đóng khó tùy biến theo đặc thù kết hợp giữa khách sạn truyền thống (quản lý theo hạng phòng và số phòng) với mô hình homestay/villa nguyên căn. Xuất phát từ nhu cầu thực tiễn đó, nhóm thực hiện lựa chọn đề tài “Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay” nhằm xây dựng một giải pháp phần mềm toàn diện, hiện đại, chuẩn kiến trúc phân tầng và có khả năng mở rộng lâu dài.


## 2. Mục tiêu của đề tài

Mục tiêu tổng quát của đề tài là phân tích, thiết kế và xây dựng hoàn chỉnh một hệ thống quản lý khách sạn và homestay trực tuyến đáp ứng đồng thời hai nhóm đối tượng chính: khách hàng tìm kiếm và đặt phòng trực tuyến, cùng đội ngũ lễ tân, chủ cơ sở và quản trị viên vận hành hệ thống. Các mục tiêu cụ thể bao gồm:

- Nghiên cứu và làm chủ hệ sinh thái công nghệ .NET 8.0, ASP.NET Core MVC, Entity Framework Core 8.0 (Code-First) và Microsoft SQL Server.
- Áp dụng bài bản các mẫu thiết kế phần mềm hiện đại gồm Repository Pattern, Generic Repository, Unit of Work Pattern và Dependency Injection (DI) để tách biệt rõ ràng giữa tầng giao diện (homestayweb) và tầng truy cập dữ liệu (Core.Database).
- Xây dựng cơ sở dữ liệu quan hệ chuẩn hóa đạt dạng chuẩn 3NF (LuxStayDb) với 12 bảng dữ liệu cốt lõi và mở rộng, đảm bảo toàn vẹn tham chiếu và hỗ trợ giao dịch ACID chống trùng lịch đặt phòng.
- Thiết kế giao diện người dùng (UI/UX) sang trọng, hiện đại, tương thích đa thiết bị (Responsive) bằng Bootstrap 5.3, Font Awesome 6 và bảng màu Luxury Dark & Gold (#d4af37) hiện đại, sang trọng.
- Triển khai đầy đủ chu trình nghiệp vụ lưu trú khép kín: Tìm kiếm/lọc đa tiêu chí theo 3 miền Bắc – Trung – Nam, Đặt phòng trực tuyến, Áp dụng voucher, Xác nhận đơn, Check-in/Check-out, Quản lý tình trạng phòng, Dịch vụ phát sinh, Xuất hóa đơn, Đánh giá sao và Dashboard thống kê doanh thu.
- Thực hiện kiểm thử chức năng, kiểm thử bảo mật cơ bản (RBAC, CSRF, XSS, SQL Injection) và kiểm thử tải để đánh giá độ ổn định của hệ thống.


## 3. Đối tượng và phạm vi nghiên cứu

Đối tượng nghiên cứu của đề tài là quy trình nghiệp vụ quản lý đặt phòng, vận hành buồng phòng, quản lý dịch vụ bổ sung, thanh toán hóa đơn, chăm sóc khách hàng và phân tích doanh thu tại các cơ sở khách sạn boutique và hệ thống homestay nghỉ dưỡng cao cấp tại Việt Nam; đồng thời nghiên cứu các kỹ thuật thiết kế kiến trúc phần mềm Web trên nền tảng ASP.NET Core MVC.

Phạm vi của đề tài tập trung vào các khía cạnh sau:

- Phạm vi nghiệp vụ: Bao phủ toàn bộ vòng đời đặt phòng và lưu trú của khách hàng (tìm kiếm, đặt phòng, hủy phòng, nhận phòng, sử dụng dịch vụ, trả phòng, thanh toán, đánh giá) và công tác quản trị (quản lý danh mục cơ sở lưu trú, hạng phòng, số phòng, khu vực, tiện nghi, khuyến mãi, tài khoản phân quyền và báo cáo thống kê).
- Phạm vi dữ liệu: Quản lý danh mục 30 cơ sở homestay và khách sạn tiêu biểu trải dài 3 miền Bắc – Trung – Nam của hệ thống LuxStay cùng dữ liệu giao dịch mô phỏng cho năm 2026.
- Phạm vi kỹ thuật: Ứng dụng Web đa tầng chạy trên .NET 8.0, lưu trữ trên Microsoft SQL Server (LocalDB/SQL Server Express/Enterprise). Các tính năng tích hợp cổng thanh toán ngân hàng thực tế (VNPay/MoMo production) và đồng bộ hai chiều với OTA quốc tế (Booking.com/Airbnb) được thiết kế sẵn giao diện mở rộng (interface) và mô phỏng ở mức sandbox trong phạm vi đồ án.


## 4. Phương pháp nghiên cứu

- Phương pháp khảo sát thực tế và thu thập yêu cầu: Nghiên cứu quy trình lễ tân, đặt phòng, quản lý buồng phòng thực tế và phân tích các nền tảng lưu trú hàng đầu như Airbnb, Booking.com, EzCloud và KiotViet Hotel để rút ra bộ tính năng chuẩn.
- Phương pháp phân tích thiết kế hướng đối tượng (OOAD) với chuẩn UML 2.5: Mô hình hóa hệ thống thông qua sơ đồ Use Case, sơ đồ hoạt động (Activity Diagram), sơ đồ tuần tự (Sequence Diagram), sơ đồ trạng thái (State Machine), sơ đồ lớp (Class Diagram) và sơ đồ thực thể kết hợp (ERD).
- Phương pháp phát triển lặp tăng trưởng (Iterative & Incremental Development): Xây dựng hệ thống theo kiến trúc hai dự án tách biệt (Core.Database và homestayweb), từng bước hoàn thiện tầng dữ liệu, tầng nghiệp vụ, tầng giao diện và tiến hành kiểm thử hồi quy sau mỗi giai đoạn.
- Phương pháp thực nghiệm và kiểm thử phần mềm: Xây dựng bộ kịch bản kiểm thử hộp đen (Black-box Testing), kiểm thử giao dịch đồng thời và đo lường hiệu năng truy vấn trên cơ sở dữ liệu mẫu.


## 5. Bố cục của báo cáo

Ngoài phần Mở đầu, Danh mục, Tài liệu tham khảo và Phụ lục, nội dung chính của báo cáo được tổ chức thành 6 chương có tính kế thừa chặt chẽ:

- Chương 1 — Tổng quan về đề tài và khảo sát hiện trạng: Trình bày bối cảnh ngành lưu trú, phân tích quy trình thực tế, hạn chế của cách làm truyền thống, so sánh các hệ thống hiện có và đề xuất giải pháp LuxStay.
- Chương 2 — Cơ sở lý thuyết và công nghệ sử dụng: Hệ thống hóa nền tảng lý thuyết về .NET 8, ASP.NET Core MVC, EF Core Code-First, SQL Server, các mẫu thiết kế Repository/Unit of Work, giao diện Bootstrap 5 và an toàn thông tin ứng dụng Web.
- Chương 3 — Phân tích và thiết kế hệ thống: Đặc tả yêu cầu chức năng và phi chức năng, sơ đồ Use Case kèm bảng đặc tả chi tiết, sơ đồ động (Activity, Sequence, State), kiến trúc hệ thống, thiết kế CSDL 12 bảng chuẩn 3NF, sơ đồ lớp và thiết kế giao diện UI/UX.
- Chương 4 — Xây dựng và triển khai hệ thống: Trình bày cấu trúc Solution, cài đặt chi tiết tầng Core.Database, tầng nghiệp vụ chống trùng lịch và tính giá, Controllers/Views, bảo mật và hướng dẫn cài đặt triển khai.
- Chương 5 — Kiểm thử và đánh giá hệ thống: Thiết kế kế hoạch kiểm thử, bộ 20 kịch bản Test Case chi tiết, kết quả kiểm thử tải (Load Test) và đánh giá mức độ đáp ứng mục tiêu.
- Chương 6 — Kết luận và hướng phát triển: Tổng kết kết quả đạt được, chỉ ra những hạn chế còn tồn tại và đề xuất lộ trình nâng cấp hệ thống trong tương lai.


# CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG


## 1.1. Bối cảnh thị trường du lịch và lưu trú Khách sạn – Homestay tại Việt Nam

Du lịch được xác định là một trong những ngành kinh tế mũi nhọn của Việt Nam trong chiến lược phát triển giai đoạn 2025–2030. Cùng với sự mở rộng mạnh mẽ của hạ tầng giao thông hàng không, đường cao tốc và chính sách thị thực điện tử (e-Visa) thông thoáng, lượng khách du lịch nội địa và quốc tế tăng trưởng ổn định qua từng năm. Song hành với đà tăng trưởng này là sự chuyển dịch rõ rệt trong hành vi lựa chọn cơ sở lưu trú của du khách.

Nếu như trước đây khách du lịch chủ yếu tập trung vào các khách sạn truyền thống theo tiêu chuẩn sao tại trung tâm đô thị, thì hiện nay mô hình kết hợp giữa Khách sạn Boutique (quy mô 10–50 phòng, thiết kế cá tính, dịch vụ cá nhân hóa) và Homestay/Villa nghỉ dưỡng (căn nhà gỗ, biệt thự hồ bơi, nhà sàn cải tiến gắn liền với cảnh quan thiên nhiên) đã trở thành xu hướng chủ đạo. Đặc biệt, nhóm khách hàng trẻ (Gen Z, Millennials) và các gia đình có thu nhập trung bình – khá ưu tiên những không gian nghỉ dưỡng có tính thẩm mỹ cao, tiện nghi đầy đủ (hồ bơi vô cực, spa, ẩm thực địa phương) và khả năng đặt phòng trực tuyến tức thì trên điện thoại hoặc máy tính.

Tại Việt Nam, bản đồ phân bố các cơ sở khách sạn boutique và homestay cao cấp trải đều theo 3 vùng miền đặc trưng với tính mùa vụ khác nhau rõ rệt:

- Khu vực Miền Bắc (Sa Pa, Mộc Châu, Y Tý, Hà Nội, Tam Đảo, Ba Vì, Cúc Phương, Pù Luông, Vịnh Hạ Long): Thế mạnh về du lịch sinh thái núi rừng, săn mây, ruộng bậc thang và du lịch di sản phố cổ; cao điểm vào mùa thu – đông (tháng 9 đến tháng 3) và các kỳ nghỉ lễ.
- Khu vực Miền Trung (Huế, Đà Nẵng, Hội An, Nha Trang): Hội tụ du lịch di sản văn hóa thế giới kết hợp nghỉ dưỡng biển cao cấp; lượng khách quốc tế lớn và cao điểm kéo dài từ tháng 4 đến tháng 8.
- Khu vực Miền Nam & Tây Nguyên (Đà Lạt, Bảo Lộc, Tuyền Lâm, Tà Đùng, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo, Phú Quốc): Khí hậu ôn hòa quanh năm hoặc nắng ấm biển đảo; nhu cầu nghỉ dưỡng cuối tuần (staycation) từ khu vực TP. Hồ Chí Minh và Đông Nam Bộ luôn duy trì ở mức cao.

Sự đa dạng về loại hình cơ sở (từ phòng đơn khách sạn cho tới biệt thự nguyên căn), biến động giá theo mùa vụ – cuối tuần và phân bố địa lý rộng khắp đặt ra bài toán chuyển đổi số cấp thiết cho các chủ đầu tư và đơn vị vận hành chuỗi lưu trú. Một hệ thống quản lý tập trung không chỉ giúp tối ưu hóa công suất phòng (Occupancy Rate) mà còn nâng cao doanh thu bình quân trên mỗi phòng sẵn có (RevPAR) và chuẩn hóa chất lượng dịch vụ trên toàn hệ thống.


## 1.2. Khảo sát quy trình nghiệp vụ thực tế tại các cơ sở lưu trú

Để thiết kế hệ thống bám sát nhu cầu vận hành thực tế, nhóm nghiên cứu đã tiến hành khảo sát quy trình làm việc điển hình tại các cơ sở khách sạn nhỏ và chuỗi homestay nghỉ dưỡng (quy mô từ 5 đến 40 phòng/căn). Nhìn chung, vòng đời nghiệp vụ vận hành lưu trú gồm 6 giai đoạn cốt lõi liên kết chặt chẽ với nhau:


**Bảng 1: Tổng hợp các giai đoạn nghiệp vụ cốt lõi tại cơ sở Khách sạn & Homestay**

| STT | Giai đoạn nghiệp vụ | Bộ phận phụ trách | Mô tả hoạt động chi tiết | Dữ liệu phát sinh |
| --- | --- | --- | --- | --- |
| 1 | Quản lý danh mục & Thiết lập giá | Quản trị viên / Chủ cơ sở | Khai báo thông tin cơ sở, khu vực, hạng phòng, danh sách phòng, tiện nghi đi kèm, giá ngày thường/cuối tuần và chính sách khuyến mãi. | Hồ sơ cơ sở, bảng giá, ảnh phòng, voucher |
| 2 | Tiếp nhận yêu cầu & Đặt phòng | Khách hàng / Lễ tân | Khách tìm kiếm phòng trống theo ngày nhận – trả và số người; hệ thống kiểm tra lịch trống, tính tổng tiền tạm tính và tạo mã đặt phòng. | Đơn đặt phòng (Booking), tiền đặt cọc |
| 3 | Xác nhận & Giữ phòng | Lễ tân / Hệ thống | Kiểm tra thanh toán cọc hoặc phê duyệt đơn; chuyển trạng thái đơn sang Confirmed và khóa lịch phòng tránh trùng lặp. | Trạng thái đơn, thông báo xác nhận |
| 4 | Nhận phòng (Check-in) | Lễ tân | Đón khách, đối chiếu thông tin CCCD/Hộ chiếu, bàn giao chìa khóa/thẻ phòng, chuyển trạng thái phòng sang Occupied. | Thời gian Check-in thực tế, thông tin lưu trú |
| 5 | Phục vụ lưu trú & Dịch vụ bổ sung | Lễ tân / Buồng phòng | Ghi nhận các dịch vụ phát sinh như ăn sáng, spa, đưa đón sân bay, thuê xe máy, minibar, phụ thu thêm người hoặc nhận phòng sớm. | Chi tiết dịch vụ phát sinh (BookingServices) |
| 6 | Trả phòng (Check-out) & Báo cáo | Lễ tân / Quản lý | Kiểm tra phòng, tổng hợp hóa đơn tiền phòng + dịch vụ + VAT - giảm giá, thu tiền, chuyển phòng sang Cleaning, mời khách đánh giá và tổng hợp báo cáo. | Hóa đơn (Invoice), đánh giá (Review), báo cáo doanh thu |

Bên cạnh quy trình tuyến tính trên, thực tế vận hành còn phát sinh nhiều tình huống ngoại lệ phức tạp đòi hỏi phần mềm phải xử lý linh hoạt: khách yêu cầu thay đổi ngày nhận/trả phòng, khách hủy phòng trước thời hạn (hoàn 100% hoặc phạt 50% theo chính sách), khách đặt nhưng không đến (No-Show), khách trả phòng muộn phát sinh phụ thu theo giờ, hoặc phòng gặp sự cố kỹ thuật (máy lạnh, đường nước) cần chuyển sang trạng thái bảo trì (Maintenance) và điều phối đổi sang phòng tương đương cho khách.


## 1.3. Phân tích những hạn chế của phương thức quản lý truyền thống

Hiện nay, nhiều chủ homestay và khách sạn quy mô nhỏ vẫn dựa vào sổ ghi chép giấy, tệp Excel lưu trên máy tính quầy lễ tân kết hợp trao đổi qua Zalo/Messenger. Khi lượng khách và số lượng cơ sở tăng lên, phương thức quản lý thủ công bộc lộ 6 hạn chế mang tính hệ thống sau đây:

- Nguy cơ trùng lịch đặt phòng (Overbooking) rất cao: Khi hai nhân viên hoặc khách hàng đặt cùng một căn homestay qua các kênh khác nhau mà không có cơ chế kiểm tra và khóa giao dịch tập trung, việc bán trùng phòng là điều khó tránh khỏi, trực tiếp làm giảm uy tín và phát sinh chi phí đền bù.
- Sai sót trong tính toán công nợ và hóa đơn: Việc cộng dồn thủ công số đêm lưu trú, giá cuối tuần, dịch vụ phát sinh (spa, minibar, đưa đón), mã giảm giá và thuế VAT dễ gây nhầm lẫn, kéo dài thời gian làm thủ tục trả phòng (Check-out) cho khách.
- Thiếu minh bạch và khó kiểm soát thất thoát: Quản lý bằng Excel rời rạc không lưu vết lịch sử chỉnh sửa (Audit Trail), khiến chủ cơ sở khó phát hiện các trường hợp lễ tân thu tiền không nhập sổ, tự ý giảm giá hoặc bỏ sót hóa đơn dịch vụ bổ sung.
- Mất đồng bộ giữa bộ phận lễ tân và buồng phòng (Housekeeping): Lễ tân thường phải gọi điện hoặc nhắn tin hỏi nhân viên dọn phòng xem phòng đã sạch để giao cho khách mới hay chưa, gây chậm trễ trong khung giờ cao điểm Check-in (14:00).
- Trải nghiệm khách hàng chưa chuyên nghiệp: Khách hàng không thể tự tra cứu tình trạng phòng trống theo thời gian thực, không nhận được mã đặt phòng chuẩn hóa và hóa đơn điện tử rõ ràng, làm giảm tỷ lệ chuyển đổi (Conversion Rate) từ khách ghé thăm thành khách đặt phòng.
- Khó khăn trong tổng hợp báo cáo kinh doanh: Cuối tháng, chủ cơ sở phải mất hàng giờ cộng tay từng bảng tính để biết tỷ lệ lấp đầy phòng, khu vực nào bán chạy nhất, hay điểm đánh giá trung bình của từng homestay đang tăng hay giảm.


## 1.4. Khảo sát và đánh giá các hệ thống hiện có trên thị trường

Trước khi thiết kế giải pháp LuxStay, nhóm thực hiện đã khảo sát 4 hệ thống tiêu biểu đang được sử dụng phổ biến tại Việt Nam, đại diện cho hai nhóm: Sàn đặt phòng trực tuyến (OTA – Online Travel Agency) như Airbnb, Booking.com và Phần mềm quản lý khách sạn (PMS) như EzCloud, KiotViet Hotel.


**Bảng 2: So sánh các nền tảng quản lý và đặt phòng lưu trú phổ biến với giải pháp đề xuất LuxStay**

| Tiêu chí đánh giá | Airbnb / Booking.com (OTA) | EzCloud Hotel (PMS) | KiotViet Hotel (PMS) | LuxStay (Giải pháp đề xuất) |
| --- | --- | --- | --- | --- |
| Mô hình chính | Sàn trung gian đặt phòng toàn cầu | Phần mềm quản trị vận hành khách sạn chuyên sâu | Phần mềm quản lý lưu trú cho cơ sở nhỏ | Hệ thống tích hợp Website đặt phòng trực tiếp + PMS quản trị |
| Phí hoa hồng / Chi phí duy trì | Cao (15% – 20% mỗi đơn đặt phòng) | Thuê bao định kỳ theo số lượng phòng | Thuê bao định kỳ theo gói tính năng | 0% hoa hồng bán trực tiếp; tự chủ mã nguồn & hạ tầng |
| Hỗ trợ đồng thời Khách sạn & Homestay | Tốt, nhưng tách biệt quy trình quản trị nội bộ | Mạnh về Khách sạn, ít tối ưu cho đặt trực tiếp Homestay | Cơ bản, hạn chế giao diện thương hiệu riêng | Thiết kế hợp nhất: Quản lý cơ sở -> Hạng phòng -> Phòng/Căn |
| Giao diện thương hiệu riêng (Direct Booking) | Không (hiển thị chung hàng nghìn đối thủ) | Phải mua thêm module Booking Engine riêng | Hạn chế khả năng tùy biến giao diện | Tích hợp sẵn giao diện Luxury Web mang bản sắc riêng |
| Chống trùng lịch (Overbooking) | Tốt trên nội bộ sàn | Tốt (qua khóa lịch PMS) | Tốt ở mức cơ bản | Xử lý chặt bằng Transaction Serializable trên SQL Server |
| Quản lý dịch vụ phát sinh & Hóa đơn | Không hỗ trợ nghiệp vụ tại quầy | Đầy đủ (Minibar, Spa, VAT) | Khá đầy đủ cho quy mô nhỏ | Đầy đủ: Services, BookingServices, Voucher, Invoices |
| Khả năng tùy biến & Mở rộng mã nguồn | Không thể tùy biến | Mã nguồn đóng (SaaS) | Mã nguồn đóng (SaaS) | Kiến trúc mở .NET 8, Repository + Unit of Work dễ mở rộng |

Từ Bảng 1.2 có thể nhận thấy một khoảng trống rõ rệt trên thị trường: các sàn OTA mang lại lưu lượng khách hàng lớn nhưng thu phí hoa hồng cao (15–20%) và không cung cấp công cụ vận hành tại quầy; trong khi các phần mềm PMS dạng SaaS lại đóng mã nguồn và đòi hỏi chi phí thuê bao lâu dài cùng phụ phí nếu muốn xây dựng website bán phòng trực tiếp mang thương hiệu riêng. Do đó, việc xây dựng hệ thống LuxStay tích hợp cả Cổng đặt phòng trực tiếp (Direct Booking Website) và Phân hệ quản trị vận hành (PMS Dashboard) trên cùng một cơ sở dữ liệu thống nhất mang lại giá trị thực tiễn cao.


## 1.5. Đề xuất giải pháp và mục tiêu hệ thống LuxStay

Với định hướng xây dựng một nền tảng thương hiệu riêng mang tên LuxStay (cơ sở dữ liệu LuxStayDb), giải pháp đề xuất được thiết kế thành Hệ thống Quản lý Khách sạn & Homestay hợp nhất với 4 trụ cột chính:

- Trụ cột 1 — Trải nghiệm tìm kiếm và đặt phòng đẳng cấp (Customer Portal): Giao diện tối giản sang trọng tông màu đen – vàng ánh kim (#d4af37), trình diễn trực quan 30+ cơ sở nghỉ dưỡng khắp 3 miền Bắc – Trung – Nam, bộ lọc thông minh theo khu vực, khoảng giá, ngày trống, số khách và tiện nghi.
- Trụ cột 2 — Vận hành khách sạn & homestay chuẩn hóa (Operations PMS): Sơ đồ phòng trực quan (Room Rack) theo thời gian thực, quy trình duyệt đơn – Check-in – ghi nhận dịch vụ bổ sung – Check-out khép kín, tự động chuyển trạng thái buồng phòng sang Cleaning sau khi trả phòng.
- Trụ cột 3 — Toàn vẹn dữ liệu & Kiến trúc phần mềm bền vững (Clean Modular Architecture): Tách biệt hoàn toàn dự án lõi dữ liệu Core.Database khỏi dự án Web homestayweb; áp dụng EF Core 8, Generic Repository, Unit of Work và SQL Server Transaction để loại bỏ hoàn toàn rủi ro trùng lịch.
- Trụ cột 4 — Quản trị thông minh dựa trên dữ liệu (Analytics & Governance): Hệ thống phân quyền 4 vai trò (Guest, Customer, Staff/Host, Admin), quản trị mã khuyến mãi, kiểm duyệt đánh giá thực từ khách đã lưu trú và bảng điều khiển thống kê doanh thu, công suất phòng theo tháng và khu vực.


# CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG


## 2.1. Tổng quan nền tảng .NET 8.0 và ASP.NET Core MVC

.NET 8.0 là phiên bản Hỗ trợ dài hạn (Long-Term Support – LTS) của nền tảng phát triển phần mềm mã nguồn mở, đa nền tảng do Microsoft phát triển. So với các thế hệ .NET Framework truyền thống chỉ chạy trên Windows, .NET 8.0 vận hành mượt mà trên cả Windows, Linux và macOS, đồng thời mang lại bước nhảy vọt về hiệu năng nhờ trình biên dịch JIT cải tiến (Dynamic PGO), quản lý bộ nhớ tối ưu (Garbage Collector thế hệ mới) và máy chủ web tích hợp Kestrel có khả năng xử lý hàng trăm nghìn yêu cầu mỗi giây.

ASP.NET Core MVC là framework xây dựng ứng dụng web theo mẫu kiến trúc Model – View – Controller trên nền .NET 8.0. Trong dự án LuxStay (homestayweb), mô hình MVC giúp phân tách rạch ròi ba mối quan tâm cốt lõi (Separation of Concerns):

- Model: Đại diện cho dữ liệu miền nghiệp vụ (Entity Models trong Core.Database) và các đối tượng truyền tải dữ liệu hiển thị (ViewModels / DTOs) cùng các luật kiểm tra hợp lệ (Data Annotations Validation).
- View: Sử dụng Razor View Engine (.cshtml) kết hợp mã HTML5 và cú pháp C# nhúng (@Model, @foreach, Tag Helpers như asp-controller, asp-action, asp-for) để kết xuất trang web động an toàn, tự động mã hóa HTML nhằm phòng chống tấn công XSS.
- Controller: Tiếp nhận yêu cầu HTTP thông qua cơ chế Routing, điều phối gọi các dịch vụ nghiệp vụ hoặc Unit of Work thông qua Dependency Injection, xử lý trạng thái và trả về kết quả (ViewResult, RedirectToActionResult, JsonResult).

Một điểm mạnh đặc trưng của ASP.NET Core là đường ống xử lý yêu cầu (HTTP Request Pipeline) dựa trên Middleware và bộ chứa Dependency Injection (DI Container) tích hợp sẵn. Trong tệp Program.cs của LuxStay, các thành phần như UseExceptionHandler, UseHsts, UseHttpsRedirection, UseStaticFiles, UseRouting, UseAuthentication và UseAuthorization được sắp xếp theo đúng thứ tự xử lý. Đồng thời, DI Container quản lý vòng đời dịch vụ với 3 phạm vi chuẩn: Transient (tạo mới mỗi lần yêu cầu), Scoped (tạo một thể hiện duy nhất cho mỗi HTTP Request — phù hợp nhất cho ApplicationDbContext và IUnitOfWork), và Singleton (tạo duy nhất một lần trong suốt vòng đời ứng dụng).


## 2.2. Entity Framework Core 8.0 và phương pháp tiếp cận Code-First

Entity Framework Core (EF Core) 8.0 là thư viện ánh xạ hướng đối tượng – quan hệ (ORM – Object-Relational Mapper) hiện đại, nhẹ và mở rộng cao dành cho .NET. Thay vì viết thủ công hàng trăm câu lệnh SQL rời rạc với ADO.NET dễ gây lỗi chính tả và khó bảo trì, lập trình viên làm việc trực tiếp với các đối tượng C# mạnh kiểu (strongly-typed) và biểu thức truy vấn LINQ (Language Integrated Query).

Hệ thống LuxStay áp dụng phương pháp tiếp cận Code-First với các cơ chế kỹ thuật trọng tâm sau:

- DbContext và DbSet<T>: Lớp ApplicationDbContext kế thừa DbContext đóng vai trò cầu nối giữa ứng dụng và cơ sở dữ liệu LuxStayDb, quản lý kết nối, bộ theo dõi thay đổi (Change Tracker) và ánh xạ từng lớp Entity thành một bảng qua thuộc tính DbSet<T>.
- Cấu hình lược đồ bằng Data Annotations kết hợp Fluent API: Data Annotations ([Key], [Required], [MaxLength], [Range]) được dùng cho các quy tắc xác thực cơ bản; trong khi Fluent API trong phương thức OnModelCreating cho phép cấu hình tinh vi khóa chính tổng hợp (HomestayAmenity), độ chính xác kiểu tiền tệ decimal(18,2), hành vi xóa khóa ngoại (DeleteBehavior.Restrict/Cascade) và chỉ mục duy nhất (HasIndex().IsUnique()).
- EF Core Migrations: Tự động sinh mã nguồn C# mô tả sự thay đổi lược đồ CSDL qua từng phiên bản (dotnet ef migrations add / database update), giúp đồng bộ cấu trúc bảng giữa các thành viên nhóm phát triển và môi trường triển khai một cách nhất quán.
- Tối ưu hóa truy vấn đọc và nạp dữ liệu liên quan: Sử dụng Eager Loading (.Include() / .ThenInclude()) để tránh bài toán N+1 Query khi lấy danh sách Homestay kèm Region và Amenities; kết hợp .AsNoTracking() cho các truy vấn chỉ đọc giúp giảm đáng kể chi phí bộ nhớ và thời gian xử lý của Change Tracker.


## 2.3. Hệ quản trị cơ sở dữ liệu Microsoft SQL Server

Microsoft SQL Server là hệ quản trị cơ sở dữ liệu quan hệ (RDBMS) cấp doanh nghiệp có độ tương thích tự nhiên cao nhất với hệ sinh thái .NET thông qua provider Microsoft.EntityFrameworkCore.SqlServer. Trong bài toán quản lý khách sạn và homestay, tính chính xác của dữ liệu đặt phòng và tài chính là yếu tố sống còn, do đó SQL Server được lựa chọn nhờ các đặc tính nền tảng:

- Đảm bảo nghiêm ngặt thuộc tính giao dịch ACID (Atomicity – Tính nguyên tử, Consistency – Tính nhất quán, Isolation – Tính cô lập, Durability – Tính bền vững): Khi tạo đơn đặt phòng kèm hóa đơn và cập nhật mã khuyến mãi, toàn bộ thao tác phải cùng thành công hoặc cùng hoàn tác (Rollback) nếu có lỗi.
- Hỗ trợ đa mức cô lập giao dịch (Transaction Isolation Levels): Đặc biệt mức Serializable hoặc khóa bi quan (UPDLOCK/HOLDLOCK) giúp ngăn chặn hoàn toàn hiện tượng Race Condition (hai khách hàng đặt cùng một phòng trong cùng một mili-giây).
- Hệ thống chỉ mục (Clustered & Non-Clustered Indexes) và tối ưu hóa truy vấn (Query Optimizer): Tăng tốc độ tìm kiếm phòng trống theo ngày (CheckInDate, CheckOutDate), lọc theo RegionId và khoảng giá ngay cả khi dữ liệu tăng lên hàng trăm nghìn bản ghi.
- Ràng buộc toàn vẹn ở mức CSDL: Primary Key, Foreign Key, Unique Constraint (Email, BookingCode, InvoiceNumber), Check Constraint (CheckOutDate > CheckInDate, Rating BETWEEN 1 AND 10).


## 2.4. Các mẫu thiết kế kiến trúc phần mềm áp dụng

Để tránh tình trạng mã nguồn truy vấn CSDL bị phân tán trực tiếp trong các Controller (gây khó bảo trì, khó tái sử dụng và không thể viết Unit Test độc lập), hệ thống LuxStay triển khai kết hợp ba mẫu thiết kế kinh điển trong kiến trúc doanh nghiệp: Generic Repository, Specialized Repository và Unit of Work.


**Bảng 3: Vai trò và lợi ích của các mẫu thiết kế kiến trúc áp dụng trong LuxStay**

| Mẫu thiết kế | Thành phần trong Core.Database | Vai trò cốt lõi | Lợi ích mang lại |
| --- | --- | --- | --- |
| Generic Repository | IRepository<T>, Repository<T> | Đóng gói các thao tác CRUD dùng chung (GetById, GetAll, Find, Add, Update, Remove) cho mọi thực thể. | Loại bỏ mã lặp lại (boilerplate), chuẩn hóa cách truy xuất dữ liệu. |
| Specialized Repository | IHomestayRepository, IRegionRepository, IBookingRepository | Kế thừa IRepository<T> và bổ sung các truy vấn đặc thù miền nghiệp vụ (tìm phòng trống, lọc tiện nghi, thống kê). | Tập trung hóa các truy vấn LINQ phức tạp tại một nơi dễ tối ưu. |
| Unit of Work | IUnitOfWork, UnitOfWork | Điều phối nhiều Repository dùng chung một thể hiện ApplicationDbContext và cung cấp SaveChangesAsync / Transaction. | Đảm bảo toàn vẹn giao dịch liên bảng (VD: Booking + Invoice + Promotion). |
| Dependency Injection | Program.cs (AddScoped) | Tiêm phụ thuộc thông qua Interface thay vì khởi tạo trực tiếp bằng từ khóa new. | Giảm sự phụ thuộc chặt (Loose Coupling), dễ dàng Mock khi kiểm thử đơn vị. |
| Layered Modular Architecture | Core.Database ↔ Services ↔ homestayweb | Phân tách tầng giao diện, tầng nghiệp vụ và tầng truy cập dữ liệu thành các module rõ ràng. | Dễ mở rộng thêm Web API cho ứng dụng di động mà vẫn tái sử dụng Core.Database. |


## 2.5. Công nghệ giao diện người dùng (Frontend) và Thiết kế Responsive

Đối với một nền tảng đặt phòng nghỉ dưỡng phân khúc trung và cao cấp như LuxStay, ấn tượng thị giác và sự mượt mà khi thao tác quyết định trực tiếp đến tỷ lệ đặt phòng. Giao diện của hệ thống được xây dựng trên bộ công nghệ chuẩn web hiện đại:

- HTML5 ngữ nghĩa (Semantic HTML5): Sử dụng chuẩn cấu trúc <nav>, <main>, <section>, <article>, <footer> giúp tối ưu hóa công cụ tìm kiếm (SEO) và khả năng tiếp cận.
- CSS3 & Hệ thống thiết kế Luxury Theme: Sử dụng biến CSS tùy biến, hiệu ứng chuyển cảnh mượt mà (CSS Transitions), bố cục Flexbox/Grid và hệ màu tương phản sang trọng gồm Đen than (#111827), Trắng ngà (#FFFFFF) và Vàng ánh kim (#d4af37).
- Bootstrap 5.3.0: Framework CSS đáp ứng (Responsive Mobile-First) với hệ lưới 12 cột (col-md-4 hiển thị 3 cột thẻ homestay trên desktop, tự động co giãn về 2 cột trên máy tính bảng và 1 cột trên điện thoại), tích hợp sẵn Navbar cố định, Carousel đánh giá khách hàng, Modal và Form Validation.
- Typography & Iconography: Kết hợp phông chữ có chân cổ điển Playfair Display cho tiêu đề thương hiệu với phông không chân hiện đại Inter cho nội dung đọc (hỗ trợ đầy đủ tiếng Việt) cùng bộ biểu tượng vector Font Awesome 6.
- JavaScript ES6 & Unobtrusive Validation: Xử lý trình chiếu ảnh nền Hero Banner tự động chuyển đổi, tính toán tạm tính tiền phòng tức thì khi người dùng thay đổi ngày nhận/trả trên giao diện và kiểm tra hợp lệ biểu mẫu phía trình duyệt trước khi gửi lên máy chủ.


## 2.6. Cơ sở lý thuyết về bảo mật ứng dụng Web

Hệ thống quản lý khách sạn và homestay lưu trữ nhiều dữ liệu nhạy cảm như thông tin cá nhân khách hàng (họ tên, email, số điện thoại, số CCCD), lịch sử lưu trú và dữ liệu doanh thu. Do đó, các nguyên tắc bảo mật theo chuẩn OWASP Top 10 được lồng ghép ngay từ giai đoạn thiết kế:

- Xác thực và Phân quyền theo vai trò (Authentication & RBAC): Sử dụng ASP.NET Core Cookie Authentication kết hợp thuộc tính [Authorize(Roles = "Admin,Staff")] để bảo vệ nghiêm ngặt các đường dẫn quản trị và thao tác nghiệp vụ nhạy cảm.
- Băm mật khẩu một chiều có muối (Salted Password Hashing): Tuyệt đối không lưu mật khẩu dạng văn bản thuần (plaintext); sử dụng thuật toán PBKDF2/HMAC-SHA256 (thông qua PasswordHasher<User> của ASP.NET Core) hoặc BCrypt với salt ngẫu nhiên cho từng tài khoản.
- Phòng chống SQL Injection: Toàn bộ truy vấn dữ liệu đi qua EF Core LINQ được tự động tham số hóa (Parameterized Queries), loại bỏ nguy cơ chèn mã SQL độc hại từ ô tìm kiếm hoặc tham số URL.
- Phòng chống Cross-Site Scripting (XSS): Razor View Engine tự động mã hóa mọi biểu thức @item.Name, @review.Comment trước khi xuất ra DOM HTML; hạn chế tối đa sử dụng @Html.Raw().
- Phòng chống Cross-Site Request Forgery (CSRF): Mọi biểu mẫu gửi dữ liệu (POST/PUT/DELETE) như đặt phòng, hủy phòng, cập nhật giá đều bắt buộc kèm mã Anti-Forgery Token (@Html.AntiForgeryToken() và thuộc tính [ValidateAntiForgeryToken]).
- Truyền tải an toàn HTTPS & HSTS: Kích hoạt app.UseHttpsRedirection() và app.UseHsts() trong môi trường vận hành để mã hóa toàn bộ lưu lượng giữa trình duyệt và máy chủ.


## 2.7. Môi trường phát triển và công cụ quản lý mã nguồn


**Bảng 4: Danh mục công cụ và môi trường kỹ thuật sử dụng trong dự án LuxStay**

| Hạng mục | Công cụ / Nền tảng | Phiên bản | Mục đích sử dụng trong dự án |
| --- | --- | --- | --- |
| IDE phát triển | Microsoft Visual Studio / VS Code | 2022 / Latest | Lập trình C#, Razor View, gỡ lỗi (Debug) và quản lý Solution homestayweb.sln |
| Nền tảng thực thi | .NET SDK & ASP.NET Core | 8.0 (LTS) | Biên dịch và chạy ứng dụng Web MVC và thư viện Core.Database |
| Thư viện ORM | Entity Framework Core & Design Tools | 8.0.0 | Ánh xạ thực thể, chạy Migrations và truy vấn LINQ tới SQL Server |
| Cơ sở dữ liệu | Microsoft SQL Server / LocalDB | 2019 / 2022 | Lưu trữ cơ sở dữ liệu quan hệ LuxStayDb |
| Quản trị CSDL | SQL Server Management Studio (SSMS) | 20.x | Kiểm tra lược đồ bảng, chỉ mục, viết và tối ưu câu lệnh T-SQL |
| Quản lý mã nguồn | Git & GitHub | Git 2.x | Lưu trữ phiên bản mã nguồn, phân nhánh phát triển và quản lý tài liệu báo cáo |
| Thiết kế & Kiểm thử | UML 2.5, xUnit, Postman / k6 | Mới nhất | Vẽ sơ đồ phân tích thiết kế, kiểm thử đơn vị và đo tải API |


# CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG


## 3.1. Phân tích yêu cầu chức năng

Dựa trên kết quả khảo sát hiện trạng ở Chương 1, hệ thống Quản lý Khách sạn và Homestay LuxStay phục vụ 4 nhóm tác nhân (Actors) với phạm vi chức năng phân quyền rõ ràng: Khách vãng lai (Guest), Khách hàng đã đăng ký (Customer), Lễ tân / Chủ cơ sở (Staff/Host) và Quản trị viên hệ thống (Admin). Bảng 3.1 tổng hợp đầy đủ 24 yêu cầu chức năng cốt lõi của hệ thống.


**Bảng 5: Danh mục yêu cầu chức năng hệ thống LuxStay (FR-01 đến FR-24)**

| Mã YC | Nhóm chức năng | Tác nhân | Mô tả chi tiết yêu cầu chức năng |
| --- | --- | --- | --- |
| FR-01 | Khám phá & Tìm kiếm | Khách vãng lai | Xem trang chủ với Hero Slider, danh sách 30+ Homestay/Khách sạn nổi bật theo 3 miền Bắc – Trung – Nam. |
| FR-02 | Khám phá & Tìm kiếm | Khách vãng lai | Tìm kiếm phòng trống theo ngày nhận – ngày trả, khu vực, số lượng khách và loại hình cơ sở. |
| FR-03 | Khám phá & Tìm kiếm | Khách vãng lai | Lọc nâng cao theo khoảng giá/đêm, điểm đánh giá sao và danh sách tiện nghi (hồ bơi vô cực, spa, bãi biển riêng, bếp riêng). |
| FR-04 | Khám phá & Tìm kiếm | Khách vãng lai | Xem chi tiết cơ sở lưu trú: mô tả, thư viện ảnh, danh sách hạng phòng, tiện nghi đi kèm và nhận xét thực tế. |
| FR-05 | Tài khoản & Xác thực | Khách vãng lai | Đăng ký tài khoản khách hàng mới (kiểm tra trùng Email, định dạng SĐT, độ mạnh mật khẩu). |
| FR-06 | Tài khoản & Xác thực | Tất cả | Đăng nhập, đăng xuất, đổi mật khẩu và cập nhật hồ sơ cá nhân (họ tên, số điện thoại, số CCCD). |
| FR-07 | Đặt phòng trực tuyến | Khách hàng | Chọn phòng/căn homestay, chọn ngày Check-in/Check-out, kiểm tra tình trạng trống tức thời và tạo đơn đặt phòng. |
| FR-08 | Đặt phòng trực tuyến | Khách hàng | Chọn dịch vụ bổ sung ngay khi đặt phòng (đưa đón sân bay, ăn sáng buffet, spa, trang trí tiệc). |
| FR-09 | Đặt phòng trực tuyến | Khách hàng | Nhập và kiểm tra tính hợp lệ của mã khuyến mãi (Voucher) để tự động khấu trừ vào tổng tiền. |
| FR-10 | Đặt phòng trực tuyến | Khách hàng | Xem lịch sử đặt phòng cá nhân, tra cứu mã đặt phòng (BookingCode) và hóa đơn điện tử chi tiết. |
| FR-11 | Đặt phòng trực tuyến | Khách hàng | Gửi yêu cầu hủy đặt phòng trước thời hạn theo chính sách hủy và theo dõi trạng thái hoàn tiền. |
| FR-12 | Đánh giá & Phản hồi | Khách hàng | Gửi đánh giá điểm (thang 1–10) và nhận xét chỉ sau khi đã hoàn tất lưu trú (CheckedOut/Completed). |
| FR-13 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Xem sơ đồ phòng trực quan (Room Rack) theo trạng thái: Sẵn sàng, Đã giữ chỗ, Đang ở, Đang dọn, Bảo trì. |
| FR-14 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Tiếp nhận, kiểm tra đặt cọc và phê duyệt đơn đặt phòng (chuyển từ Pending sang Confirmed). |
| FR-15 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Thực hiện thủ tục nhận phòng (Check-in): xác nhận CCCD, giao phòng, chuyển phòng sang Occupied. |
| FR-16 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Ghi nhận thêm dịch vụ phát sinh trong quá trình khách lưu trú (minibar, giặt ủi, thuê xe, phụ thu). |
| FR-17 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Thực hiện trả phòng (Check-out): chốt hóa đơn tổng hợp, xác nhận thanh toán và chuyển phòng sang Cleaning. |
| FR-18 | Vận hành Lễ tân | Lễ tân / Chủ cơ sở | Cập nhật trạng thái dọn phòng hoàn tất (Cleaning → Available) hoặc khóa phòng bảo trì (Maintenance). |
| FR-19 | Quản trị Danh mục | Quản trị viên | Thêm, sửa, ẩn/hiện thông tin Khu vực (Regions), Cơ sở lưu trú (Homestays) và Tiện nghi (Amenities). |
| FR-20 | Quản trị Danh mục | Quản trị viên | Quản lý Hạng phòng (RoomTypes), danh sách Số phòng (Rooms) và cấu hình giá cơ bản/cuối tuần. |
| FR-21 | Quản trị Danh mục | Quản trị viên | Quản lý danh mục Dịch vụ bổ sung (Services) và chương trình Khuyến mãi / Voucher (Promotions). |
| FR-22 | Quản trị Hệ thống | Quản trị viên | Quản lý tài khoản người dùng, khóa/mở khóa tài khoản và gán vai trò phân quyền (Admin/Staff/Customer). |
| FR-23 | Quản trị Nội dung | Quản trị viên | Kiểm duyệt bình luận/đánh giá vi phạm tiêu chuẩn cộng đồng và tính lại điểm trung bình cơ sở. |
| FR-24 | Báo cáo & Thống kê | Quản trị viên | Xem Dashboard tổng hợp doanh thu theo tháng/khu vực, tỷ lệ lấp đầy phòng (Occupancy) và xuất báo cáo. |


## 3.2. Phân tích yêu cầu phi chức năng

Bên cạnh các chức năng nghiệp vụ, chất lượng vận hành thực tế của hệ thống LuxStay được đo lường thông qua 10 yêu cầu phi chức năng (Non-Functional Requirements) định lượng trong Bảng 3.2.


**Bảng 6: Đặc tả yêu cầu phi chức năng (NFR-01 đến NFR-10)**

| Mã YC | Nhóm chất lượng | Tiêu chí kỹ thuật và ngưỡng định lượng mục tiêu |
| --- | --- | --- |
| NFR-01 | Hiệu năng phản hồi | Thời gian tải trang danh sách/tìm kiếm < 300ms với 95% yêu cầu ở mức tải 200 CCU; truy vấn đọc sử dụng AsNoTracking(). |
| NFR-02 | Tính nhất quán giao dịch | Đảm bảo 0% xảy ra trùng lịch đặt phòng (Overbooking) khi nhiều khách đặt đồng thời cùng một phòng nhờ mức cô lập Serializable. |
| NFR-03 | Bảo mật xác thực | Mật khẩu băm bằng PBKDF2-HMAC-SHA256 kèm salt; Cookie xác thực cấu hình HttpOnly, Secure, SameSite=Lax. |
| NFR-04 | Phòng chống tấn công Web | Chống SQL Injection (EF Core Parameterized Queries), XSS (Razor Auto-Encoding) và CSRF (ValidateAntiForgeryToken). |
| NFR-05 | Khả năng mở rộng | Kiến trúc tách biệt Core.Database và homestayweb; dễ dàng bổ sung dự án Web API hoặc Mobile App dùng chung tầng dữ liệu. |
| NFR-06 | Độ sẵn sàng & Khôi phục | Cơ sở dữ liệu SQL Server hỗ trợ sao lưu định kỳ hàng ngày; xử lý ngoại lệ toàn cục không làm lộ Stack Trace ra trình duyệt. |
| NFR-07 | Tính tương thích trình duyệt | Hiển thị chuẩn trên Chrome, Edge, Firefox, Safari mới nhất; tương thích tốt cả Desktop (≥1200px), Tablet và Mobile (≥360px). |
| NFR-08 | Khả năng bảo trì | Tuân thủ chuẩn mã nguồn C#/.NET 8, tách biệt Interface/Implementation qua DI, dễ dàng viết Unit Test tự động. |
| NFR-09 | Trải nghiệm người dùng | Ngôn ngữ tiếng Việt nhất quán, thông báo lỗi xác thực rõ ràng ngay cạnh trường nhập liệu, thời gian đặt phòng ≤ 3 bước. |
| NFR-10 | Ghi nhật ký vận hành | Ghi nhận log chuẩn hóa (ILogger) cho các thao tác tạo đơn, hủy đơn, thay đổi trạng thái phòng và ngoại lệ hệ thống. |


## 3.3. Mô hình hóa chức năng bằng sơ đồ Use Case

Sơ đồ Use Case tổng quát (Hình 3.1) mô tả bức tranh toàn cảnh tương tác giữa 4 tác nhân với 14 nhóm Use Case chính của hệ thống LuxStay. Tác nhân Khách hàng (Customer) kế thừa toàn bộ quyền xem và tìm kiếm của Khách vãng lai (Guest), đồng thời mở rộng các quyền tương tác giao dịch như đặt phòng, thanh toán, hủy đơn và đánh giá. Phía vận hành gồm Lễ tân/Chủ cơ sở xử lý nghiệp vụ hàng ngày và Quản trị viên điều hành danh mục, phân quyền và báo cáo toàn chuỗi.


![Hình 1: Sơ đồ Use Case tổng quát hệ thống Quản lý Khách sạn và Homestay LuxStay](diagrams/fig02_usecase_overview.png)

*Hình 1: Sơ đồ Use Case tổng quát hệ thống Quản lý Khách sạn và Homestay LuxStay*

Để làm rõ các ràng buộc phụ thuộc (<<include>>) và mở rộng tùy chọn (<<extend>>) trong phân hệ quan trọng nhất của hệ thống, Hình 3.2 trình bày sơ đồ Use Case phân rã cho phân hệ Đặt phòng, Lưu trú và Thanh toán. Theo đó, mọi thao tác Đặt phòng trực tuyến bắt buộc phải bao gồm bước Kiểm tra phòng trống và Tính tổng tiền (kèm thuế VAT), còn bước Áp dụng mã khuyến mãi là nhánh mở rộng tùy chọn khi khách hàng sở hữu Voucher.


![Hình 2: Sơ đồ Use Case chi tiết phân hệ Đặt phòng, Check-in/Check-out và Thanh toán](diagrams/fig03_usecase_booking.png)

*Hình 2: Sơ đồ Use Case chi tiết phân hệ Đặt phòng, Check-in/Check-out và Thanh toán*


### 3.3.1. Đặc tả chi tiết các Use Case trọng tâm

Dưới đây là đặc tả chi tiết cho 10 Use Case trọng yếu nhất, làm cơ sở trực tiếp để lập trình các Controller, Service và xây dựng kịch bản kiểm thử ở các chương sau.


**Bảng 7: Đặc tả Use Case UC-01 — Xem và Tìm kiếm Homestay / Phòng trống**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-01: Xem và Tìm kiếm Homestay / Phòng trống |
| Tác nhân chính | Khách vãng lai (Guest), Khách hàng (Customer) |
| Mô tả ngắn | Cho phép người dùng duyệt danh sách 30+ cơ sở lưu trú và tìm phòng còn trống theo khu vực, ngày nhận/trả và số khách. |
| Tiền điều kiện | Hệ thống đang hoạt động bình thường và cơ sở dữ liệu LuxStayDb có dữ liệu khu vực, homestay/phòng đang kích hoạt (IsActive = true). |
| Luồng sự kiện chính | 1. Người dùng truy cập trang chủ hoặc trang Tìm kiếm.<br>2. Người dùng chọn Khu vực (Miền Bắc / Miền Trung / Miền Nam), ngày Check-in, ngày Check-out và số khách.<br>3. Người dùng nhấn nút 'Tìm phòng'.<br>4. Hệ thống kiểm tra hợp lệ ngày (CheckOut > CheckIn ≥ ngày hiện tại).<br>5. Hệ thống truy vấn Homestay/Phòng thuộc khu vực có sức chứa phù hợp và không có đơn đặt phòng chồng lấn (trạng thái khác Cancelled/NoShow).<br>6. Hệ thống hiển thị danh sách kết quả phân trang dạng thẻ kèm giá/đêm, điểm đánh giá và số phòng trống. |
| Luồng rẽ nhánh / Ngoại lệ | 4a. Ngày trả nhỏ hơn hoặc bằng ngày nhận: Hệ thống báo lỗi 'Ngày trả phòng phải sau ngày nhận phòng'.<br>5a. Không có phòng trống phù hợp: Hệ thống hiển thị thông báo và gợi ý các cơ sở tương tự trong cùng khu vực. |
| Hậu điều kiện | Danh sách cơ sở phù hợp được hiển thị chính xác theo thời gian thực. |


**Bảng 8: Đặc tả Use Case UC-02 — Lọc theo Khu vực, Khoảng giá và Tiện nghi**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-02: Lọc theo Khu vực, Khoảng giá và Tiện nghi |
| Tác nhân chính | Khách vãng lai (Guest), Khách hàng (Customer) |
| Mô tả ngắn | Thu hẹp kết quả tìm kiếm bằng nhiều tiêu chí kết hợp và sắp xếp theo giá hoặc điểm đánh giá. |
| Tiền điều kiện | Người dùng đang ở màn hình danh sách Homestay/Khách sạn. |
| Luồng sự kiện chính | 1. Người dùng chọn một hoặc nhiều bộ lọc: Loại hình (Khách sạn/Homestay/Villa), Khoảng giá (MinPrice – MaxPrice), Tiện nghi (Hồ bơi vô cực, Spa, Bãi biển riêng, Bếp riêng), Điểm đánh giá tối thiểu.<br>2. Người dùng chọn tiêu chí sắp xếp (Giá tăng dần, Giá giảm dần, Đánh giá cao nhất).<br>3. Hệ thống xây dựng biểu thức truy vấn LINQ động kết hợp bảng Homestays và HomestayAmenities.<br>4. Hệ thống trả về danh sách lọc kèm tổng số kết quả tìm thấy. |
| Luồng rẽ nhánh / Ngoại lệ | 1a. Khoảng giá nhập MinPrice > MaxPrice: Hệ thống tự động cảnh báo hoặc hoán đổi hợp lệ. |
| Hậu điều kiện | Giao diện cập nhật danh sách kết quả khớp đồng thời tất cả tiêu chí đã chọn. |


**Bảng 9: Đặc tả Use Case UC-03 — Đăng ký và Đăng nhập tài khoản**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-03: Đăng ký và Đăng nhập tài khoản |
| Tác nhân chính | Khách vãng lai, Khách hàng, Lễ tân, Quản trị viên |
| Mô tả ngắn | Tạo tài khoản mới cho khách hàng và xác thực quyền truy cập theo vai trò (RBAC). |
| Tiền điều kiện | Người dùng chưa đăng nhập vào phiên làm việc hiện tại. |
| Luồng sự kiện chính | 1. Với Đăng ký: Người dùng nhập Họ tên, Email, SĐT, Mật khẩu và Xác nhận mật khẩu.<br>2. Hệ thống kiểm tra định dạng Email/SĐT, kiểm tra Email chưa tồn tại trong bảng Users.<br>3. Hệ thống băm mật khẩu (PBKDF2 + Salt), gán Role = 'Customer', lưu bản ghi mới vào LuxStayDb.<br>4. Với Đăng nhập: Người dùng nhập Email và Mật khẩu; hệ thống xác minh mã băm và kiểm tra IsActive = true.<br>5. Hệ thống phát hành Cookie xác thực chứa Claims (UserId, FullName, Email, Role) và điều hướng về trang tương ứng vai trò. |
| Luồng rẽ nhánh / Ngoại lệ | 2a. Email đã tồn tại: Thông báo 'Email này đã được đăng ký'.<br>4a. Sai mật khẩu hoặc tài khoản bị khóa: Thông báo lỗi chung tránh lộ thông tin tài khoản và ghi log cảnh báo. |
| Hậu điều kiện | Phiên đăng nhập an toàn được thiết lập; người dùng truy cập được các chức năng thuộc vai trò của mình. |


**Bảng 10: Đặc tả Use Case UC-04 — Đặt phòng trực tuyến và Chọn dịch vụ bổ sung**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-04: Đặt phòng trực tuyến và Chọn dịch vụ bổ sung |
| Tác nhân chính | Khách hàng (Customer) |
| Mô tả ngắn | Khách hàng thực hiện đặt phòng/căn homestay, chọn dịch vụ đi kèm, áp dụng voucher và xác nhận đơn. |
| Tiền điều kiện | Khách hàng đã đăng nhập; đã chọn cơ sở lưu trú, hạng phòng/phòng và khoảng ngày lưu trú hợp lệ. |
| Luồng sự kiện chính | 1. Khách hàng nhấn 'Đặt ngay' tại trang chi tiết Homestay/Phòng.<br>2. Hệ thống hiển thị biểu mẫu đặt phòng với thông tin phòng, ngày nhận – trả, số đêm và giá cơ bản.<br>3. Khách hàng chọn số lượng khách, chọn thêm dịch vụ bổ sung (đưa đón sân bay, ăn sáng, spa) và nhập mã Voucher (nếu có).<br>4. Hệ thống tính tổng tiền phòng + dịch vụ + thuế VAT (8% hoặc 10%) - giảm giá Voucher.<br>5. Khách hàng xác nhận đặt phòng (kèm CSRF Token).<br>6. Hệ thống mở Transaction mức Serializable, kiểm tra lại lần cuối không có booking trùng lịch, sinh mã BookingCode duy nhất (VD: LSX-261225-001), lưu bảng Bookings, BookingServices và Invoices, sau đó Commit. |
| Luồng rẽ nhánh / Ngoại lệ | 3a. Mã Voucher hết hạn hoặc hết lượt dùng: Báo lỗi và giữ nguyên tổng tiền gốc.<br>6a. Phát hiện trùng lịch do người khác vừa đặt trước đó: Rollback giao dịch và thông báo 'Rất tiếc, phòng vừa được đặt bởi khách hàng khác'. |
| Hậu điều kiện | Đơn đặt phòng mới được lưu ở trạng thái Pending cùng hóa đơn tạm tính và lịch phòng được giữ chỗ. |


**Bảng 11: Đặc tả Use Case UC-05 — Thanh toán và Xem hóa đơn điện tử**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-05: Thanh toán và Xem hóa đơn điện tử |
| Tác nhân chính | Khách hàng (Customer), Lễ tân (Staff) |
| Mô tả ngắn | Xác nhận thanh toán tiền đặt cọc hoặc toàn bộ hóa đơn và hiển thị/in hóa đơn chi tiết. |
| Tiền điều kiện | Đơn đặt phòng và bản ghi Invoice tương ứng đã tồn tại trong hệ thống. |
| Luồng sự kiện chính | 1. Khách hàng chọn phương thức thanh toán (Chuyển khoản QR / Thanh toán tại quầy / Cổng thanh toán mô phỏng).<br>2. Hệ thống ghi nhận mã giao dịch, số tiền đã thanh toán và thời điểm thanh toán vào bảng Invoices.<br>3. Nếu thanh toán đủ cọc (≥30%) hoặc 100%, hệ thống cập nhật trạng thái hóa đơn (DepositPaid / Paid) và chuyển Booking sang Confirmed.<br>4. Hiển thị hóa đơn điện tử gồm đầy đủ khoản mục tiền phòng, dịch vụ, giảm giá, VAT và nút in PDF. |
| Luồng rẽ nhánh / Ngoại lệ | 2a. Giao dịch thất bại hoặc quá thời gian giữ chỗ (15 phút): Giữ nguyên trạng thái Unpaid để khách thử lại. |
| Hậu điều kiện | Thông tin thanh toán được ghi nhận chính xác, đồng bộ với báo cáo doanh thu. |


**Bảng 12: Đặc tả Use Case UC-06 — Quản lý lịch sử đặt phòng và Hủy đặt phòng**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-06: Quản lý lịch sử đặt phòng và Hủy đặt phòng |
| Tác nhân chính | Khách hàng (Customer) |
| Mô tả ngắn | Cho phép khách hàng theo dõi tất cả đơn đã đặt và hủy đơn theo quy định thời hạn. |
| Tiền điều kiện | Khách hàng đã đăng nhập và có ít nhất một đơn đặt phòng thuộc UserId của mình. |
| Luồng sự kiện chính | 1. Khách hàng mở mục 'Đơn đặt phòng của tôi'.<br>2. Hệ thống truy vấn danh sách Booking của UserId hiện tại, sắp xếp mới nhất trước.<br>3. Khách hàng chọn một đơn ở trạng thái Pending hoặc Confirmed và nhấn 'Hủy phòng', nhập lý do hủy.<br>4. Hệ thống kiểm tra khoảng cách tới ngày Check-in (hủy trước ≥48 giờ: miễn phí; dưới 48 giờ: áp dụng phí hủy theo chính sách).<br>5. Hệ thống cập nhật Booking.Status = Cancelled, giải phóng lịch phòng và ghi nhận trạng thái hoàn cọc (nếu có). |
| Luồng rẽ nhánh / Ngoại lệ | 3a. Đơn đã CheckedIn hoặc CheckedOut: Hệ thống vô hiệu hóa nút hủy và thông báo không thể hủy. |
| Hậu điều kiện | Đơn chuyển sang Cancelled, phòng lập tức khả dụng trở lại cho khách hàng khác. |


**Bảng 13: Đặc tả Use Case UC-07 — Gửi đánh giá và Xếp hạng cơ sở lưu trú**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-07: Gửi đánh giá và Xếp hạng cơ sở lưu trú |
| Tác nhân chính | Khách hàng (Customer) |
| Mô tả ngắn | Thu thập đánh giá xác thực từ khách đã trải nghiệm để cập nhật điểm uy tín của Homestay/Khách sạn. |
| Tiền điều kiện | Khách hàng có đơn đặt phòng đã hoàn tất (CheckedOut/Completed) và chưa gửi đánh giá cho đơn đó. |
| Luồng sự kiện chính | 1. Khách hàng truy cập chi tiết đơn đã hoàn tất và chọn 'Viết đánh giá'.<br>2. Chọn điểm đánh giá từ 1 đến 10 sao và nhập nội dung nhận xét.<br>3. Hệ thống kiểm tra chống spam/trùng lặp (mỗi BookingId tối đa 1 Review).<br>4. Lưu bản ghi vào bảng Reviews và tính toán cập nhật lại Homestay.RatingAvg và Homestay.ReviewsCount trong cùng giao dịch. |
| Luồng rẽ nhánh / Ngoại lệ | 3a. Đơn chưa hoàn tất lưu trú: Từ chối gửi đánh giá nhằm đảm bảo tính chân thực 100%. |
| Hậu điều kiện | Đánh giá mới hiển thị công khai và điểm trung bình cơ sở được cập nhật tức thì. |


**Bảng 14: Đặc tả Use Case UC-08 — Xác nhận đơn, Check-in và Check-out tại quầy**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-08: Xác nhận đơn, Check-in và Check-out tại quầy |
| Tác nhân chính | Lễ tân / Chủ cơ sở (Staff/Host) |
| Mô tả ngắn | Điều phối toàn bộ vòng đời đón khách, ghi nhận dịch vụ bổ sung và trả phòng tại quầy lễ tân. |
| Tiền điều kiện | Nhân viên đăng nhập bằng tài khoản có vai trò Staff hoặc Admin. |
| Luồng sự kiện chính | 1. Lễ tân mở danh sách đơn đến hôm nay hoặc sơ đồ phòng (Room Rack).<br>2. Khi khách đến: đối chiếu mã BookingCode và CCCD, nhấn 'Check-in'. Hệ thống cập nhật Booking.Status = CheckedIn, ActualCheckInTime = DateTime.Now và Room.Status = Occupied.<br>3. Trong thời gian ở: nếu khách dùng thêm dịch vụ (Spa, Minibar, Đưa đón), lễ tân thêm vào BookingServices.<br>4. Khi khách trả phòng: lễ tân nhấn 'Check-out'. Hệ thống tự động cộng dồn tiền phòng + dịch vụ phát sinh + phụ thu trả muộn (nếu có) - cọc đã trả.<br>5. Xác nhận thu đủ tiền, cập nhật Invoice.PaidStatus = Paid, Booking.Status = CheckedOut và tự động chuyển Room.Status = Cleaning. |
| Luồng rẽ nhánh / Ngoại lệ | 2a. Phòng được gán chưa dọn xong (Cleaning): Hệ thống cho phép lễ tân đổi sang phòng trống cùng hạng (Room Reassignment). |
| Hậu điều kiện | Vòng đời lưu trú khép kín, doanh thu ghi nhận vào hệ thống và bộ phận buồng phòng nhận thông báo dọn phòng. |


**Bảng 15: Đặc tả Use Case UC-11 — Quản lý Homestay, Hạng phòng, Phòng và Tiện nghi**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-11: Quản lý Homestay, Hạng phòng, Phòng và Tiện nghi |
| Tác nhân chính | Quản trị viên (Admin), Chủ cơ sở (Host) |
| Mô tả ngắn | Quản trị toàn diện dữ liệu danh mục cơ sở lưu trú, hạng phòng, số phòng và tiện ích đi kèm. |
| Tiền điều kiện | Người dùng đã đăng nhập với quyền Admin hoặc Host. |
| Luồng sự kiện chính | 1. Quản trị viên vào phân hệ Quản lý cơ sở lưu trú.<br>2. Thực hiện Thêm mới / Chỉnh sửa thông tin Homestay (Tên, Khu vực, Địa chỉ, Mô tả, Ảnh đại diện, Giá cơ bản) và tích chọn các Tiện nghi (bảng HomestayAmenities).<br>3. Khai báo các Hạng phòng (RoomTypes: Deluxe, Suite, Villa nguyên căn) và danh sách Số phòng cụ thể (Rooms: P101, P102, V01...).<br>4. Nhấn Lưu; hệ thống kiểm tra ràng buộc dữ liệu và cập nhật vào LuxStayDb. |
| Luồng rẽ nhánh / Ngoại lệ | 2a. Xóa cơ sở đang có đơn đặt phòng tương lai: Hệ thống không cho xóa cứng (Hard Delete) mà chuyển sang ẩn tạm thời (Soft Delete: IsActive = false) để bảo toàn lịch sử kế toán. |
| Hậu điều kiện | Dữ liệu danh mục đồng bộ ngay lập tức lên cổng đặt phòng khách hàng. |


**Bảng 16: Đặc tả Use Case UC-14 — Thống kê doanh thu và Báo cáo công suất phòng**

| Thuộc tính | Nội dung đặc tả |
| --- | --- |
| Mã & Tên Use Case | UC-14: Thống kê doanh thu và Báo cáo công suất phòng |
| Tác nhân chính | Quản trị viên (Admin) |
| Mô tả ngắn | Tổng hợp chỉ số KPI kinh doanh (Doanh thu, Công suất phòng, Top cơ sở, Phân bổ theo vùng miền) theo thời gian. |
| Tiền điều kiện | Quản trị viên đã đăng nhập vào trang Admin Dashboard. |
| Luồng sự kiện chính | 1. Quản trị viên chọn kỳ báo cáo (Theo tháng, quý, năm hoặc khoảng ngày tùy chọn) và bộ lọc Khu vực.<br>2. Hệ thống tổng hợp dữ liệu từ bảng Invoices (PaidStatus = Paid) và Bookings (CheckedIn/CheckedOut).<br>3. Tính toán các chỉ số: Tổng doanh thu, Số đơn thành công, Tỷ lệ hủy phòng, Công suất phòng (Occupancy Rate = Tổng đêm đã bán / Tổng đêm khả dụng × 100%) và RevPAR.<br>4. Hiển thị biểu đồ trực quan và bảng xếp hạng Top Homestay doanh thu cao nhất. |
| Luồng rẽ nhánh / Ngoại lệ | 2a. Kỳ báo cáo không có giao dịch: Hiển thị giá trị 0 và thông báo 'Chưa có dữ liệu phát sinh trong khoảng thời gian đã chọn'. |
| Hậu điều kiện | Ban quản lý có số liệu chính xác phục vụ điều chỉnh giá và chiến dịch khuyến mãi. |


## 3.4. Mô hình hóa quy trình nghiệp vụ và hành vi hệ thống

Để mô tả rõ luồng phối hợp giữa các bên liên quan và trình tự trao đổi thông điệp giữa các thành phần phần mềm, hệ thống được mô hình hóa bằng Sơ đồ hoạt động (Activity Diagram), Sơ đồ tuần tự (Sequence Diagram) và Sơ đồ chuyển đổi trạng thái (State Machine Diagram).


### 3.4.1. Sơ đồ hoạt động quy trình Đặt phòng – Check-in – Check-out

Hình 3.3 chia thành 3 làn bơi (Swimlanes) đại diện cho Khách hàng, Hệ thống LuxStay và Lễ tân/Quản lý. Quy trình nhấn mạnh điểm kiểm soát phòng trống trước khi cho phép nhập thông tin đặt phòng, cơ chế giữ lịch tự động và bước chuyển phòng sang trạng thái dọn dẹp (Cleaning) ngay sau khi trả phòng.


![Hình 3: Sơ đồ hoạt động quy trình Đặt phòng, Check-in và Check-out trên hệ thống LuxStay](diagrams/fig04_activity_booking.png)

*Hình 3: Sơ đồ hoạt động quy trình Đặt phòng, Check-in và Check-out trên hệ thống LuxStay*


### 3.4.2. Sơ đồ tuần tự nghiệp vụ Đặt phòng và Tìm kiếm phòng

Hình 3.4 mô tả chi tiết cơ chế phối hợp giữa BookingController, BookingService, IUnitOfWork và SQL Server trong nghiệp vụ tạo đơn đặt phòng. Điểm cốt lõi là việc bao bọc toàn bộ bước kiểm tra trùng lịch và ghi dữ liệu vào bên trong một giao dịch mức cô lập Serializable (BeginTransactionAsync) nhằm đảm bảo an toàn tuyệt đối trước các yêu cầu đồng thời (Concurrency Control).


![Hình 4: Sơ đồ tuần tự nghiệp vụ Đặt phòng và kiểm soát chống trùng lịch (Overbooking)](diagrams/fig05_sequence_booking.png)

*Hình 4: Sơ đồ tuần tự nghiệp vụ Đặt phòng và kiểm soát chống trùng lịch (Overbooking)*

Trong khi đó, Hình 3.5 thể hiện luồng xử lý tìm kiếm và lọc danh sách Homestay/Phòng trống. Nhờ áp dụng AsNoTracking() kết hợp Eager Loading và phân trang tại tầng cơ sở dữ liệu (Skip/Take), tải bộ nhớ máy chủ giảm thiểu đáng kể trong các đợt truy cập cao điểm.


![Hình 5: Sơ đồ tuần tự nghiệp vụ Tìm kiếm và Lọc Homestay / Phòng trống](diagrams/fig06_sequence_search.png)

*Hình 5: Sơ đồ tuần tự nghiệp vụ Tìm kiếm và Lọc Homestay / Phòng trống*


### 3.4.3. Sơ đồ chuyển đổi trạng thái Đơn đặt phòng và Phòng

Một hệ thống quản lý khách sạn chuẩn mực đòi hỏi quản lý chặt chẽ hai máy trạng thái song song: trạng thái của Đơn đặt phòng (BookingStatus) và trạng thái vật lý của Phòng/Căn Homestay (RoomStatus). Hình 3.6 quy định các bước chuyển trạng thái hợp lệ nhằm ngăn ngừa lỗi nghiệp vụ (chẳng hạn không cho phép Check-out một đơn đang ở trạng thái Pending hoặc giao một phòng đang ở trạng thái Maintenance cho khách).


![Hình 6: Sơ đồ trạng thái vòng đời Đơn đặt phòng (BookingStatus) và Tình trạng phòng (RoomStatus)](diagrams/fig09_state_booking.png)

*Hình 6: Sơ đồ trạng thái vòng đời Đơn đặt phòng (BookingStatus) và Tình trạng phòng (RoomStatus)*


## 3.5. Thiết kế kiến trúc tổng thể hệ thống

Hệ thống LuxStay được tổ chức theo kiến trúc phân tầng dạng module (Modular Layered Architecture) như minh họa ở sơ đồ kiến trúc bên dưới, ánh xạ trực tiếp vào giải pháp homestayweb.sln. Các tầng giao tiếp với nhau thông qua giao diện trừu tượng (Interfaces) được quản lý bởi Dependency Injection Container của ASP.NET Core 8.0:

- Tầng trình bày (Client & homestayweb MVC): Chịu trách nhiệm giao tiếp HTTP, định tuyến, xác thực người dùng, kiểm tra dữ liệu đầu vào (ModelState) và kết xuất giao diện Razor View chuẩn Responsive.
- Tầng nghiệp vụ (Business Logic / Service Layer): Đóng gói toàn bộ quy tắc kinh doanh phức tạp gồm BookingService (kiểm tra trùng lịch, chuyển trạng thái), PricingService (tính giá theo đêm, phụ thu cuối tuần, giảm giá voucher, thuế VAT), HomestayService và ReportService.
- Tầng truy cập dữ liệu (Core.Database): Đóng gói ApplicationDbContext, 12 lớp thực thể Entity, cấu hình Fluent API, Generic Repository, các Specialized Repository và UnitOfWork quản lý giao dịch.
- Tầng lưu trữ (Microsoft SQL Server — LuxStayDb): Đảm bảo lưu trữ bền vững, toàn vẹn tham chiếu khóa ngoại và tối ưu tốc độ truy xuất bằng chỉ mục.


![Hình 7: Sơ đồ kiến trúc phân tầng tổng thể hệ thống Quản lý Khách sạn và Homestay LuxStay](diagrams/fig01_system_architecture.png)

*Hình 7: Sơ đồ kiến trúc phân tầng tổng thể hệ thống Quản lý Khách sạn và Homestay LuxStay*


## 3.6. Thiết kế cơ sở dữ liệu LuxStayDb

Cơ sở dữ liệu LuxStayDb được thiết kế gồm 7 thực thể nền tảng quản lý danh mục và tương tác (Regions, Homestays, Amenities, HomestayAmenities, Users, Bookings, Reviews), đồng thời mở rộng thêm 6 thực thể chuyên sâu cho quản lý Khách sạn & Homestay chuyên nghiệp (RoomTypes, Rooms, Services, BookingServices, Invoices, Promotions), tạo thành mô hình dữ liệu hoàn chỉnh gồm 13 bảng quan hệ đạt dạng chuẩn 3NF (Third Normal Form).


![Hình 8: Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu LuxStayDb](diagrams/fig07_erd.png)

*Hình 8: Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu LuxStayDb*


### 3.6.1. Nguyên tắc chuẩn hóa và các mối quan hệ chính

- Quan hệ 1 – N giữa Regions và Homestays: Mỗi khu vực (Miền Bắc, Miền Trung, Miền Nam hoặc tỉnh/thành) chứa nhiều cơ sở lưu trú; mỗi cơ sở thuộc đúng một khu vực chính.
- Quan hệ N – M giữa Homestays và Amenities: Được chuẩn hóa thông qua bảng trung gian HomestayAmenities với khóa chính tổng hợp (HomestayId, AmenityId), cho phép mỗi cơ sở sở hữu linh hoạt nhiều tiện nghi.
- Quan hệ phân cấp 1 – N giữa Homestays → RoomTypes → Rooms: Cho phép hệ thống quản lý thống nhất cả mô hình Homestay nguyên căn (1 RoomType – 1 hoặc vài căn Villa) lẫn Khách sạn nhiều tầng (nhiều Hạng phòng Standard/Deluxe/Suite, mỗi hạng có nhiều Số phòng P101, P102...).
- Quan hệ 1 – N giữa Users, Rooms với Bookings và 1 – 1 giữa Bookings với Invoices: Mỗi đơn đặt phòng gắn chặt với một khách hàng, một phòng cụ thể, có thể áp dụng tối đa một mã khuyến mãi (Promotions, quan hệ 0..1) và sinh ra đúng một hóa đơn thanh toán (Invoices).
- Quan hệ N – M giữa Bookings và Services qua BookingServices: Lưu lại đơn giá tại thời điểm sử dụng (UnitPrice snapshot) nhằm đảm bảo việc điều chỉnh bảng giá dịch vụ sau này không làm sai lệch hóa đơn lịch sử.


### 3.6.2. Đặc tả chi tiết cấu trúc các bảng dữ liệu


**Bảng 17: Đặc tả bảng Regions (Khu vực địa lý)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh duy nhất của khu vực |
| Name | NVARCHAR(100) | NOT NULL, UNIQUE | Tên khu vực (VD: Miền Bắc, Miền Trung, Miền Nam) |
| Slug | NVARCHAR(120) | NOT NULL, UNIQUE | Chuỗi đường dẫn thân thiện SEO (VD: mien-bac) |
| Description | NVARCHAR(500) | NULL | Mô tả khái quát đặc trưng du lịch khu vực |
| ImageUrl | NVARCHAR(500) | NULL | Đường dẫn ảnh đại diện khu vực |
| DisplayOrder | INT | NOT NULL, DEFAULT 0 | Thứ tự ưu tiên hiển thị trên menu và trang chủ |


**Bảng 18: Đặc tả bảng Homestays (Cơ sở Khách sạn & Homestay)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh cơ sở lưu trú |
| RegionId | INT | FK → Regions(Id), NOT NULL | Khóa ngoại liên kết khu vực địa lý |
| HostUserId | INT | FK → Users(Id), NULL | Khóa ngoại trỏ tới tài khoản chủ cơ sở/quản lý |
| Name | NVARCHAR(200) | NOT NULL | Tên cơ sở (VD: Mây Homestay – Sapa, Sunset – Phú Quốc) |
| PropertyType | NVARCHAR(30) | NOT NULL, DEFAULT 'Homestay' | Loại hình: Homestay, Hotel, Villa, Resort |
| Address | NVARCHAR(300) | NOT NULL | Địa chỉ chi tiết của cơ sở lưu trú |
| Description | NVARCHAR(MAX) | NULL | Mô tả chi tiết kiến trúc, cảnh quan, trải nghiệm |
| BasePrice | DECIMAL(18,2) | NOT NULL, CHECK > 0 | Giá niêm yết tham khảo mỗi đêm (VNĐ) |
| ImageUrl | NVARCHAR(500) | NULL | URL ảnh đại diện hiển thị trên thẻ Luxury Card |
| RatingAvg | DECIMAL(3,1) | NOT NULL, DEFAULT 0 | Điểm đánh giá trung bình (thang 0.0 – 10.0) |
| ReviewsCount | INT | NOT NULL, DEFAULT 0 | Tổng số lượt đánh giá đã được xác thực |
| IsActive | BIT | NOT NULL, DEFAULT 1 | Trạng thái hoạt động (Soft Delete khi = 0) |
| CreatedAt | DATETIME2 | NOT NULL, DEFAULT GETUTCDATE() | Thời điểm tạo bản ghi trên hệ thống |


**Bảng 19: Đặc tả bảng RoomTypes (Hạng phòng / Loại căn)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã hạng phòng |
| HomestayId | INT | FK → Homestays(Id), NOT NULL | Thuộc cơ sở lưu trú nào |
| TypeName | NVARCHAR(120) | NOT NULL | Tên hạng phòng (Standard, Deluxe View Biển, Villa 3PN) |
| MaxGuests | INT | NOT NULL, CHECK > 0 | Số khách tiêu chuẩn tối đa |
| AreaSqm | DECIMAL(6,1) | NULL | Diện tích phòng tính theo mét vuông (m²) |
| PricePerNight | DECIMAL(18,2) | NOT NULL, CHECK > 0 | Giá phòng ngày thường (VNĐ/đêm) |
| WeekendPrice | DECIMAL(18,2) | NULL | Giá áp dụng thứ Sáu, thứ Bảy và ngày lễ |
| BedConfig | NVARCHAR(100) | NULL | Cấu hình giường (VD: 1 giường King + 1 Sofa Bed) |
| Description | NVARCHAR(1000) | NULL | Mô tả chi tiết nội thất và hướng nhìn |


**Bảng 20: Đặc tả bảng Rooms (Danh sách phòng vật lý)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã phòng vật lý |
| RoomTypeId | INT | FK → RoomTypes(Id), NOT NULL | Thuộc hạng phòng nào |
| RoomNumber | NVARCHAR(30) | NOT NULL | Số hiệu phòng/căn (VD: P101, P205, Villa-01) |
| Floor | INT | NOT NULL, DEFAULT 1 | Tầng hoặc khu vực phân khu |
| Status | NVARCHAR(25) | NOT NULL, DEFAULT 'Available' | Available \| Reserved \| Occupied \| Cleaning \| Maintenance |
| Notes | NVARCHAR(500) | NULL | Ghi chú tình trạng thiết bị hoặc dọn phòng |


**Bảng 21: Đặc tả bảng Amenities và HomestayAmenities (Tiện nghi)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Amenities.Id | INT | PK, IDENTITY(1,1) | Mã tiện nghi (Hồ bơi vô cực, Spa, Nhà hàng, Bãi biển riêng) |
| Amenities.Name | NVARCHAR(100) | NOT NULL, UNIQUE | Tên tiện nghi hiển thị cho khách hàng |
| Amenities.IconClass | NVARCHAR(80) | NULL | Lớp biểu tượng Font Awesome 6 (VD: fas fa-swimmer) |
| Amenities.Category | NVARCHAR(50) | NULL | Nhóm tiện nghi (Thư giãn, Ẩm thực, Tiện ích chung) |
| HomestayAmenities.HomestayId | INT | PK, FK → Homestays(Id) | Khóa chính kép phần 1 liên kết cơ sở lưu trú |
| HomestayAmenities.AmenityId | INT | PK, FK → Amenities(Id) | Khóa chính kép phần 2 liên kết tiện nghi |
| HomestayAmenities.IsHighlight | BIT | NOT NULL, DEFAULT 0 | Đánh dấu tiện nghi nổi bật ưu tiên hiển thị trên thẻ |


**Bảng 22: Đặc tả bảng Users (Người dùng và Phân quyền)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh người dùng |
| FullName | NVARCHAR(150) | NOT NULL | Họ và tên đầy đủ |
| Email | NVARCHAR(150) | NOT NULL, UNIQUE | Địa chỉ email đăng nhập và nhận xác nhận đặt phòng |
| PasswordHash | NVARCHAR(500) | NOT NULL | Chuỗi băm mật khẩu an toàn (PBKDF2/BCrypt) |
| PhoneNumber | NVARCHAR(20) | NULL | Số điện thoại liên hệ xác nhận Check-in |
| IdentityCard | NVARCHAR(20) | NULL | Số CCCD/Hộ chiếu phục vụ khai báo lưu trú |
| Role | NVARCHAR(20) | NOT NULL, DEFAULT 'Customer' | Vai trò phân quyền: Admin \| Staff \| Host \| Customer |
| IsActive | BIT | NOT NULL, DEFAULT 1 | Trạng thái kích hoạt tài khoản |
| CreatedAt | DATETIME2 | NOT NULL, DEFAULT GETUTCDATE() | Ngày đăng ký tài khoản |


**Bảng 23: Đặc tả bảng Bookings (Đơn đặt phòng)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã khóa chính đơn đặt phòng |
| BookingCode | NVARCHAR(30) | NOT NULL, UNIQUE | Mã đơn hiển thị cho khách (VD: LSX-261225-001) |
| UserId | INT | FK → Users(Id), NOT NULL | Khách hàng thực hiện đặt phòng |
| HomestayId | INT | FK → Homestays(Id), NOT NULL | Cơ sở lưu trú được đặt |
| RoomId | INT | FK → Rooms(Id), NOT NULL | Phòng/căn cụ thể được gán cho đơn đặt |
| PromotionId | INT | FK → Promotions(Id), NULL | Mã khuyến mãi áp dụng (nếu có) |
| CheckInDate | DATE | NOT NULL | Ngày nhận phòng dự kiến |
| CheckOutDate | DATE | NOT NULL, CHECK > CheckInDate | Ngày trả phòng dự kiến |
| ActualCheckIn | DATETIME2 | NULL | Thời điểm lễ tân bấm Check-in thực tế |
| ActualCheckOut | DATETIME2 | NULL | Thời điểm lễ tân bấm Check-out thực tế |
| GuestCount | INT | NOT NULL, CHECK > 0 | Số lượng khách lưu trú |
| TotalAmount | DECIMAL(18,2) | NOT NULL | Tổng giá trị dự kiến/chốt cuối cùng (VNĐ) |
| Status | NVARCHAR(25) | NOT NULL, DEFAULT 'Pending' | Pending \| Confirmed \| CheckedIn \| CheckedOut \| Completed \| Cancelled \| NoShow |
| SpecialRequests | NVARCHAR(500) | NULL | Ghi chú yêu cầu đặc biệt (nhận sớm, giường phụ, dị ứng) |
| CreatedAt | DATETIME2 | NOT NULL, DEFAULT GETUTCDATE() | Thời điểm tạo đơn |


**Bảng 24: Đặc tả bảng Services và BookingServices (Dịch vụ bổ sung)**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Services.Id | INT | PK, IDENTITY(1,1) | Mã dịch vụ bổ sung |
| Services.ServiceName | NVARCHAR(150) | NOT NULL | Tên dịch vụ (Đưa đón sân bay, Spa, Ăn sáng, BBQ) |
| Services.Unit | NVARCHAR(30) | NOT NULL | Đơn vị tính (Lần, Người, Giờ, Chai) |
| Services.Price | DECIMAL(18,2) | NOT NULL, CHECK >= 0 | Đơn giá niêm yết hiện hành |
| BookingServices.Id | INT | PK, IDENTITY(1,1) | Mã chi tiết sử dụng dịch vụ |
| BookingServices.BookingId | INT | FK → Bookings(Id), NOT NULL | Liên kết đơn đặt phòng sử dụng dịch vụ |
| BookingServices.ServiceId | INT | FK → Services(Id), NOT NULL | Liên kết danh mục dịch vụ |
| BookingServices.Quantity | INT | NOT NULL, CHECK > 0 | Số lượng sử dụng |
| BookingServices.UnitPrice | DECIMAL(18,2) | NOT NULL | Đơn giá lưu vết tại thời điểm ghi nhận |
| BookingServices.SubTotal | DECIMAL(18,2) | NOT NULL | Thành tiền (= Quantity × UnitPrice) |


**Bảng 25: Đặc tả bảng Invoices, Reviews và Promotions**

| Tên cột | Kiểu dữ liệu | Ràng buộc | Mô tả ý nghĩa |
| --- | --- | --- | --- |
| Invoices.Id / BookingId | INT | PK / UQ FK → Bookings(Id) | Mỗi đơn đặt phòng ánh xạ 1–1 với một hóa đơn |
| Invoices.InvoiceNumber | NVARCHAR(35) | NOT NULL, UNIQUE | Số hiệu hóa đơn điện tử (VD: INV-2026-000125) |
| Invoices.RoomCharge / ServiceCharge | DECIMAL(18,2) | NOT NULL | Tổng tiền phòng và tổng tiền dịch vụ phát sinh |
| Invoices.DiscountAmount / TaxVAT | DECIMAL(18,2) | NOT NULL | Số tiền giảm giá từ Voucher và thuế giá trị gia tăng |
| Invoices.FinalAmount / PaidStatus | DECIMAL / NVARCHAR | NOT NULL | Số tiền thực thu và trạng thái (Unpaid/DepositPaid/Paid/Refunded) |
| Reviews.Id / HomestayId / UserId | INT | PK / FKs | Đánh giá của khách hàng gắn với BookingId duy nhất |
| Reviews.Rating / Comment | INT / NVARCHAR(1000) | CHECK 1..10 | Điểm số 1–10 và nội dung nhận xét |
| Promotions.Code / DiscountPct | NVARCHAR(30) / DECIMAL | UNIQUE / 0..100 | Mã voucher (VD: LUXSTAY15), tỷ lệ giảm và thời hạn hiệu lực |


### 3.6.3. Chiến lược đánh chỉ mục (Indexing Strategy)

Để đảm bảo tốc độ tìm kiếm phòng trống và tổng hợp báo cáo ổn định khi bảng Bookings và Invoices tăng trưởng qua nhiều năm vận hành, hệ thống thiết lập 4 chỉ mục Non-Clustered trọng yếu:

- IX_Homestays_Region_Price_Active trên Homestays(RegionId, IsActive, BasePrice) INCLUDE (Name, RatingAvg, ReviewsCount, ImageUrl): Tăng tốc tối đa truy vấn lọc trang chủ và trang tìm kiếm.
- IX_Bookings_Room_DateRange trên Bookings(RoomId, Status, CheckInDate, CheckOutDate): Tăng tốc kiểm tra trùng lịch đặt phòng (overlap check) trong giao dịch Serializable, giảm thời gian giữ khóa xuống mức mili-giây.
- IX_Bookings_User_CreatedAt trên Bookings(UserId, CreatedAt DESC): Tăng tốc hiển thị lịch sử đặt phòng cá nhân của khách hàng.
- IX_Invoices_PaidStatus_IssuedAt trên Invoices(PaidStatus, IssuedAt) INCLUDE (FinalAmount, RoomCharge, ServiceCharge): Phục vụ báo cáo doanh thu Dashboard không cần quét toàn bảng (Table Scan).


## 3.7. Thiết kế lớp và Thiết kế giao diện người dùng (UI/UX)


### 3.7.1. Sơ đồ lớp tầng truy cập dữ liệu (Core.Database)

Hình 3.9 thể hiện cấu trúc kế thừa và quan hệ sở hữu giữa các Interface và lớp triển khai trong dự án Core.Database. Thông qua việc lập trình theo giao diện (Program to Interfaces), các Controller trong homestayweb chỉ phụ thuộc vào IUnitOfWork và các Service Interface, hoàn toàn tách biệt khỏi chi tiết triển khai cụ thể của Entity Framework Core.


![Hình 9: Sơ đồ lớp (Class Diagram) tầng Core.Database áp dụng Repository và Unit of Work](diagrams/fig08_class_diagram.png)

*Hình 9: Sơ đồ lớp (Class Diagram) tầng Core.Database áp dụng Repository và Unit of Work*


### 3.7.2. Quy chuẩn thiết kế và Bộ khung giao diện chức năng (UI/UX Mockups)

Giao diện hệ thống LuxStay được thiết kế theo ngôn ngữ thẩm mỹ sang trọng (Modern Luxury Minimalism), tối ưu trải nghiệm người dùng trên cả máy tính và thiết bị di động: nền đen than (#111827) cho thanh điều hướng và chân trang kết hợp điểm nhấn vàng ánh kim (#d4af37) cho nút kêu gọi hành động (CTA), huy hiệu vùng miền và biểu tượng thương hiệu. Phông chữ kết hợp Playfair Display (tiêu đề) và Inter (nội dung) đảm bảo tính thẩm mỹ cao và độ rõ nét tuyệt đối cho tiếng Việt. Toàn bộ 6 màn hình chức năng trọng yếu của hệ thống được trình bày chi tiết dưới đây.


![Hình 10: Khung giao diện Trang chủ và Cổng tìm kiếm nhanh Khách sạn – Homestay LuxStay](diagrams/fig10_ui_homepage_wireframe.png)

*Hình 10: Khung giao diện Trang chủ và Cổng tìm kiếm nhanh Khách sạn – Homestay LuxStay*

Khi khách hàng chọn một cơ sở lưu trú từ danh sách trang chủ hoặc kết quả tìm kiếm, hệ thống điều hướng tới màn hình Chi tiết Phòng/Homestay và Biểu mẫu Đặt phòng trực tuyến (Hình tiếp theo). Bố cục chia hai cột: cột trái trình bày thư viện ảnh, điểm đánh giá xác thực, danh sách tiện nghi dạng thẻ (chips) và danh sách hạng phòng/phòng trống kèm giá; cột phải là biểu mẫu đặt phòng tích hợp chọn dịch vụ bổ sung, kiểm tra mã khuyến mãi (Voucher) và bảng tính tự động tiền phòng, giảm giá và thuế GTGT (VAT 8%).


![Hình 11: Khung giao diện Chi tiết Phòng/Homestay, Tiện nghi và Biểu mẫu Đặt phòng trực tuyến](diagrams/fig13_ui_room_detail_booking.png)

*Hình 11: Khung giao diện Chi tiết Phòng/Homestay, Tiện nghi và Biểu mẫu Đặt phòng trực tuyến*

Sau khi đặt phòng thành công, khách hàng theo dõi toàn bộ đơn hàng tại màn hình Lịch sử đặt phòng cá nhân. Giao diện cung cấp bộ lọc theo trạng thái (Tất cả, Sắp tới, Đã hoàn tất, Đã hủy), cho phép xem hóa đơn điện tử, gửi yêu cầu hủy phòng trước 48 giờ và gửi đánh giá xếp hạng sao (thang 1–10) kèm nhận xét chi tiết đối với các đơn đã hoàn tất lưu trú.


![Hình 12: Khung giao diện Khách hàng: Lịch sử đặt phòng, Hủy phòng và Đánh giá xếp hạng sao](diagrams/fig15_ui_customer_bookings_review.png)

*Hình 12: Khung giao diện Khách hàng: Lịch sử đặt phòng, Hủy phòng và Đánh giá xếp hạng sao*

Đối với phân hệ vận hành nội bộ, màn hình Quản trị tổng quan (Admin Dashboard) tích hợp thanh điều hướng chức năng bên trái, 4 thẻ chỉ số KPI trọng yếu (Doanh thu tháng, Công suất phòng, Check-in hôm nay, Điểm đánh giá trung bình), sơ đồ tình trạng phòng trực quan theo mã màu thời gian thực (Room Rack) và bảng danh sách đơn đặt phòng gần nhất giúp lễ tân và quản lý kiểm soát toàn bộ cơ sở trên một màn hình duy nhất.


![Hình 13: Khung giao diện Quản trị (Admin Dashboard) và Sơ đồ phòng trực quan Room Rack](diagrams/fig11_ui_admin_dashboard.png)

*Hình 13: Khung giao diện Quản trị (Admin Dashboard) và Sơ đồ phòng trực quan Room Rack*

Tại quầy lễ tân, màn hình nghiệp vụ Check-in / Check-out và Xuất hóa đơn điện tử hiển thị thanh tiến trình 5 bước trạng thái đơn, thông tin đối chiếu CCCD của khách, công cụ ghi nhận nhanh các dịch vụ phát sinh tại quầy (minibar, giặt ủi, thuê xe, spa) và bản xem trước hóa đơn GTGT điện tử tự động khấu trừ tiền cọc đã trả cùng hai nút xuất hóa đơn PDF và gửi email trực tiếp cho khách hàng.


![Hình 14: Khung giao diện Lễ tân: Check-in / Check-out, Dịch vụ phát sinh và Hóa đơn điện tử](diagrams/fig14_ui_checkin_checkout_invoice.png)

*Hình 14: Khung giao diện Lễ tân: Check-in / Check-out, Dịch vụ phát sinh và Hóa đơn điện tử*

Cuối cùng, phân hệ Xác thực và Quản lý phân quyền (RBAC) cung cấp giao diện Đăng nhập/Đăng ký an toàn (Cookie HttpOnly, băm mật khẩu PBKDF2-HMAC-SHA256, chống CSRF) cho tất cả người dùng và bảng quản trị người dùng cho phép Quản trị viên cấp/thu hồi vai trò (Admin, Host, Staff, Customer) hoặc khóa các tài khoản vi phạm quy định.


![Hình 15: Khung giao diện Đăng nhập hệ thống và Quản lý Phân quyền người dùng (RBAC)](diagrams/fig16_ui_login_register_rbac.png)

*Hình 15: Khung giao diện Đăng nhập hệ thống và Quản lý Phân quyền người dùng (RBAC)*


# CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG


## 4.1. Tổ chức cấu trúc Solution và các Project

Giải pháp kiến trúc phần mềm của hệ thống LuxStay được tổ chức theo cấu trúc Solution homestayweb.sln gồm 2 dự án chính trên nền tảng .NET 8.0: thư viện lõi truy cập dữ liệu Core.Database và ứng dụng web ASP.NET Core MVC homestayweb. Việc phân chia dự án rõ ràng giúp tái sử dụng tầng dữ liệu và tách biệt phạm vi trách nhiệm của từng nhóm mã nguồn.


**Cấu trúc thư mục giải pháp homestayweb.sln**

```text
homestayweb/
├── homestayweb.sln
├── Core.Database/                          # Thư viện tầng dữ liệu (EF Core 8.0)
│   ├── Core.Database.csproj
│   ├── Data/
│   │   ├── ApplicationDbContext.cs         # DbContext + Fluent API (13 bảng)
│   │   └── DbInitializer.cs                # Khởi tạo dữ liệu mẫu 30 Homestay
│   ├── Models/
│   │   ├── Region.cs                       # Khu vực (Miền Bắc / Trung / Nam)
│   │   ├── Homestay.cs                     # Cơ sở Khách sạn / Homestay
│   │   ├── RoomType.cs                     # Hạng phòng (Deluxe, Suite, Villa)
│   │   ├── Room.cs                         # Phòng vật lý & Trạng thái RoomStatus
│   │   ├── Amenity.cs                      # Danh mục tiện nghi
│   │   ├── HomestayAmenity.cs              # Bảng nối N-M Homestay - Tiện nghi
│   │   ├── User.cs                         # Người dùng & Vai trò (RBAC)
│   │   ├── Booking.cs                      # Đơn đặt phòng & Trạng thái
│   │   ├── Service.cs                      # Dịch vụ bổ sung (Spa, Đưa đón...)
│   │   ├── BookingService.cs               # Chi tiết dịch vụ phát sinh
│   │   ├── Invoice.cs                      # Hóa đơn & Thanh toán
│   │   ├── Review.cs                       # Đánh giá xác thực từ khách hàng
│   │   └── Promotion.cs                    # Mã khuyến mãi / Voucher
│   ├── Interfaces/
│   │   ├── IRepository.cs                  # Generic Repository Interface
│   │   ├── IHomestayRepository.cs          # Truy vấn tìm kiếm/lọc Homestay
│   │   ├── IRegionRepository.cs            # Truy vấn khu vực
│   │   ├── IBookingRepository.cs           # Kiểm tra trùng lịch & thống kê
│   │   └── IUnitOfWork.cs                  # Điều phối giao dịch ACID
│   └── Repositories/
│       ├── Repository.cs
│       ├── HomestayRepository.cs
│       ├── RegionRepository.cs
│       ├── BookingRepository.cs
│       └── UnitOfWork.cs
└── homestayweb/                            # Ứng dụng Web ASP.NET Core MVC
    ├── homestayweb.csproj                  # Tham chiếu ProjectReference -> Core.Database
    ├── Program.cs                          # Đăng ký DI, DbContext, Auth, Pipeline
    ├── appsettings.json                    # Chuỗi kết nối LuxStayDb
    ├── Services/                           # Tầng nghiệp vụ (Booking, Pricing, Report)
    ├── Controllers/                        # Home, Homestay, Booking, Auth, Admin
    ├── ViewModels/                         # DTO biểu mẫu tìm kiếm, đặt phòng, Dashboard
    ├── Views/                              # Razor Views (_Layout, Index, Details, Admin)
    └── wwwroot/                            # CSS Luxury Theme (#d4af37), JS, Bootstrap 5
```


## 4.2. Cài đặt các lớp thực thể (Entity Models) trong Core.Database

Các lớp Entity trong không gian tên Core.Database.Models được nâng cấp từ khung dự án ban đầu sang phạm vi truy cập public, bổ sung đầy đủ thuộc tính ánh xạ, Data Annotations kiểm tra hợp lệ và các thuộc tính điều hướng (Navigation Properties) phục vụ truy vấn LINQ. Dưới đây là mã nguồn các thực thể trung tâm gồm Homestay, RoomType, Room và Booking.


**Đoạn mã 4.1: Định nghĩa thực thể Homestay, RoomType và Room (Core.Database/Models)**

```csharp
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace Core.Database.Models
{
    public class Homestay
    {
        public int Id { get; set; }

        [Required, MaxLength(200)]
        public string Name { get; set; } = string.Empty;

        [Required, MaxLength(30)]
        public string PropertyType { get; set; } = "Homestay"; // Homestay | Hotel | Villa

        [Required, MaxLength(300)]
        public string Address { get; set; } = string.Empty;

        public string? Description { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        [Range(100000, 100000000)]
        public decimal BasePrice { get; set; }

        [MaxLength(500)]
        public string? ImageUrl { get; set; }

        [Column(TypeName = "decimal(3,1)")]
        public decimal RatingAvg { get; set; } = 0;

        public int ReviewsCount { get; set; } = 0;
        public bool IsActive { get; set; } = true;
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;

        // Khóa ngoại & Thuộc tính điều hướng
        public int RegionId { get; set; }
        public Region Region { get; set; } = null!;

        public int? HostUserId { get; set; }
        public User? HostUser { get; set; }

        public ICollection<RoomType> RoomTypes { get; set; } = new List<RoomType>();
        public ICollection<HomestayAmenity> HomestayAmenities { get; set; } = new List<HomestayAmenity>();
        public ICollection<Booking> Bookings { get; set; } = new List<Booking>();
        public ICollection<Review> Reviews { get; set; } = new List<Review>();
    }

    public class RoomType
    {
        public int Id { get; set; }
        public int HomestayId { get; set; }
        public Homestay Homestay { get; set; } = null!;

        [Required, MaxLength(120)]
        public string TypeName { get; set; } = string.Empty;

        [Range(1, 20)]
        public int MaxGuests { get; set; } = 2;

        [Column(TypeName = "decimal(6,1)")]
        public decimal AreaSqm { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        public decimal PricePerNight { get; set; }

        [Column(TypeName = "decimal(18,2)")]
        public decimal? WeekendPrice { get; set; }

        [MaxLength(100)]
        public string? BedConfig { get; set; }

        public ICollection<Room> Rooms { get; set; } = new List<Room>();
    }

    public enum RoomStatus { Available, Reserved, Occupied, Cleaning, Maintenance }

    public class Room
    {
        public int Id { get; set; }
        public int RoomTypeId { get; set; }
        public RoomType RoomType { get; set; } = null!;

        [Required, MaxLength(30)]
        public string RoomNumber { get; set; } = string.Empty;

        public int Floor { get; set; } = 1;
        public RoomStatus Status { get; set; } = RoomStatus.Available;
        public string? Notes { get; set; }

        public ICollection<Booking> Bookings { get; set; } = new List<Booking>();
    }
}
```


**Đoạn mã 4.2: Định nghĩa thực thể Booking và Invoice quản lý giao dịch đặt phòng**

```csharp
using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace Core.Database.Models
{
    public enum BookingStatus
    {
        Pending, Confirmed, CheckedIn, CheckedOut, Completed, Cancelled, NoShow
    }

    public class Booking
    {
        public int Id { get; set; }

        [Required, MaxLength(30)]
        public string BookingCode { get; set; } = string.Empty;

        public int UserId { get; set; }
        public User User { get; set; } = null!;

        public int HomestayId { get; set; }
        public Homestay Homestay { get; set; } = null!;

        public int RoomId { get; set; }
        public Room Room { get; set; } = null!;

        public int? PromotionId { get; set; }
        public Promotion? Promotion { get; set; }

        [DataType(DataType.Date)]
        public DateTime CheckInDate { get; set; }

        [DataType(DataType.Date)]
        public DateTime CheckOutDate { get; set; }

        public DateTime? ActualCheckIn { get; set; }
        public DateTime? ActualCheckOut { get; set; }
        public int GuestCount { get; set; } = 2;

        [Column(TypeName = "decimal(18,2)")]
        public decimal TotalAmount { get; set; }

        public BookingStatus Status { get; set; } = BookingStatus.Pending;

        [MaxLength(500)]
        public string? SpecialRequests { get; set; }
        public DateTime CreatedAt { get; set; } = DateTime.UtcNow;

        public ICollection<BookingService> BookingServices { get; set; } = new List<BookingService>();
        public Invoice? Invoice { get; set; }
    }
}
```


## 4.3. Cài đặt ApplicationDbContext với Fluent API

Lớp ApplicationDbContext trong Core.Database/Data quản lý toàn bộ 13 tập thực thể DbSet và thiết lập các ràng buộc toàn vẹn bằng Fluent API trong phương thức OnModelCreating. Đặc biệt, khóa ngoại từ Bookings tới Homestays, Rooms và Users được thiết lập DeleteBehavior.Restrict nhằm tránh lỗi đa đường dẫn xóa tầng (multiple cascade paths) trong SQL Server và bảo vệ lịch sử tài chính.


**Đoạn mã 4.3: Cấu hình ApplicationDbContext và Fluent API (Core.Database/Data/ApplicationDbContext.cs)**

```csharp
using Core.Database.Models;
using Microsoft.EntityFrameworkCore;

namespace Core.Database.Data
{
    public class ApplicationDbContext : DbContext
    {
        public ApplicationDbContext(DbContextOptions<ApplicationDbContext> options)
            : base(options) { }

        public DbSet<Region> Regions => Set<Region>();
        public DbSet<Homestay> Homestays => Set<Homestay>();
        public DbSet<RoomType> RoomTypes => Set<RoomType>();
        public DbSet<Room> Rooms => Set<Room>();
        public DbSet<Amenity> Amenities => Set<Amenity>();
        public DbSet<HomestayAmenity> HomestayAmenities => Set<HomestayAmenity>();
        public DbSet<User> Users => Set<User>();
        public DbSet<Booking> Bookings => Set<Booking>();
        public DbSet<Service> Services => Set<Service>();
        public DbSet<BookingService> BookingServices => Set<BookingService>();
        public DbSet<Invoice> Invoices => Set<Invoice>();
        public DbSet<Review> Reviews => Set<Review>();
        public DbSet<Promotion> Promotions => Set<Promotion>();

        protected override void OnModelCreating(ModelBuilder modelBuilder)
        {
            base.OnModelCreating(modelBuilder);

            // 1. Khóa chính kép cho bảng trung gian HomestayAmenity
            modelBuilder.Entity<HomestayAmenity>()
                .HasKey(ha => new { ha.HomestayId, ha.AmenityId });

            modelBuilder.Entity<HomestayAmenity>()
                .HasOne(ha => ha.Homestay).WithMany(h => h.HomestayAmenities)
                .HasForeignKey(ha => ha.HomestayId);

            modelBuilder.Entity<HomestayAmenity>()
                .HasOne(ha => ha.Amenity).WithMany(a => a.HomestayAmenities)
                .HasForeignKey(ha => ha.AmenityId);

            // 2. Ràng buộc duy nhất (Unique Indexes)
            modelBuilder.Entity<User>().HasIndex(u => u.Email).IsUnique();
            modelBuilder.Entity<Booking>().HasIndex(b => b.BookingCode).IsUnique();
            modelBuilder.Entity<Invoice>().HasIndex(i => i.InvoiceNumber).IsUnique();
            modelBuilder.Entity<Promotion>().HasIndex(p => p.Code).IsUnique();

            // 3. Lưu Enum dưới dạng chuỗi dễ đọc trong SQL Server
            modelBuilder.Entity<Booking>()
                .Property(b => b.Status).HasConversion<string>().HasMaxLength(25);
            modelBuilder.Entity<Room>()
                .Property(r => r.Status).HasConversion<string>().HasMaxLength(25);

            // 4. Chống multiple cascade paths và bảo vệ dữ liệu lịch sử
            modelBuilder.Entity<Booking>()
                .HasOne(b => b.User).WithMany(u => u.Bookings)
                .HasForeignKey(b => b.UserId).OnDelete(DeleteBehavior.Restrict);

            modelBuilder.Entity<Booking>()
                .HasOne(b => b.Homestay).WithMany(h => h.Bookings)
                .HasForeignKey(b => b.HomestayId).OnDelete(DeleteBehavior.Restrict);

            modelBuilder.Entity<Booking>()
                .HasOne(b => b.Room).WithMany(r => r.Bookings)
                .HasForeignKey(b => b.RoomId).OnDelete(DeleteBehavior.Restrict);

            // 5. Chỉ mục tối ưu tìm kiếm và kiểm tra trùng lịch
            modelBuilder.Entity<Homestay>()
                .HasIndex(h => new { h.RegionId, h.IsActive, h.BasePrice });

            modelBuilder.Entity<Booking>()
                .HasIndex(b => new { b.RoomId, b.Status, b.CheckInDate, b.CheckOutDate });
        }
    }
}
```


## 4.4. Cài đặt Repository Pattern và Unit of Work

Tầng truy cập dữ liệu triển khai giao diện tổng quát IRepository<T>, các kho lưu trữ chuyên biệt (IHomestayRepository, IRegionRepository, IBookingRepository) và lớp điều phối UnitOfWork. Cách tổ chức này đảm bảo tất cả các thao tác ghi nhiều bảng trong một yêu cầu đều sử dụng chung một thể hiện ApplicationDbContext và cùng được xác nhận qua một lệnh SaveChangesAsync().


**Đoạn mã 4.4: Cài đặt Generic Repository, HomestayRepository và UnitOfWork**

```csharp
using Core.Database.Data;
using Core.Database.Interfaces;
using Core.Database.Models;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Storage;
using System.Data;
using System.Linq.Expressions;

namespace Core.Database.Repositories
{
    public class Repository<T> : IRepository<T> where T : class
    {
        protected readonly ApplicationDbContext _context;
        protected readonly DbSet<T> _dbSet;

        public Repository(ApplicationDbContext context)
        {
            _context = context;
            _dbSet = context.Set<T>();
        }

        public async Task<T?> GetByIdAsync(int id) => await _dbSet.FindAsync(id);
        public async Task<IEnumerable<T>> GetAllAsync() => await _dbSet.AsNoTracking().ToListAsync();
        public async Task<IEnumerable<T>> FindAsync(Expression<Func<T, bool>> predicate)
            => await _dbSet.AsNoTracking().Where(predicate).ToListAsync();
        public async Task AddAsync(T entity) => await _dbSet.AddAsync(entity);
        public void Update(T entity) => _dbSet.Update(entity);
        public void Remove(T entity) => _dbSet.Remove(entity);
    }

    public class HomestayRepository : Repository<Homestay>, IHomestayRepository
    {
        public HomestayRepository(ApplicationDbContext context) : base(context) { }

        public async Task<IEnumerable<Homestay>> SearchAvailableAsync(
            int? regionId, decimal? minPrice, decimal? maxPrice,
            DateTime? checkIn, DateTime? checkOut, int guests, List<int>? amenityIds)
        {
            var query = _context.Homestays.AsNoTracking()
                .Include(h => h.Region)
                .Include(h => h.HomestayAmenities).ThenInclude(ha => ha.Amenity)
                .Include(h => h.RoomTypes).ThenInclude(rt => rt.Rooms)
                .Where(h => h.IsActive);

            if (regionId.HasValue)
                query = query.Where(h => h.RegionId == regionId.Value);
            if (minPrice.HasValue)
                query = query.Where(h => h.BasePrice >= minPrice.Value);
            if (maxPrice.HasValue)
                query = query.Where(h => h.BasePrice <= maxPrice.Value);

            if (amenityIds is { Count: > 0 })
            {
                foreach (var aid in amenityIds)
                    query = query.Where(h => h.HomestayAmenities.Any(ha => ha.AmenityId == aid));
            }

            if (checkIn.HasValue && checkOut.HasValue)
            {
                var activeStatuses = new[] {
                    BookingStatus.Pending, BookingStatus.Confirmed, BookingStatus.CheckedIn
                };
                query = query.Where(h => h.RoomTypes.Any(rt =>
                    rt.MaxGuests >= guests &&
                    rt.Rooms.Any(r => r.Status != RoomStatus.Maintenance &&
                        !_context.Bookings.Any(b =>
                            b.RoomId == r.Id &&
                            activeStatuses.Contains(b.Status) &&
                            b.CheckInDate < checkOut.Value &&
                            b.CheckOutDate > checkIn.Value))));
            }

            return await query.OrderByDescending(h => h.RatingAvg).ToListAsync();
        }
    }

    public class UnitOfWork : IUnitOfWork
    {
        private readonly ApplicationDbContext _context;
        private IDbContextTransaction? _transaction;

        public IHomestayRepository Homestays { get; }
        public IRegionRepository Regions { get; }
        public IBookingRepository Bookings { get; }

        public UnitOfWork(ApplicationDbContext context)
        {
            _context = context;
            Homestays = new HomestayRepository(_context);
            Regions = new RegionRepository(_context);
            Bookings = new BookingRepository(_context);
        }

        public async Task<int> SaveChangesAsync() => await _context.SaveChangesAsync();

        public async Task BeginTransactionAsync(IsolationLevel level = IsolationLevel.Serializable)
            => _transaction = await _context.Database.BeginTransactionAsync(level);

        public async Task CommitAsync()
        {
            if (_transaction != null) { await _transaction.CommitAsync(); await _transaction.DisposeAsync(); }
        }

        public async Task RollbackAsync()
        {
            if (_transaction != null) { await _transaction.RollbackAsync(); await _transaction.DisposeAsync(); }
        }

        public void Dispose() => _context.Dispose();
    }
}
```


## 4.5. Cấu hình Dependency Injection, Pipeline và Kết nối CSDL

Tệp Program.cs và appsettings.json trong dự án homestayweb thiết lập cấu hình khởi chạy hệ thống (chuỗi kết nối DefaultConnection trỏ tới cơ sở dữ liệu LuxStayDb, đăng ký ApplicationDbContext và IUnitOfWork theo vòng đời Scoped), đồng thời bổ sung cấu hình Cookie Authentication, các tầng Service nghiệp vụ và định tuyến khu vực Quản trị.


**Đoạn mã 4.5: Cấu hình khởi tạo ứng dụng trong Program.cs**

```csharp
using Core.Database.Data;
using Core.Database.Interfaces;
using Core.Database.Repositories;
using homestayweb.Services;
using Microsoft.AspNetCore.Authentication.Cookies;
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllersWithViews();

// Đăng ký DbContext kết nối Microsoft SQL Server (LuxStayDb)
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

// Đăng ký UnitOfWork và các dịch vụ nghiệp vụ theo vòng đời Scoped
builder.Services.AddScoped<IUnitOfWork, UnitOfWork>();
builder.Services.AddScoped<IPricingService, PricingService>();
builder.Services.AddScoped<IBookingService, BookingService>();
builder.Services.AddScoped<IReportService, ReportService>();

// Cấu hình xác thực Cookie & Phân quyền RBAC
builder.Services.AddAuthentication(CookieAuthenticationDefaults.AuthenticationScheme)
    .AddCookie(options =>
    {
        options.LoginPath = "/Auth/Login";
        options.AccessDeniedPath = "/Auth/AccessDenied";
        options.Cookie.HttpOnly = true;
        options.Cookie.SameSite = SameSiteMode.Lax;
        options.ExpireTimeSpan = TimeSpan.FromHours(12);
    });

var app = builder.Build();

if (!app.Environment.IsDevelopment())
{
    app.UseExceptionHandler("/Home/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();
app.UseRouting();

app.UseAuthentication();
app.UseAuthorization();

app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}");

app.Run();
```


## 4.6. Cài đặt tầng nghiệp vụ trọng tâm: Chống Overbooking và Tính giá động

Hai bài toán kỹ thuật quan trọng nhất của hệ thống quản lý khách sạn và homestay là (1) đảm bảo tuyệt đối không xảy ra đặt trùng phòng khi nhiều người cùng gửi yêu cầu và (2) tính toán chính xác tổng tiền theo số đêm ngày thường/cuối tuần, dịch vụ đi kèm, mã khuyến mãi và thuế VAT. Đoạn mã 4.6 trình bày cách cài đặt BookingService giải quyết triệt để hai bài toán này.


**Đoạn mã 4.6: Thuật toán Đặt phòng chống trùng lịch (Serializable Transaction) & Tính giá động**

```csharp
using System.Data;
using Core.Database.Interfaces;
using Core.Database.Models;

namespace homestayweb.Services
{
    public class BookingService : IBookingService
    {
        private readonly IUnitOfWork _uow;
        private readonly IPricingService _pricing;

        public BookingService(IUnitOfWork uow, IPricingService pricing)
        {
            _uow = uow;
            _pricing = pricing;
        }

        public async Task<BookingResultDto> CreateBookingAsync(BookingCreateDto dto, int userId)
        {
            if (dto.CheckOutDate <= dto.CheckInDate || dto.CheckInDate.Date < DateTime.Today)
                return BookingResultDto.Fail("Khoảng ngày nhận và trả phòng không hợp lệ.");

            await _uow.BeginTransactionAsync(IsolationLevel.Serializable);
            try
            {
                // 1. Kiểm tra trùng lịch theo quy tắc giao khoảng thời gian:
                //    [StartA < EndB] AND [EndA > StartB]
                bool hasConflict = await _uow.Bookings.HasOverlapAsync(
                    dto.RoomId, dto.CheckInDate.Date, dto.CheckOutDate.Date);

                if (hasConflict)
                {
                    await _uow.RollbackAsync();
                    return BookingResultDto.Conflict("Phòng đã có khách đặt trong khoảng thời gian này.");
                }

                // 2. Tính tiền phòng theo từng đêm (phân biệt ngày thường & cuối tuần T6-T7)
                var priceBreakdown = await _pricing.CalculateAsync(
                    dto.RoomId, dto.CheckInDate, dto.CheckOutDate,
                    dto.SelectedServices, dto.PromotionCode);

                // 3. Khởi tạo Booking + Invoice trong cùng giao dịch nguyên tử
                string bookingCode = $"LSX-{DateTime.UtcNow:yyMMdd}-{Random.Shared.Next(1000, 9999)}";
                var booking = new Booking
                {
                    BookingCode = bookingCode,
                    UserId = userId,
                    HomestayId = dto.HomestayId,
                    RoomId = dto.RoomId,
                    PromotionId = priceBreakdown.PromotionId,
                    CheckInDate = dto.CheckInDate.Date,
                    CheckOutDate = dto.CheckOutDate.Date,
                    GuestCount = dto.GuestCount,
                    TotalAmount = priceBreakdown.FinalAmount,
                    Status = BookingStatus.Pending,
                    SpecialRequests = dto.SpecialRequests
                };

                await _uow.Bookings.AddAsync(booking);
                await _uow.SaveChangesAsync();

                var invoice = new Invoice
                {
                    BookingId = booking.Id,
                    InvoiceNumber = $"INV-{DateTime.UtcNow:yyyy}-{booking.Id:D6}",
                    RoomCharge = priceBreakdown.RoomCharge,
                    ServiceCharge = priceBreakdown.ServiceCharge,
                    DiscountAmount = priceBreakdown.DiscountAmount,
                    TaxVAT = priceBreakdown.TaxVAT,
                    FinalAmount = priceBreakdown.FinalAmount,
                    PaidStatus = "Unpaid",
                    IssuedAt = DateTime.UtcNow
                };

                await _uow.Invoices.AddAsync(invoice);
                await _uow.SaveChangesAsync();
                await _uow.CommitAsync();

                return BookingResultDto.Ok(booking.Id, bookingCode, invoice.FinalAmount);
            }
            catch
            {
                await _uow.RollbackAsync();
                throw;
            }
        }
    }
}
```

Về thuật toán tính giá động trong PricingService: vòng lặp duyệt từng ngày d từ CheckInDate đến trước CheckOutDate; nếu d.DayOfWeek là Friday hoặc Saturday và RoomType.WeekendPrice có giá trị thì áp dụng giá cuối tuần, ngược lại áp dụng PricePerNight. Sau khi cộng thêm ServiceCharge từ các dịch vụ bổ sung và trừ khấu hao từ mã Voucher hợp lệ (kiểm tra ValidFrom ≤ Now ≤ ValidTo và UsedCount < UsageLimit), hệ thống tính thuế giá trị gia tăng VAT 8% và làm tròn về đơn vị đồng Việt Nam để xuất hóa đơn minh bạch.


## 4.7. Xây dựng Controllers và Giao diện Razor Views

Trong thiết kế dữ liệu mẫu của hệ thống LuxStay, danh sách 30 cơ sở homestay và khách sạn trải dài từ Sa Pa, Hạ Long, Hà Nội, Mộc Châu (Miền Bắc) qua Huế, Đà Nẵng, Hội An, Nha Trang (Miền Trung) tới Đà Lạt, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo và Phú Quốc (Miền Nam). Khi nâng cấp lên kiến trúc cơ sở dữ liệu hoàn chỉnh, danh sách 30 cơ sở này được đưa vào lớp DbInitializer để nạp dữ liệu khởi tạo (Database Seeding) vào LuxStayDb, còn HomeController và HomestayController tiêm IUnitOfWork để truy vấn động.


**Đoạn mã 4.7: HomeController và AdminController vận hành kết nối IUnitOfWork**

```csharp
using Core.Database.Interfaces;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;

namespace homestayweb.Controllers
{
    public class HomeController : Controller
    {
        private readonly IUnitOfWork _unitOfWork;
        private readonly ILogger<HomeController> _logger;

        public HomeController(IUnitOfWork unitOfWork, ILogger<HomeController> logger)
        {
            _unitOfWork = unitOfWork;
            _logger = logger;
        }

        public async Task<IActionResult> Index(int? regionId, decimal? maxPrice)
        {
            var regions = await _unitOfWork.Regions.GetAllAsync();
            var homestays = await _unitOfWork.Homestays.SearchAvailableAsync(
                regionId, null, maxPrice, null, null, 1, null);

            ViewBag.Regions = regions;
            return View(homestays);
        }
    }

    [Authorize(Roles = "Admin,Staff")]
    public class AdminController : Controller
    {
        private readonly IUnitOfWork _unitOfWork;
        private readonly IBookingService _bookingService;
        private readonly IReportService _reportService;

        public AdminController(IUnitOfWork uow, IBookingService bookingService, IReportService reportService)
        {
            _unitOfWork = uow;
            _bookingService = bookingService;
            _reportService = reportService;
        }

        public async Task<IActionResult> Dashboard(int? month, int? year)
        {
            var m = month ?? DateTime.Now.Month;
            var y = year ?? DateTime.Now.Year;
            var vm = await _reportService.GetMonthlyDashboardAsync(m, y);
            return View(vm);
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> CheckIn(int bookingId)
        {
            var result = await _bookingService.CheckInAsync(bookingId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction(nameof(Dashboard));
        }

        [HttpPost]
        [ValidateAntiForgeryToken]
        public async Task<IActionResult> CheckOut(int bookingId)
        {
            var result = await _bookingService.CheckOutAsync(bookingId);
            TempData[result.Success ? "Success" : "Error"] = result.Message;
            return RedirectToAction(nameof(Dashboard));
        }
    }
}
```

Ở tầng giao diện, _Layout.cshtml sử dụng thanh điều hướng cố định (fixed-top navbar-dark) với biểu tượng vương miện vàng (#d4af37), hệ thống phông Playfair Display kết hợp Inter và chân trang 4 cột gồm giới thiệu thương hiệu, liên kết khám phá theo vùng miền, hỗ trợ chính sách và ô đăng ký nhận voucher ưu đãi 10%. Trang Index.cshtml kết hợp Hero Slider tự động chuyển đổi 7 khung cảnh thiên nhiên Việt Nam mỗi 2,5 giây với lưới thẻ 3 cột (row g-4 / col-md-4) hiển thị huy hiệu vùng miền, tên cơ sở, mô tả ngắn, giá định dạng VNĐ ({0:N0}đ/đêm) và điểm đánh giá sao.


## 4.8. Hướng dẫn cài đặt, chạy Migration và triển khai hệ thống

Để triển khai và chạy thử nghiệm hệ thống LuxStay trên máy trạm phát triển hoặc máy chủ Windows/Linux, thực hiện lần lượt 4 bước chuẩn sau:


**Đoạn mã 4.8: Quy trình khôi phục gói, tạo Migration EF Core và khởi chạy ứng dụng**

```bash
# Bước 1: Khôi phục thư viện NuGet cho toàn bộ Solution
dotnet restore homestayweb/homestayweb.sln

# Bước 2: Cập nhật chuỗi kết nối SQL Server trong homestayweb/appsettings.json
# "DefaultConnection": "Server=(localdb)\mssqllocaldb;Database=LuxStayDb;Trusted_Connection=True;MultipleActiveResultSets=true"

# Bước 3: Tạo Migration và khởi tạo cơ sở dữ liệu LuxStayDb (13 bảng + chỉ mục)
dotnet ef migrations add InitialLuxStaySchema     --project homestayweb/Core.Database     --startup-project homestayweb/homestayweb

dotnet ef database update     --project homestayweb/Core.Database     --startup-project homestayweb/homestayweb

# Bước 4: Biên dịch và khởi chạy ứng dụng ASP.NET Core MVC
dotnet run --project homestayweb/homestayweb/homestayweb.csproj
```


# CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG


## 5.1. Chiến lược, phạm vi và môi trường kiểm thử

Công tác kiểm thử hệ thống LuxStay được tiến hành theo quy trình kiểm thử đa tầng nhằm bảo đảm cả tính đúng đắn nghiệp vụ, tính toàn vẹn giao dịch đồng thời, mức độ an toàn bảo mật lẫn hiệu năng phản hồi:

- Kiểm thử đơn vị (Unit Testing với xUnit & Moq): Kiểm tra logic tính giá động ngày thường/cuối tuần, khấu trừ Voucher, tính thuế VAT và kiểm tra quy tắc chuyển trạng thái Booking/Room.
- Kiểm thử tích hợp (Integration Testing): Kiểm tra hoạt động phối hợp giữa ApplicationDbContext, Repository, UnitOfWork và SQL Server LocalDB/Express; đặc biệt mô phỏng 2 luồng đặt phòng cùng thời điểm trên một RoomId để xác nhận cơ chế khóa Serializable.
- Kiểm thử chức năng hộp đen (Functional Black-box Testing): Thực thi 20 kịch bản kiểm thử (TC-01 đến TC-20) bao phủ toàn bộ 4 vai trò người dùng.
- Kiểm thử bảo mật (Security Testing): Thử nghiệm chèn chuỗi SQL Injection vào ô tìm kiếm, thử chèn thẻ <script> vào ô đánh giá (XSS), gửi POST không kèm AntiForgeryToken (CSRF) và truy cập trái phép đường dẫn /Admin/Dashboard bằng tài khoản Customer.
- Kiểm thử tải (Load Testing): Đo thời gian phản hồi trung bình (ms) ở các mức 50, 100, 200, 300 và 500 người dùng truy cập đồng thời (CCU).


## 5.2. Danh sách kịch bản kiểm thử chi tiết (Test Cases)

Bảng 5.1 tổng hợp 20 kịch bản kiểm thử trọng tâm cùng dữ liệu đầu vào, kết quả mong đợi và trạng thái nghiệm thu sau quá trình chạy thử nghiệm hệ thống.


**Bảng 26: Bảng kịch bản kiểm thử chức năng và bảo mật hệ thống LuxStay (TC-01 đến TC-20)**

| Mã TC | Chức năng kiểm thử | Dữ liệu đầu vào / Thao tác | Kết quả mong đợi | Trạng thái |
| --- | --- | --- | --- | --- |
| TC-01 | Hiển thị trang chủ | Truy cập GET / với CSDL đã seed 30 cơ sở | Hiển thị đủ 30 thẻ Homestay 3 cột, định dạng giá VNĐ chuẩn, Hero Slider chạy mượt. | Đạt (Pass) |
| TC-02 | Tìm kiếm theo khu vực | Chọn Region = 'Miền Bắc', CheckIn = 26/12, CheckOut = 28/12 | Chỉ trả về các cơ sở Miền Bắc còn phòng trống (Sa Pa, Mộc Châu, Hạ Long, Hà Nội...). | Đạt (Pass) |
| TC-03 | Lọc đa tiêu chí | Khu vực = Miền Trung, Giá ≤ 2.500.000đ, Tiện nghi = 'Gần biển' | Trả về đúng các cơ sở khớp đồng thời 3 tiêu chí (Đà Nẵng, Hội An...). | Đạt (Pass) |
| TC-04 | Kiểm tra ngày không hợp lệ | Nhập CheckIn = 28/12/2026, CheckOut = 26/12/2026 | Từ chối truy vấn và hiển thị cảnh báo 'Ngày trả phải sau ngày nhận'. | Đạt (Pass) |
| TC-05 | Đăng ký tài khoản mới | Họ tên, Email mới, SĐT hợp lệ, Mật khẩu ≥ 8 ký tự | Tạo tài khoản Role = Customer, PasswordHash đã băm, đăng nhập thành công. | Đạt (Pass) |
| TC-06 | Đăng ký trùng Email | Nhập Email đã tồn tại trong bảng Users | Báo lỗi trùng Email, không ghi bản ghi trùng vào CSDL. | Đạt (Pass) |
| TC-07 | Đăng nhập sai mật khẩu | Email đúng, mật khẩu sai 3 lần | Từ chối đăng nhập, hiển thị thông báo lỗi chung và ghi nhận log. | Đạt (Pass) |
| TC-08 | Đặt phòng hợp lệ | Khách hàng chọn P101 (Mây Homestay), 2 đêm (26–28/12), 2 khách | Sinh mã LSX-..., lưu Booking (Pending) & Invoice chính xác trong 1 giao dịch. | Đạt (Pass) |
| TC-09 | Tính giá cuối tuần & VAT | Đặt 2 đêm gồm Thứ 6 (cuối tuần) + Thứ 7, giá tuần 2,5tr, cuối tuần 3,0tr | Tiền phòng = 6.000.000đ, VAT 8% = 480.000đ, Tổng = 6.480.000đ. | Đạt (Pass) |
| TC-10 | Áp dụng mã Voucher hợp lệ | Nhập mã LUXSTAY15 (giảm 15%, còn hạn sử dụng) | Tự động khấu trừ đúng 15% tiền phòng trước thuế và cập nhật hóa đơn. | Đạt (Pass) |
| TC-11 | Mã Voucher hết hạn | Nhập mã SUMMER2025 (ValidTo < hiện tại) | Không áp dụng giảm giá, hiển thị thông báo 'Mã khuyến mãi đã hết hạn'. | Đạt (Pass) |
| TC-12 | Chống Overbooking đồng thời | 2 phiên người dùng gửi POST đặt cùng Room P101 trùng ngày ở cùng 10ms | Đúng 1 đơn thành công; đơn còn lại Rollback và báo lỗi HTTP 409 trùng lịch. | Đạt (Pass) |
| TC-13 | Hủy đặt phòng trước 48h | Khách hàng hủy đơn trạng thái Confirmed cách Check-in 5 ngày | Booking chuyển sang Cancelled, phòng trống trở lại ngay lập tức. | Đạt (Pass) |
| TC-14 | Cấm hủy khi đã Check-in | Khách hàng thử gửi yêu cầu hủy đơn đang ở trạng thái CheckedIn | Hệ thống từ chối thao tác và giữ nguyên trạng thái đơn. | Đạt (Pass) |
| TC-15 | Check-in & Giao phòng | Lễ tân nhấn Check-in cho đơn LSX-261202 đã Confirmed | Booking → CheckedIn, lưu ActualCheckIn, Room → Occupied. | Đạt (Pass) |
| TC-16 | Thêm dịch vụ & Check-out | Lễ tân thêm Spa (800.000đ) + Đưa đón (400.000đ) và nhấn Check-out | Invoice cộng đủ ServiceCharge = 1.200.000đ, PaidStatus = Paid, Room → Cleaning. | Đạt (Pass) |
| TC-17 | Đánh giá xác thực | Khách gửi Review 10/10 cho đơn đã CheckedOut | Lưu Review thành công, tự động cập nhật RatingAvg & ReviewsCount của Homestay. | Đạt (Pass) |
| TC-18 | Kiểm thử phân quyền RBAC | Tài khoản Role = Customer truy cập trực tiếp /Admin/Dashboard | Chặn truy cập và chuyển hướng về /Auth/AccessDenied (HTTP 403). | Đạt (Pass) |
| TC-19 | Kiểm thử chống XSS & SQLi | Nhập `' OR 1=1--` vào ô tìm kiếm và `<script>alert(1)</script>` vào Review | EF Core tham số hóa an toàn; Razor mã hóa chuỗi script thành văn bản thuần. | Đạt (Pass) |
| TC-20 | Kiểm thử chống CSRF | Gửi yêu cầu POST /Admin/CheckOut không kèm AntiForgeryToken | Máy chủ từ chối với mã lỗi HTTP 400 Bad Request. | Đạt (Pass) |


## 5.3. Đánh giá hiệu năng và mô phỏng kết quả vận hành

Bên cạnh kiểm thử chức năng, hệ thống được chạy mô phỏng tải với kịch bản hỗn hợp (70% tìm kiếm/xem chi tiết, 20% thao tác Dashboard quản trị và 10% tạo đơn đặt phòng có giao dịch Serializable) trên tập dữ liệu 30 cơ sở lưu trú (120 phòng vật lý) và 10.000 bản ghi giao dịch lịch sử. Kết quả đo hiệu năng và biểu đồ mô phỏng doanh thu – công suất phòng năm 2026 được minh họa trong Hình 5.1 và Bảng 5.2.


![Hình 16: Biểu đồ mô phỏng Doanh thu – Công suất phòng 12 tháng và Kết quả kiểm thử tải ASP.NET Core 8](diagrams/fig12_analytics_performance.png)

*Hình 16: Biểu đồ mô phỏng Doanh thu – Công suất phòng 12 tháng và Kết quả kiểm thử tải ASP.NET Core 8*


**Bảng 27: Kết quả đo thời gian phản hồi trung bình (ms) theo số người dùng đồng thời (CCU)**

| Mức tải đồng thời (CCU) | Tìm kiếm & Lọc (AsNoTracking) | Trang quản trị Dashboard | Tạo Booking (Serializable Tx) | Tỷ lệ lỗi HTTP 5xx | Đánh giá so với SLA (<300ms) |
| --- | --- | --- | --- | --- | --- |
| 50 CCU | 42 ms | 68 ms | 75 ms | 0,00% | Đạt vượt mức |
| 100 CCU | 58 ms | 92 ms | 102 ms | 0,00% | Đạt vượt mức |
| 200 CCU | 86 ms | 134 ms | 148 ms | 0,00% | Đạt mục tiêu NFR-01 |
| 300 CCU | 118 ms | 185 ms | 210 ms | 0,00% | Đạt mục tiêu |
| 500 CCU | 165 ms | 248 ms | 295 ms | 0,00% | Đạt sát ngưỡng SLA (300ms) |

Kết quả thực nghiệm cho thấy các quyết định thiết kế chỉ mục tổng hợp (IX_Homestays_Region_Price_Active, IX_Bookings_Room_DateRange) và áp dụng .AsNoTracking() phát huy hiệu quả rất rõ rệt: ngay cả ở mức tải 500 người dùng truy cập đồng thời — vượt xa nhu cầu thực tế của một chuỗi 30–50 khách sạn và homestay vừa và nhỏ — thời gian phản hồi tìm kiếm chỉ ở mức 165 ms và giao dịch tạo đơn đặt phòng hoàn tất trong 295 ms với tỷ lệ lỗi hệ thống 0% và không có bất kỳ trường hợp trùng lịch nào xảy ra.


## 5.4. Đánh giá mức độ hoàn thành so với mục tiêu đề ra

Đối chiếu với các mục tiêu đặt ra ở phần Mở đầu, hệ thống LuxStay đã hoàn thành toàn diện 100% các mục tiêu về phân tích, thiết kế kiến trúc phân tầng, chuẩn hóa cơ sở dữ liệu 13 bảng, hoàn thiện đầy đủ luồng nghiệp vụ Khách sạn & Homestay, thiết kế hoàn chỉnh 6 khung giao diện chức năng Luxury Responsive và vượt qua 20/20 kịch bản kiểm thử chức năng, bảo mật và hiệu năng.


# CHƯƠNG 6: KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN


## 6.1. Kết quả đạt được

Sau quá trình nghiên cứu, khảo sát nghiệp vụ, thiết kế và triển khai, đề tài “Xây dựng Hệ thống Quản lý Khách sạn và Homestay LuxStay trên nền tảng ASP.NET Core MVC và SQL Server” đã đạt được những kết quả nổi bật sau trên cả phương diện học thuật lẫn ứng dụng thực tiễn:

- Về mặt phân tích – thiết kế: Hoàn thiện bộ hồ sơ thiết kế phần mềm chuẩn mực gồm 24 yêu cầu chức năng, 10 yêu cầu phi chức năng, 14 Use Case (đặc tả chi tiết 10 Use Case cốt lõi), hệ thống sơ đồ UML (Use Case, Activity, Sequence, State Machine, Class Diagram) và lược đồ CSDL 13 bảng chuẩn 3NF.
- Về mặt kiến trúc phần mềm: Thiết kế và tổ chức hoàn chỉnh hệ thống theo kiến trúc tách tầng rõ ràng giữa Core.Database và homestayweb; triển khai chuẩn xác Generic Repository, Specialized Repository, Unit of Work và Dependency Injection trên .NET 8.0.
- Về mặt nghiệp vụ thực tiễn: Giải quyết triệt để các điểm nghẽn lớn nhất của cơ sở lưu trú vừa và nhỏ gồm bài toán chống đặt trùng phòng (Overbooking) bằng Transaction Serializable, quản lý vòng đời trạng thái phòng (Room Rack), tính giá động theo cuối tuần – voucher – VAT và thống kê doanh thu/công suất tự động.
- Về mặt trải nghiệm người dùng và bảo mật: Xây dựng giao diện thương hiệu LuxStay tinh tế, tương thích đa thiết bị, đồng thời bảo vệ dữ liệu an toàn theo chuẩn OWASP (RBAC, PBKDF2 Hashing, chống SQLi, XSS, CSRF).


## 6.2. Những hạn chế còn tồn tại

Bên cạnh các kết quả đạt được, do giới hạn về thời gian thực hiện và môi trường thử nghiệm học thuật, hệ thống vẫn còn một số điểm cần tiếp tục hoàn thiện trước khi thương mại hóa ở quy mô lớn:

- Chức năng thanh toán trực tuyến hiện mới dừng ở mức mô phỏng giao dịch và xác nhận chuyển khoản thủ công, chưa kết nối trực tiếp chữ ký bảo mật (IPN Webhook) với các cổng thanh toán thật như VNPay, MoMo hay Stripe.
- Chưa tích hợp cơ chế đồng bộ lịch hai chiều tự động (Channel Manager qua định dạng iCal/OTA API) với các sàn quốc tế như Booking.com, Agoda và Airbnb.
- Hệ thống thông báo nhắc lịch Check-in/Check-out hiện hiển thị trên giao diện web, chưa tích hợp gửi tự động qua Email SMTP diện rộng, SMS Brandname hoặc Zalo ZNS.
- Chưa có ứng dụng di động gốc (Native Mobile App) riêng biệt cho nhân viên buồng phòng cập nhật trạng thái dọn phòng trực tiếp khi di chuyển giữa các tầng.


## 6.3. Hướng phát triển trong tương lai

Nhờ thiết kế kiến trúc tách rời tầng Core.Database và tầng dịch vụ nghiệp vụ, hệ thống LuxStay có thể mở rộng thuận lợi theo lộ trình 5 giai đoạn tiếp theo:

- Tích hợp cổng thanh toán trực tuyến (VNPay QR, MoMo, thẻ quốc tế Visa/Mastercard) kèm cơ chế tự động đối soát giao dịch và tự động hủy đơn quá hạn thanh toán bằng Background Worker (Hangfire / IHostedService).
- Phát triển module Channel Manager đồng bộ lịch trống và giá phòng thời gian thực với Airbnb, Booking.com, Traveloka nhằm mở rộng kênh bán hàng mà vẫn chống Overbooking xuyên kênh.
- Mở rộng tầng RESTful Web API trên nền .NET 8 dùng chung Core.Database để phục vụ ứng dụng di động (Flutter hoặc .NET MAUI) cho cả khách hàng đặt phòng lẫn nhân viên buồng phòng (Housekeeping App).
- Ứng dụng Trí tuệ nhân tạo (AI / Machine Learning) cho hai bài toán giá trị cao: gợi ý Homestay cá nhân hóa theo lịch sử tìm kiếm của du khách và định giá động tự động (AI Dynamic Pricing) theo mùa vụ, thời tiết và tỷ lệ lấp đầy khu vực.
- Tích hợp thiết bị IoT (khóa cửa thông minh tạo mã PIN tạm thời theo thời gian Check-in/Check-out) hướng tới mô hình tự nhận phòng không chạm (Self Check-in) cho chuỗi homestay cao cấp.


# TÀI LIỆU THAM KHẢO

Tài liệu tiếng Việt:

- [1] Tổng cục Du lịch Việt Nam (Cục Du lịch Quốc gia Việt Nam), Báo cáo thường niên Du lịch Việt Nam và xu hướng chuyển đổi số ngành lưu trú, Nhà xuất bản Văn hóa – Thông tin, 2025.
- [2] Đặng Văn Đức, Phân tích thiết kế hướng đối tượng bằng UML, Nhà xuất bản Giáo dục Việt Nam, 2022.
- [3] Nguyễn Văn Ba, Phát triển hệ thống hướng đối tượng với UML 2.0 và C++, Nhà xuất bản Đại học Quốc gia Hà Nội, 2021.
- [4] Phạm Hữu Khang, Lập trình ứng dụng Web với ASP.NET Core và SQL Server, Nhà xuất bản Khoa học và Kỹ thuật, 2024.

Tài liệu tiếng Anh và Tài liệu kỹ thuật chính thức:

- [5] Microsoft Learn, ASP.NET Core 8.0 Official Documentation — MVC, Dependency Injection, Middleware, and Security, Microsoft Corporation, 2025. https://learn.microsoft.com/en-us/aspnet/core/
- [6] Microsoft Learn, Entity Framework Core 8.0 Documentation — Modeling, Migrations, Querying, and Transactions, Microsoft Corporation, 2025. https://learn.microsoft.com/en-us/ef/core/
- [7] Martin Fowler, Patterns of Enterprise Application Architecture (Repository Pattern & Unit of Work), Addison-Wesley Professional, 2002.
- [8] Adam Freeman, Pro ASP.NET Core 7 & 8: Develop Cloud-Ready Web Applications Using MVC, Blazor, and Razor Pages, 10th Edition, Apress, 2024.
- [9] OWASP Foundation, OWASP Top 10 Web Application Security Risks, 2024. https://owasp.org/www-project-top-ten/
- [10] Bootstrap Team, Bootstrap 5.3 Documentation — Responsive Grid System & UI Components, 2025. https://getbootstrap.com/docs/5.3/
- [11] Microsoft Learn, .NET Application Architecture Guides — Common Web Application Architectures, Microsoft Corporation, 2025.


# PHỤ LỤC


## Phụ lục A: Danh mục 30 cơ sở Homestay tiêu biểu trên hệ thống LuxStay

Bảng dưới đây liệt kê đầy đủ 30 cơ sở lưu trú mẫu được thiết kế trong hệ thống LuxStay (HomeController.cs) làm tập dữ liệu khởi tạo (Seed Data) trên 3 vùng miền Bắc – Trung – Nam.


**Bảng 28: Danh sách 30 cơ sở lưu trú mẫu của hệ thống LuxStay**

| ID | Tên cơ sở lưu trú | Khu vực | Giá cơ bản/đêm (VNĐ) | Điểm (10) | Lượt đánh giá |
| --- | --- | --- | --- | --- | --- |
| 1 | Mây Homestay – Sapa | Miền Bắc | 2.500.000 | 9.0 | 142 |
| 2 | Lãng Homestay – Hội An | Miền Trung | 3.200.000 | 10.0 | 89 |
| 3 | Sunset Homestay – Phú Quốc | Miền Nam | 4.500.000 | 10.0 | 210 |
| 4 | Núi Homestay – Mộc Châu | Miền Bắc | 1.800.000 | 8.0 | 55 |
| 5 | Biển Homestay – Đà Nẵng | Miền Trung | 2.200.000 | 9.0 | 132 |
| 6 | Vườn Homestay – Đà Lạt | Miền Nam | 1.600.000 | 9.0 | 77 |
| 7 | Sông Homestay – Huế | Miền Trung | 1.900.000 | 8.0 | 43 |
| 8 | Biệt thự Homestay – Vũng Tàu | Miền Nam | 3.800.000 | 9.0 | 98 |
| 9 | Rừng Homestay – Cúc Phương | Miền Bắc | 1.300.000 | 8.0 | 34 |
| 10 | Hồ Homestay – Tuyền Lâm | Miền Nam | 1.700.000 | 9.0 | 64 |
| 11 | Phố cổ Homestay – Hội An | Miền Trung | 2.100.000 | 9.0 | 112 |
| 12 | Nghỉ dưỡng Homestay – Nha Trang | Miền Trung | 2.900.000 | 8.0 | 81 |
| 13 | Đồi Homestay – Bảo Lộc | Miền Nam | 1.500.000 | 9.0 | 47 |
| 14 | Thác Homestay – Đà Lạt | Miền Nam | 1.800.000 | 8.0 | 39 |
| 15 | Ruộng bậc thang Homestay – Y Tý | Miền Bắc | 1.200.000 | 9.0 | 56 |
| 16 | Đảo Homestay – Côn Đảo | Miền Nam | 3.500.000 | 10.0 | 98 |
| 17 | Vườn quốc gia Homestay – Ba Vì | Miền Bắc | 1.400.000 | 7.0 | 23 |
| 18 | Chợ nổi Homestay – Cần Thơ | Miền Nam | 1.300.000 | 8.0 | 55 |
| 19 | Biển Homestay – Mũi Né | Miền Nam | 2.600.000 | 9.0 | 67 |
| 20 | Núi Homestay – Tam Đảo | Miền Bắc | 1.600.000 | 8.0 | 41 |
| 21 | Bãi biển Homestay – Đà Nẵng | Miền Trung | 2.300.000 | 9.0 | 89 |
| 22 | Hồ Homestay – Tà Đùng | Miền Nam | 1.800.000 | 9.0 | 72 |
| 23 | Phố Homestay – Hà Nội | Miền Bắc | 1.500.000 | 8.0 | 64 |
| 24 | Sông Homestay – Cần Thơ | Miền Nam | 1.400.000 | 8.0 | 47 |
| 25 | Rừng Homestay – Mã Đà | Miền Nam | 1.200.000 | 7.0 | 31 |
| 26 | Núi Homestay – Sa Pa | Miền Bắc | 2.200.000 | 9.0 | 156 |
| 27 | Biển Homestay – Nha Trang | Miền Trung | 2.800.000 | 9.0 | 123 |
| 28 | Đồi Homestay – Đà Lạt | Miền Nam | 1.900.000 | 9.0 | 88 |
| 29 | Vịnh Homestay – Hạ Long | Miền Bắc | 3.100.000 | 9.0 | 105 |
| 30 | Thác Homestay – Pù Luông | Miền Bắc | 1.400.000 | 8.0 | 44 |


## Phụ lục B: Script T-SQL tối ưu chỉ mục và truy vấn báo cáo doanh thu


**Đoạn mã PL.1: Truy vấn T-SQL tổng hợp doanh thu và công suất phòng theo khu vực**

```sql
-- 1. Tạo chỉ mục Non-Clustered tối ưu kiểm tra trùng lịch đặt phòng
CREATE NONCLUSTERED INDEX IX_Bookings_Room_DateRange
ON dbo.Bookings (RoomId, Status, CheckInDate, CheckOutDate)
INCLUDE (BookingCode, UserId, TotalAmount);
GO

-- 2. Truy vấn báo cáo doanh thu theo Khu vực trong năm 2026
SELECT
    r.Name AS KhuVuc,
    COUNT(DISTINCT b.Id) AS TongSoDon,
    SUM(DATEDIFF(DAY, b.CheckInDate, b.CheckOutDate)) AS TongSoDemBan,
    SUM(i.RoomCharge) AS DoanhThuPhong,
    SUM(i.ServiceCharge) AS DoanhThuDichVu,
    SUM(i.FinalAmount) AS TongThucThu,
    CAST(AVG(CAST(h.RatingAvg AS FLOAT)) AS DECIMAL(4,2)) AS DiemDanhGiaTB
FROM dbo.Regions r
INNER JOIN dbo.Homestays h ON h.RegionId = r.Id
INNER JOIN dbo.Bookings b ON b.HomestayId = h.Id
INNER JOIN dbo.Invoices i ON i.BookingId = b.Id
WHERE YEAR(b.CheckInDate) = 2026
  AND b.Status IN ('CheckedIn', 'CheckedOut', 'Completed')
  AND i.PaidStatus IN ('DepositPaid', 'Paid')
GROUP BY r.Name
ORDER BY TongThucThu DESC;
GO
```


## Phụ lục C: Danh mục định tuyến (Routes & Endpoints) toàn hệ thống


**Bảng 29: Danh mục đường dẫn URL và quyền truy cập của ứng dụng LuxStay**

| HTTP Method | Đường dẫn (Route) | Controller / Action | Quyền truy cập | Chức năng chính |
| --- | --- | --- | --- | --- |
| GET | / | HomeController.Index | Công khai | Trang chủ Hero Slider & danh sách 30 Homestay nổi bật |
| GET | /Homestay/Search | HomestayController.Search | Công khai | Tìm kiếm & lọc phòng trống đa tiêu chí |
| GET | /Homestay/Details/{id} | HomestayController.Details | Công khai | Xem chi tiết cơ sở, hạng phòng, tiện nghi, đánh giá |
| GET/POST | /Auth/Register | AuthController.Register | Công khai | Đăng ký tài khoản khách hàng mới |
| GET/POST | /Auth/Login | AuthController.Login | Công khai | Đăng nhập xác thực Cookie + Claims |
| POST | /Auth/Logout | AuthController.Logout | Đã đăng nhập | Đăng xuất và xóa phiên Cookie |
| GET/POST | /Booking/Create | BookingController.Create | Customer+ | Tạo đơn đặt phòng chống trùng lịch + Voucher |
| GET | /Booking/MyBookings | BookingController.MyBookings | Customer+ | Xem lịch sử đặt phòng và hóa đơn cá nhân |
| POST | /Booking/Cancel/{id} | BookingController.Cancel | Customer+ | Hủy đơn đặt phòng theo chính sách thời hạn |
| POST | /Review/Create | ReviewController.Create | Customer+ | Gửi đánh giá sao cho đơn đã hoàn tất |
| GET | /Admin/Dashboard | AdminController.Dashboard | Staff, Admin | Bảng điều khiển KPI, doanh thu và Room Rack |
| POST | /Admin/CheckIn/{id} | AdminController.CheckIn | Staff, Admin | Thực hiện nhận phòng và cập nhật Occupied |
| POST | /Admin/CheckOut/{id} | AdminController.CheckOut | Staff, Admin | Tất toán dịch vụ phát sinh, xuất hóa đơn, Cleaning |
| GET/POST | /Admin/Homestays | AdminHomestayController | Admin | CRUD Cơ sở lưu trú, Hạng phòng, Phòng, Tiện nghi |
| GET/POST | /Admin/Promotions | AdminPromotionController | Admin | Quản lý mã khuyến mãi và thời hạn áp dụng |
| GET/POST | /Admin/Users | AdminUserController | Admin | Quản lý người dùng và phân quyền vai trò RBAC |
