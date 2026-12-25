# BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH: HỆ THỐNG QUẢN LÝ KHÁCH SẠN VÀ HOMESTAY LUXSTAY

> **Trường:** Trường Đại học Kinh tế Công nghiệp Long An (DLA) — Khoa Kỹ thuật Công nghệ  
> **Giảng viên hướng dẫn:** ThS. Ngô Văn Linh  
> **Nhóm thực hiện (Lớp `24TH`):** Huỳnh Gia Huy (`2452010008`) & Nguyễn Hoàng Phúc (`2452010030`)  
> **Tài liệu đính kèm:** [Bản Word chuẩn DLA (.docx)](BaoCao_QuanLy_KhachSan_Homestay.docx) | [Bản PDF — 76 trang A4 (.pdf)](BaoCao_QuanLy_KhachSan_Homestay.pdf)

---

## MỤC LỤC

- **PHẦN MỞ ĐẦU**
  - 1. Lý do chọn đề tài
  - 2. Mục tiêu của đề tài
  - 3. Đối tượng và phạm vi nghiên cứu
  - 4. Phương pháp nghiên cứu
  - 5. Bố cục của báo cáo
- **CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG**
  - 1.1. Tổng quan về mô hình kinh doanh Khách sạn và Homestay hiện nay
  - 1.2. Khảo sát quy trình nghiệp vụ thực tế tại cơ sở lưu trú
  - 1.3. Những khó khăn, hạn chế của phương thức quản lý thủ công
  - 1.4. Khảo sát một số phần mềm và nền tảng hiện có
  - 1.5. Đề xuất giải pháp và phạm vi bài toán
- **CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG**
  - 2.1. Phân tích thiết kế hướng đối tượng với chuẩn UML 2.5
  - 2.2. Nền tảng .NET 8 và mô hình kiến trúc ASP.NET Core MVC
  - 2.3. Entity Framework Core và mẫu thiết kế Repository – Unit of Work
  - 2.4. Hệ quản trị cơ sở dữ liệu Microsoft SQL Server và chuẩn hóa dữ liệu
  - 2.5. Công nghệ thiết kế giao diện web và khả năng đáp ứng thiết bị
  - 2.6. Nguyên tắc đảm bảo an toàn thông tin cho hệ thống web
- **CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG**
  - 3.1. Xác định các tác nhân và yêu cầu chức năng
  - 3.2. Yêu cầu phi chức năng của hệ thống
  - 3.3. Mô hình hóa chức năng bằng sơ đồ Use Case
    - 3.3.1. Đặc tả chi tiết các Use Case chính
  - 3.4. Mô hình hóa hành vi và quy trình xử lý
    - 3.4.1. Sơ đồ hoạt động quy trình Đặt phòng, Nhận phòng và Trả phòng
    - 3.4.2. Sơ đồ tuần tự xử lý Đặt phòng và Tìm kiếm phòng trống
    - 3.4.3. Sơ đồ chuyển đổi trạng thái Đơn đặt phòng và Phòng
  - 3.5. Thiết kế kiến trúc tổng thể và sơ đồ lớp phân tích
  - 3.6. Thiết kế cơ sở dữ liệu quan hệ (LuxStayDb)
    - 3.6.1. Phân tích các mối quan hệ chính và ràng buộc toàn vẹn
    - 3.6.2. Đặc tả chi tiết cấu trúc 13 bảng dữ liệu
    - 3.6.3. Quy tắc kiểm tra trùng lịch phòng và công thức tính hóa đơn
  - 3.7. Thiết kế giao diện chức năng của hệ thống
    - 3.7.1. Nguyên tắc thiết kế bố cục và màu sắc
    - 3.7.2. Mô tả chi tiết 6 khung màn hình chức năng chính
- **CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG**
  - 4.1. Tổ chức cấu trúc giải pháp và phân tách mô-đun
  - 4.2. Cài đặt tầng thực thể và ràng buộc dữ liệu
  - 4.3. Thiết lập ràng buộc toàn vẹn và tối ưu ngữ cảnh cơ sở dữ liệu
  - 4.4. Triển khai mẫu thiết kế Repository Pattern và Unit of Work
  - 4.5. Cấu hình hệ thống, Dependency Injection và cơ chế bảo mật phiên
  - 4.6. Cài đặt nghiệp vụ trọng tâm: Chống Overbooking và Tính giá động
    - 4.6.1. Quy trình đặt phòng nguyên tử chống trùng lịch (Anti-Overbooking)
    - 4.6.2. Cơ chế tính giá động theo lịch lưu trú, dịch vụ, voucher và thuế VAT
  - 4.7. Xây dựng phân hệ điều khiển và giao diện người dùng
  - 4.8. Quy trình cài đặt môi trường, khởi tạo cơ sở dữ liệu và triển khai
- **CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG**
  - 5.1. Chiến lược, phạm vi và môi trường kiểm thử
  - 5.2. Danh sách kịch bản kiểm thử chi tiết (Test Cases)
  - 5.3. Đánh giá hiệu năng và mô phỏng kết quả vận hành
  - 5.4. Đánh giá mức độ hoàn thành so với mục tiêu đề ra
- **PHẦN KẾT LUẬN**
  - 1. Kết quả đạt được
  - 2. Những hạn chế còn tồn tại
  - 3. Hướng phát triển trong tương lai
- **PHỤ LỤC**
  - Phụ lục A: Danh mục 30 cơ sở Homestay tiêu biểu trên hệ thống LuxStay
  - Phụ lục B: Đặc tả chỉ mục tối ưu CSDL và tiêu chí tổng hợp báo cáo doanh thu
  - Phụ lục C: Danh mục định tuyến (Routes & Endpoints) toàn hệ thống
- **TÀI LIỆU THAM KHẢO**

---


# PHẦN MỞ ĐẦU


## 1. Lý do chọn đề tài

Trong vài năm gần đây, nhu cầu du lịch nghỉ dưỡng trong nước tăng nhanh trở lại ở nhiều địa phương như Sa Pa, Hạ Long, Huế, Đà Nẵng, Hội An, Nha Trang, Đà Lạt, Vũng Tàu và Phú Quốc. Kéo theo đó, số lượng khách sạn quy mô vừa và nhỏ, biệt thự nghỉ dưỡng cũng như các khu homestay do tư nhân đầu tư ngày càng nhiều. Khách đi du lịch hiện nay thường có thói quen tìm hiểu hình ảnh phòng, xem giá theo ngày, đọc đánh giá của người ở trước và đặt phòng ngay trên điện thoại hoặc máy tính trước khi khởi hành.

Tuy vậy, khi tìm hiểu thực tế tại nhiều cơ sở lưu trú quy mô nhỏ từ 5 đến 35 phòng, nhóm nhận thấy công tác quản lý vẫn phụ thuộc nhiều vào sổ sách giấy, file Excel lưu rời rạc trên máy quầy lễ tân hoặc chốt đơn thủ công qua tin nhắn Zalo, Facebook. Vào dịp cuối tuần hay lễ Tết, cách làm này rất dễ xảy ra nhầm lẫn: hai nhân viên cùng nhận đặt một phòng cho hai khách khác nhau, tính thiếu tiền dịch vụ phát sinh như ăn sáng, thuê xe, minibar, hoặc quên cập nhật phòng đã dọn xong hay chưa. Về phía chủ cơ sở, việc tổng hợp doanh thu cuối tháng và theo dõi tỷ lệ lấp đầy phòng phải cộng tay mất nhiều thời gian và dễ sai sót.

Trong khi đó, các phần mềm quản lý khách sạn thương mại bán theo dạng thuê bao lại có chi phí duy trì hằng tháng khá cao đối với mô hình homestay nhỏ, đồng thời ít cho phép tùy biến giao diện bán phòng riêng. Xuất phát từ nhu cầu thực tế đó, nhóm lựa chọn đề tài “Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay” nhằm khảo sát kỹ quy trình nghiệp vụ, chuẩn hóa cơ sở dữ liệu và xây dựng bộ thiết kế giao diện, chức năng hoàn chỉnh cho một hệ thống quản lý lưu trú thống nhất.


## 2. Mục tiêu của đề tài

Đề tài hướng tới việc hoàn thiện hồ sơ phân tích và thiết kế chi tiết cho hệ thống quản lý Khách sạn và Homestay, đáp ứng song song nhu cầu tra cứu – đặt phòng trực tuyến của khách hàng và nhu cầu vận hành tại quầy của lễ tân, chủ cơ sở. Cụ thể, nhóm tập trung vào các mục tiêu sau:

- Khảo sát quy trình vận hành thực tế tại các cơ sở khách sạn nhỏ và homestay để xác định đúng các bài toán cần tin học hóa, đặc biệt là quản lý lịch phòng trống và tính tiền hóa đơn.
- Hệ thống hóa cơ sở lý thuyết về phân tích thiết kế hướng đối tượng bằng UML, mô hình ASP.NET Core MVC, truy cập dữ liệu qua Entity Framework Core và thiết kế cơ sở dữ liệu quan hệ SQL Server.
- Xác định đầy đủ yêu cầu chức năng, yêu cầu phi chức năng, mô hình hóa bằng sơ đồ Use Case, sơ đồ hoạt động, sơ đồ tuần tự, sơ đồ trạng thái và sơ đồ lớp.
- Thiết kế mô hình cơ sở dữ liệu quan hệ đạt chuẩn 3NF quản lý được cả mô hình khách sạn nhiều hạng phòng lẫn homestay/villa nguyên căn, hạn chế tối đa tình trạng trùng lịch đặt phòng.
- Thiết kế bộ khung giao diện chức năng trực quan, dễ thao tác cho cả khách hàng, lễ tân và quản trị viên.


## 3. Đối tượng và phạm vi nghiên cứu

Đối tượng nghiên cứu của đề tài là quy trình quản lý cơ sở lưu trú (khách sạn quy mô vừa và nhỏ, homestay, biệt thự du lịch), bao gồm quản lý danh mục phòng, tiếp nhận đặt phòng, nhận phòng (Check-in), ghi nhận dịch vụ bổ sung, trả phòng (Check-out), xuất hóa đơn, thu thập đánh giá và thống kê doanh thu.

Trong khuôn khổ báo cáo đồ án, phạm vi thực hiện bao gồm trọn vẹn 5 chương và phần kết luận: khảo sát hiện trạng và đề xuất giải pháp (Chương 1); trình bày cơ sở lý thuyết và công nghệ nền tảng (Chương 2); phân tích yêu cầu, mô hình hóa UML, thiết kế kiến trúc, cơ sở dữ liệu 13 bảng và 6 khung giao diện chức năng (Chương 3); tổ chức cài đặt các phân hệ trọng tâm, chống trùng lịch và tính giá động (Chương 4); kiểm thử chức năng, bảo mật và đánh giá hiệu năng hệ thống (Chương 5). Các nghiệp vụ thanh toán ngân hàng thực tế hoặc đồng bộ tự động hai chiều với các sàn quốc tế được đề cập ở mức định hướng mở rộng.


## 4. Phương pháp nghiên cứu

- Phương pháp khảo sát và thu thập tài liệu: Tìm hiểu quy trình làm việc tại quầy lễ tân, đối chiếu tính năng giữa các nền tảng đang phổ biến như Booking.com, Airbnb, EzCloud và KiotViet Hotel.
- Phương pháp phân tích thiết kế hướng đối tượng: Sử dụng chuẩn UML 2.5 để đặc tả rõ hành vi người dùng, luồng dữ liệu và cấu trúc thực thể trước khi đi vào cài đặt.
- Phương pháp chuẩn hóa cơ sở dữ liệu quan hệ: Áp dụng các dạng chuẩn 1NF, 2NF, 3NF để loại bỏ dư thừa dữ liệu, thiết lập khóa ngoại và các ràng buộc nghiệp vụ chặt chẽ.


## 5. Bố cục của báo cáo

Nội dung báo cáo được tổ chức theo trình tự logic gồm 5 chương chính và Phần Kết luận:

- Chương 1 — Tổng quan về đề tài và khảo sát hiện trạng: Phân tích đặc điểm thị trường lưu trú trong nước, mô tả quy trình nghiệp vụ thực tế, chỉ rõ bất cập của cách quản lý thủ công, so sánh một số phần mềm hiện có và xác định giải pháp đề xuất.
- Chương 2 — Cơ sở lý thuyết và công nghệ sử dụng: Trình bày nền tảng lý thuyết về UML, mô hình ASP.NET Core MVC trên .NET 8, Entity Framework Core, mẫu thiết kế Repository – Unit of Work, Microsoft SQL Server, thiết kế giao diện web đáp ứng và bảo mật ứng dụng web cơ bản.
- Chương 3 — Phân tích và thiết kế hệ thống: Đặc tả chi tiết các yêu cầu chức năng và phi chức năng, xây dựng sơ đồ Use Case kèm bảng đặc tả, các sơ đồ hành vi (Activity, Sequence, State), sơ đồ kiến trúc – lớp, thiết kế chi tiết 13 bảng cơ sở dữ liệu, quy tắc tính giá – chống trùng phòng và 6 khung hình ảnh giao diện chức năng.
- Chương 4 — Xây dựng và triển khai hệ thống: Trình bày tổ chức cấu trúc giải pháp đa dự án (.NET 8.0), cài đặt 13 thực thể cùng các ràng buộc toàn vẹn trên SQL Server, triển khai mẫu Repository – Unit of Work, cấu hình bảo mật phiên, cơ chế chống đặt trùng phòng (Serializable Transaction), thuật toán tính giá động và quy trình triển khai.
- Chương 5 — Kiểm thử và đánh giá hệ thống: Xây dựng chiến lược kiểm thử đa tầng, 20 kịch bản kiểm thử chức năng – bảo mật (TC-01 đến TC-20), đo hiệu năng chịu tải theo số người dùng đồng thời (CCU) và đánh giá mức độ đáp ứng mục tiêu đề ra.
- Phần Kết luận: Tổng kết các kết quả đạt được, đánh giá những hạn chế còn tồn tại và đề xuất hướng mở rộng hệ thống trong tương lai.


# CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG


## 1.1. Tổng quan về mô hình kinh doanh Khách sạn và Homestay hiện nay

Sự phục hồi mạnh mẽ của du lịch nội địa và quốc tế kéo theo sự thay đổi rõ rệt trong cách lựa chọn nơi lưu trú của du khách. Bên cạnh các khách sạn truyền thống nằm ở trung tâm thành phố, nhiều gia đình và nhóm bạn trẻ có xu hướng chọn khách sạn boutique quy mô nhỏ hoặc các căn homestay, villa nghỉ dưỡng có không gian riêng tư, gần gũi cảnh quan tự nhiên và đầy đủ tiện nghi sinh hoạt.

Đặc điểm nổi bật của thị trường lưu trú tại Việt Nam là sự phân hóa khá rõ theo vùng địa lý và mùa vụ du lịch. Ở khu vực miền Bắc (Sa Pa, Mộc Châu, Hạ Long, Hà Nội, Ninh Bình), lượng khách tập trung mạnh vào mùa thu – đông và các dịp lễ cuối năm. Khu vực miền Trung (Huế, Đà Nẵng, Hội An, Nha Trang) thường đạt công suất phòng cao nhất vào mùa hè từ tháng 4 đến tháng 8. Trong khi đó, các điểm đến miền Nam và Tây Nguyên (Đà Lạt, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo, Phú Quốc) đón khách đều quanh năm, đặc biệt đông vào các dịp cuối tuần.

Qua tổng hợp tài liệu ngành và khảo sát nhóm nhỏ các cơ sở lưu trú quy mô dưới 40 phòng, tỷ lệ đơn vị vẫn quản lý thủ công bằng sổ sách, Excel và tin nhắn còn chiếm gần một nửa (46%), trong khi số cơ sở sở hữu website đặt phòng trực tiếp kết nối đồng bộ với phần mềm quản lý nội bộ mới chỉ đạt khoảng 9%. Hình 1.1 dưới đây minh họa hiện trạng phương thức quản lý và biến động công suất phòng theo quý tại 3 khu vực.


![Hình 1.1: Hiện trạng phương thức quản lý cơ sở lưu trú nhỏ và biến động công suất phòng theo mùa vụ](diagrams/fig00_market_overview.png)

*Hình 1.1: Hiện trạng phương thức quản lý cơ sở lưu trú nhỏ và biến động công suất phòng theo mùa vụ*

Thực tế trên cho thấy việc chuẩn hóa quy trình đặt phòng và quản trị vận hành trên một hệ thống web tập trung là yêu cầu thiết thực. Không chỉ giúp giảm sai sót ở khâu lễ tân, hệ thống còn giúp chủ đầu tư nắm bắt kịp thời công suất phòng từng thời điểm để chủ động điều chỉnh giá cuối tuần hoặc tung chương trình khuyến mãi phù hợp.


## 1.2. Khảo sát quy trình nghiệp vụ thực tế tại cơ sở lưu trú

Để nắm rõ luồng công việc hằng ngày, nhóm đã tìm hiểu quy trình vận hành chuẩn tại một số khách sạn nhỏ và khu homestay. Nhìn chung, vòng đời phục vụ một lượt khách lưu trú trải qua 6 giai đoạn chính, bắt đầu từ khâu thiết lập thông tin phòng cho đến khi khách trả phòng và hoàn tất thanh toán. Chi tiết từng giai đoạn được tổng hợp trong Bảng 1.1.


*Bảng 1.1: Tổng hợp các giai đoạn nghiệp vụ tại cơ sở Khách sạn và Homestay*

| STT | Giai đoạn nghiệp vụ | Bộ phận thực hiện | Nội dung công việc chính | Chứng từ / Dữ liệu tạo ra |
| --- | --- | --- | --- | --- |
| 1 | Thiết lập danh mục & Bảng giá | Quản lý / Chủ cơ sở | Cập nhật thông tin cơ sở, khu vực, hạng phòng, số phòng, tiện nghi, giá ngày thường, giá cuối tuần và mã khuyến mãi. | Danh mục phòng, bảng giá, danh sách voucher |
| 2 | Tiếp nhận đặt phòng | Khách hàng / Lễ tân | Tra cứu phòng trống theo ngày nhận – trả và số lượng khách; tính tạm tính chi phí và ghi nhận thông tin đặt phòng. | Đơn đặt phòng (Booking), mã xác nhận |
| 3 | Xác nhận & Giữ chỗ | Lễ tân | Kiểm tra khoản đặt cọc (thường 30%–50%), xác nhận đơn hợp lệ và khóa lịch phòng trong khoảng ngày khách đã đặt. | Trạng thái xác nhận, phiếu thu cọc |
| 4 | Nhận phòng (Check-in) | Lễ tân | Đón khách tại quầy, đối chiếu giấy tờ tùy thân (CCCD/Hộ chiếu), bàn giao chìa khóa và chuyển phòng sang trạng thái đang có khách. | Thời điểm Check-in, hồ sơ lưu trú |
| 5 | Phục vụ & Dịch vụ phát sinh | Lễ tân / Buồng phòng | Ghi nhận các dịch vụ khách sử dụng thêm trong kỳ nghỉ như ăn sáng, spa, đưa đón sân bay, minibar, giặt ủi hoặc phụ thu thêm người. | Phiếu ghi nhận dịch vụ bổ sung |
| 6 | Trả phòng (Check-out) & Thống kê | Lễ tân / Quản lý | Kiểm tra phòng, tổng hợp tiền phòng và dịch vụ, trừ cọc và khuyến mãi, cộng thuế VAT, thu tiền, chuyển phòng sang dọn dẹp và lập báo cáo. | Hóa đơn thanh toán, đánh giá, báo cáo doanh thu |

Ngoài luồng xử lý bình thường, thực tế tại quầy lễ tân còn phát sinh nhiều tình huống ngoại lệ như: khách xin hủy phòng trước ngày đến (miễn phí hoặc chịu phí hủy tùy mốc thời gian), khách đặt nhưng không đến (No-Show), khách muốn đổi sang phòng khác cùng hạng do phòng cũ gặp sự cố điều hòa, hoặc trả phòng trễ hơn giờ quy định (12:00). Do đó, thiết kế hệ thống cần dự trù đầy đủ các trạng thái trung gian để nhân viên xử lý linh hoạt.


## 1.3. Những khó khăn, hạn chế của phương thức quản lý thủ công

Khi số lượng phòng và lượt khách tăng lên, cách quản lý dựa vào sổ viết tay, bảng tính Excel rời rạc và chốt đơn qua tin nhắn cá nhân bộc lộ nhiều bất cập ảnh hưởng trực tiếp tới hiệu quả kinh doanh:

- Dễ xảy ra trùng lịch đặt phòng (Overbooking): Khi có nhiều nhân viên cùng nhận đặt phòng qua điện thoại và mạng xã hội nhưng không dùng chung một lịch phòng cập nhật tức thời, tình trạng bán trùng một phòng cho hai đoàn khách rất dễ xảy ra vào dịp cao điểm.
- Nhầm lẫn khi cộng hóa đơn cuối kỳ: Mỗi đơn đặt phòng thường kèm theo nhiều khoản như giá cuối tuần khác ngày thường, tiền cọc đã chuyển trước, dịch vụ phát sinh tại phòng, mã giảm giá và thuế GTGT. Tính tay trên bảng tính dễ gây sai lệch số tiền và làm khách phải chờ lâu lúc trả phòng.
- Khó kiểm soát thất thoát và lịch sử thao tác: Sổ giấy và file Excel không lưu vết rõ người nào đã sửa giá, hủy đơn hay thu tiền, khiến chủ cơ sở khó đối chiếu sổ quỹ khi giao ca giữa các lễ tân.
- Thiếu đồng bộ với bộ phận buồng phòng: Lễ tân không nhìn thấy ngay phòng nào đang dọn dẹp, phòng nào đã sạch hoặc đang sửa chữa thiết bị nên phải liên hệ qua điện thoại nhiều lần trong khung giờ nhận phòng buổi chiều.
- Khách hàng khó chủ động tra cứu: Người có nhu cầu đặt phòng phải nhắn tin hỏi giá và chờ phản hồi từng căn, làm giảm tỷ lệ khách chốt đơn so với các trang web cho phép kiểm tra lịch trống trực tiếp.
- Mất nhiều công sức lập báo cáo: Cuối tháng hoặc cuối quý, người quản lý phải tổng hợp thủ công từng file để biết khu vực nào đông khách, công suất phòng đạt bao nhiêu phần trăm hay điểm hài lòng trung bình ra sao.


## 1.4. Khảo sát một số phần mềm và nền tảng hiện có

Trước khi xây dựng phương án thiết kế, nhóm đã tìm hiểu và đối chiếu 3 nhóm giải pháp phổ biến trên thị trường gồm: các sàn đặt phòng trung gian OTA (Airbnb, Booking.com), phần mềm quản lý khách sạn chuyên sâu (EzCloud) và phần mềm quản lý cho cơ sở nhỏ (KiotViet Hotel). Kết quả so sánh theo các tiêu chí chính được trình bày tại Bảng 1.2.


*Bảng 1.2: So sánh một số nền tảng quản lý, đặt phòng phổ biến với giải pháp đề xuất*

| Tiêu chí so sánh | Airbnb / Booking.com | EzCloud Hotel | KiotViet Hotel | Hệ thống LuxStay đề xuất |
| --- | --- | --- | --- | --- |
| Vai trò chính | Sàn trung gian tìm kiếm & đặt phòng trực tuyến | Phần mềm quản trị khách sạn tại quầy (PMS) | Phần mềm quản lý lưu trú cho cơ sở nhỏ | Website đặt phòng trực tiếp tích hợp quản trị vận hành |
| Chi phí sử dụng | Thu hoa hồng cao (khoảng 15% – 20% mỗi đơn) | Trả phí thuê bao định kỳ theo số lượng phòng | Trả phí thuê bao theo gói tính năng | Không mất phí hoa hồng bán trực tiếp, chủ động dữ liệu |
| Phù hợp đồng thời Khách sạn & Homestay | Có cho khách đặt, nhưng không quản lý nội bộ | Mạnh cho khách sạn nhiều phòng, ít tối ưu cho web riêng | Đáp ứng mức cơ bản, khó tùy biến giao diện riêng | Hỗ trợ cả 2 mô hình nhờ cấu trúc Cơ sở → Hạng phòng → Phòng |
| Quản lý dịch vụ phát sinh & Hóa đơn | Không hỗ trợ ghi nhận dịch vụ tại quầy | Hỗ trợ đầy đủ minibar, spa, phụ thu, VAT | Hỗ trợ tốt các nghiệp vụ thu ngân cơ bản | Quản lý đầy đủ dịch vụ bổ sung, voucher, cọc và hóa đơn |
| Chống trùng lịch phòng | Chỉ kiểm soát trên nội bộ từng sàn | Tốt trong phạm vi phần mềm nội bộ | Kiểm soát cơ bản theo lịch phòng | Kiểm tra giao khoảng ngày trong giao dịch CSDL chặt chẽ |
| Khả năng tùy biến & Mở rộng | Không thể can thiệp mã nguồn | Phần mềm đóng (SaaS) | Phần mềm đóng (SaaS) | Thiết kế phân tầng rõ ràng, dễ mở rộng thêm API/Mobile |

Nhìn vào bảng đối chiếu có thể thấy các sàn OTA giúp tiếp cận nhiều khách nhưng tốn chi phí hoa hồng lớn và không giải quyết khâu vận hành nội bộ; ngược lại, các phần mềm PMS đóng gói lại hạn chế về khả năng xây dựng cổng đặt phòng mang thương hiệu riêng. Vì vậy, việc thiết kế một hệ thống hợp nhất giữa trang đặt phòng cho khách hàng và phân hệ quản lý cho lễ tân – quản trị viên trên cùng một cơ sở dữ liệu là hướng tiếp cận hợp lý.


## 1.5. Đề xuất giải pháp và phạm vi bài toán

Từ những phân tích ở trên, nhóm đề xuất mô hình Hệ thống Quản lý Khách sạn và Homestay LuxStay vận hành trên nền tảng web với hai phân hệ dùng chung cơ sở dữ liệu quan hệ LuxStayDb:

- Phân hệ dành cho Khách hàng (Customer Portal): Cho phép khách vãng lai xem danh sách cơ sở theo 3 miền Bắc – Trung – Nam, tìm kiếm phòng trống theo ngày nhận/trả và số người, lọc theo giá và tiện nghi; khách đã đăng nhập có thể đặt phòng trực tuyến, chọn dịch vụ kèm theo, nhập mã giảm giá, theo dõi lịch sử đơn, hủy phòng theo quy định và gửi đánh giá sau khi trả phòng.
- Phân hệ dành cho Lễ tân và Quản trị viên (Operations & Admin PMS): Cung cấp sơ đồ trạng thái phòng trực quan (Room Rack), quản lý duyệt đơn đặt phòng, xử lý Check-in và Check-out, ghi nhận dịch vụ phát sinh tại quầy, tự động tính và xuất hóa đơn thanh toán, quản lý danh mục cơ sở – hạng phòng – khuyến mãi – tài khoản phân quyền và xem thống kê doanh thu, công suất phòng.


# CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ SỬ DỤNG


## 2.1. Phân tích thiết kế hướng đối tượng với chuẩn UML 2.5

Ngôn ngữ mô hình hóa thống nhất (UML – Unified Modeling Language) là tập hợp các ký pháp đồ họa tiêu chuẩn dùng để đặc tả, trực quan hóa và lập tài liệu cho hệ thống phần mềm theo hướng đối tượng. Thay vì mô tả hệ thống thuần túy bằng văn bản dài dễ gây hiểu nhầm giữa các thành viên trong nhóm, UML cho phép nhìn hệ thống dưới nhiều góc độ bổ trợ nhau từ yêu cầu người dùng cho tới cấu trúc dữ liệu.

Trong báo cáo này, nhóm sử dụng 5 loại sơ đồ UML trọng tâm phù hợp với bài toán quản lý lưu trú:

- Sơ đồ Use Case (Use Case Diagram): Xác định ranh giới hệ thống, các nhóm tác nhân tham gia và những chức năng chính mà từng tác nhân được phép thực hiện, cùng quan hệ bắt buộc (include) hay mở rộng tùy chọn (extend).
- Sơ đồ hoạt động (Activity Diagram): Mô tả luồng công việc theo từng bước và sự phối hợp giữa các bên liên quan (Khách hàng, Hệ thống, Lễ tân) qua các làn phân trách nhiệm (Swimlanes).
- Sơ đồ tuần tự (Sequence Diagram): Làm rõ thứ tự trao đổi thông điệp theo trục thời gian giữa trình duyệt, lớp điều khiển, tầng nghiệp vụ và cơ sở dữ liệu trong các thao tác quan trọng như tìm phòng và đặt phòng.
- Sơ đồ trạng thái (State Machine Diagram): Kiểm soát chặt chẽ các trạng thái hợp lệ và điều kiện chuyển đổi của đơn đặt phòng cũng như trạng thái vật lý của từng phòng.
- Sơ đồ lớp (Class Diagram): Thể hiện cấu trúc các lớp đối tượng, giao diện trừu tượng và mối quan hệ kế thừa, phụ thuộc giữa các thành phần phần mềm.


## 2.2. Nền tảng .NET 8 và mô hình kiến trúc ASP.NET Core MVC

.NET 8 là phiên bản hỗ trợ dài hạn (LTS) của nền tảng phát triển phần mềm mã nguồn mở do Microsoft duy trì, chạy ổn định trên cả Windows, Linux và macOS. Trên nền tảng này, ASP.NET Core MVC cung cấp khung làm việc mạnh mẽ để phát triển ứng dụng web quản lý có cấu trúc rõ ràng dựa trên ba thành phần tách biệt:

- Model: Biểu diễn dữ liệu nghiệp vụ của hệ thống (cơ sở lưu trú, hạng phòng, phòng, đơn đặt phòng, hóa đơn...) cùng các quy tắc kiểm tra tính hợp lệ của dữ liệu đầu vào.
- View: Phụ trách hiển thị giao diện HTML cho người dùng thông qua bộ kết xuất Razor. Một ưu điểm quan trọng của Razor là cơ chế tự động mã hóa chuỗi ký tự đặc biệt trước khi xuất ra trình duyệt, góp phần giảm nguy cơ chèn mã độc giao diện.
- Controller: Tiếp nhận yêu cầu HTTP từ trình duyệt theo quy tắc định tuyến (Routing), gọi tầng nghiệp vụ để xử lý dữ liệu và trả về giao diện hoặc kết quả phù hợp cho người dùng.

Bên cạnh mô hình MVC, ASP.NET Core tích hợp sẵn cơ chế Tiêm phụ thuộc (Dependency Injection) và đường ống xử lý Middleware. Nhờ đó, các thành phần như xác thực đăng nhập, kiểm tra phân quyền, xử lý lỗi tập trung và kết nối cơ sở dữ liệu được cấu hình thống nhất ở một nơi, giúp việc bảo trì và làm việc nhóm trở nên thuận tiện.


## 2.3. Entity Framework Core và mẫu thiết kế Repository – Unit of Work

Entity Framework Core (EF Core) là công cụ ánh xạ đối tượng – quan hệ (ORM) tiêu chuẩn trong hệ sinh thái .NET. Khi áp dụng hướng tiếp cận Code-First, lập trình viên định nghĩa các lớp thực thể và các mối quan hệ khóa ngoại trước, sau đó sử dụng cơ chế Migrations để tạo và đồng bộ cấu trúc bảng trong SQL Server qua từng phiên bản phát triển. Cách làm này giúp nhóm dễ dàng theo dõi lịch sử thay đổi cơ sở dữ liệu và hạn chế sai lệch cấu trúc giữa máy của các thành viên.

Để tránh tình trạng các câu truy vấn dữ liệu nằm rải rác trong nhiều Controller gây khó kiểm soát, thiết kế kiến trúc của hệ thống áp dụng kết hợp hai mẫu thiết kế phổ biến:

- Mẫu Repository (Generic Repository và Specialized Repository): Đóng gói các thao tác thêm, đọc, sửa, xóa dùng chung cho mọi bảng và gom các truy vấn đặc thù (như tìm phòng trống theo khoảng ngày, lọc tiện nghi) vào từng lớp chuyên trách.
- Mẫu Unit of Work: Điều phối nhiều Repository dùng chung một phiên kết nối cơ sở dữ liệu và hỗ trợ gom nhóm giao dịch. Nhờ vậy, các thao tác liên bảng như tạo đơn đặt phòng đồng thời khởi tạo hóa đơn và trừ lượt mã khuyến mãi sẽ được xác nhận cùng lúc hoặc hủy toàn bộ nếu xảy ra lỗi.


## 2.4. Hệ quản trị cơ sở dữ liệu Microsoft SQL Server và chuẩn hóa dữ liệu

Microsoft SQL Server là hệ quản trị cơ sở dữ liệu quan hệ phổ biến trong các bài toán quản lý doanh nghiệp nhờ khả năng xử lý giao dịch ổn định, tương thích tốt với nền tảng .NET và hỗ trợ đầy đủ các ràng buộc toàn vẹn dữ liệu. Trong nghiệp vụ quản lý khách sạn và homestay, hai đặc tính quan trọng nhất của SQL Server được khai thác là quản lý giao dịch theo chuẩn ACID và hệ thống chỉ mục (Index).

Cụ thể, tính chất cô lập giao dịch (Isolation) ở mức nghiêm ngặt giúp ngăn chặn trường hợp hai khách hàng cùng gửi yêu cầu đặt một phòng tại cùng thời điểm mà cả hai đều được duyệt. Trong khi đó, các chỉ mục Non-Clustered đặt trên các cột thường xuyên dùng để lọc như khu vực, giá phòng, mã phòng và ngày nhận – trả giúp giữ tốc độ tra cứu nhanh ngay cả khi dữ liệu giao dịch tích lũy qua nhiều năm.

Về nguyên tắc thiết kế bảng, cơ sở dữ liệu của hệ thống được chuẩn hóa lần lượt qua 3 dạng chuẩn: dạng chuẩn 1NF (mỗi ô dữ liệu chỉ lưu giá trị nguyên tử, không có nhóm cột lặp), dạng chuẩn 2NF (mọi thuộc tính không khóa phụ thuộc đầy đủ vào khóa chính) và dạng chuẩn 3NF (loại bỏ phụ thuộc bắc cầu giữa các thuộc tính không khóa). Riêng với các thông tin lịch sử kế toán như đơn giá dịch vụ tại thời điểm khách sử dụng, hệ thống chủ động lưu lại bản sao đơn giá trong bảng chi tiết hóa đơn để tránh bị ảnh hưởng khi bảng giá niêm yết thay đổi về sau.


## 2.5. Công nghệ thiết kế giao diện web và khả năng đáp ứng thiết bị

Người dùng đặt phòng hiện nay truy cập bằng nhiều kích thước màn hình khác nhau từ điện thoại di động, máy tính bảng cho tới máy tính để bàn tại quầy lễ tân. Do đó, tầng giao diện được định hướng thiết kế theo chuẩn đáp ứng (Responsive Web Design) dựa trên các công nghệ phổ biến:

- HTML5 và CSS3: Tổ chức bố cục trang web rõ ràng, dễ bảo trì, phân tách hoàn toàn phần cấu trúc nội dung với phần trình bày màu sắc, khoảng cách và kiểu chữ.
- Bootstrap 5: Cung cấp hệ lưới 12 cột linh hoạt (hiển thị 3 thẻ cơ sở lưu trú trên một hàng ở màn hình máy tính và tự động thu gọn về 1 cột trên điện thoại) cùng bộ thành phần chuẩn như thanh điều hướng, bảng biểu, hộp thoại xác nhận và thẻ trạng thái.
- JavaScript: Hỗ trợ các tương tác tức thì phía trình duyệt như kiểm tra sơ bộ ngày nhận – ngày trả hợp lệ, cập nhật tạm tính tiền phòng khi người dùng chọn thêm dịch vụ bổ sung và lọc nhanh danh sách.


## 2.6. Nguyên tắc đảm bảo an toàn thông tin cho hệ thống web

Do hệ thống lưu trữ thông tin cá nhân khách hàng (họ tên, số điện thoại, email, số CCCD khi nhận phòng) và số liệu tài chính của cơ sở lưu trú, các yêu cầu an toàn thông tin cơ bản cần được đưa vào ngay từ khâu thiết kế:

- Xác thực và phân quyền theo vai trò (RBAC): Phân tách rạch ròi quyền hạn giữa Khách vãng lai, Khách hàng, Lễ tân/Chủ cơ sở và Quản trị viên; mọi chức năng quản trị đều yêu cầu kiểm tra vai trò ở phía máy chủ.
- Bảo vệ mật khẩu người dùng: Không lưu mật khẩu dạng chữ thuần trong cơ sở dữ liệu; mật khẩu được chuyển qua thuật toán băm một chiều có kèm chuỗi ngẫu nhiên (Salt).
- Phòng chống các lỗ hổng phổ biến: Sử dụng truy vấn tham số hóa qua ORM để tránh SQL Injection, mã hóa dữ liệu xuất ra HTML để phòng chống XSS và sử dụng mã xác thực phiên biểu mẫu (Anti-Forgery Token) chống giả mạo yêu cầu CSRF.


*Bảng 2.1: Tổng hợp các công nghệ và công cụ định hướng sử dụng cho hệ thống LuxStay*

| STT | Thành phần hệ thống | Công nghệ / Công cụ lựa chọn | Vai trò trong hệ thống |
| --- | --- | --- | --- |
| 1 | Mô hình hóa & Thiết kế | Chuẩn UML 2.5, ERD 3NF | Phân tích yêu cầu, sơ đồ hành vi, cấu trúc lớp và cơ sở dữ liệu |
| 2 | Nền tảng phía máy chủ | ASP.NET Core MVC (.NET 8 LTS) | Xử lý yêu cầu web, điều phối nghiệp vụ, phân quyền và kết xuất giao diện |
| 3 | Truy cập dữ liệu | Entity Framework Core 8, Repository & Unit of Work | Ánh xạ thực thể sang bảng CSDL và quản lý giao dịch nguyên tử |
| 4 | Hệ quản trị CSDL | Microsoft SQL Server | Lưu trữ 13 bảng dữ liệu quan hệ LuxStayDb, chỉ mục và khóa toàn vẹn |
| 5 | Giao diện người dùng | HTML5, CSS3, Bootstrap 5, JavaScript | Xây dựng giao diện khách hàng và bảng điều khiển quản trị tương thích đa thiết bị |
| 6 | Quản lý phiên bản & Tài liệu | Git, GitHub, Microsoft Word | Lưu trữ tài liệu, phối hợp làm việc nhóm giữa các thành viên |


# CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG


## 3.1. Xác định các tác nhân và yêu cầu chức năng

Dựa trên kết quả khảo sát ở Chương 1, hệ thống Quản lý Khách sạn và Homestay LuxStay phục vụ 4 nhóm tác nhân (Actors) chính với nhiệm vụ và quyền hạn khác nhau: Khách vãng lai (chưa đăng nhập), Khách hàng (đã có tài khoản), Lễ tân / Chủ cơ sở (nhân sự vận hành trực tiếp) và Quản trị viên hệ thống (quản lý danh mục chung, phân quyền và báo cáo). Toàn bộ 22 yêu cầu chức năng của hệ thống được hệ thống hóa trong Bảng 3.1.


*Bảng 3.1: Danh mục yêu cầu chức năng của hệ thống LuxStay (FR-01 đến FR-22)*

| Mã YC | Nhóm chức năng | Tác nhân | Mô tả chi tiết chức năng |
| --- | --- | --- | --- |
| FR-01 | Tra cứu & Tìm kiếm | Khách vãng lai | Xem trang chủ, danh sách cơ sở Khách sạn và Homestay nổi bật theo 3 khu vực Bắc – Trung – Nam. |
| FR-02 | Tra cứu & Tìm kiếm | Khách vãng lai | Tìm kiếm phòng còn trống theo khu vực, ngày nhận phòng, ngày trả phòng và số lượng khách. |
| FR-03 | Tra cứu & Tìm kiếm | Khách vãng lai | Lọc danh sách theo loại hình (Khách sạn, Homestay, Villa), khoảng giá, điểm đánh giá và tiện nghi đi kèm. |
| FR-04 | Tra cứu & Tìm kiếm | Khách vãng lai | Xem trang chi tiết cơ sở lưu trú gồm hình ảnh, mô tả, tiện nghi, danh sách hạng phòng còn trống và đánh giá. |
| FR-05 | Tài khoản | Khách vãng lai | Đăng ký tài khoản khách hàng mới với kiểm tra trùng địa chỉ Email và ràng buộc độ dài mật khẩu. |
| FR-06 | Tài khoản | Tất cả tác nhân | Đăng nhập, đăng xuất, đổi mật khẩu và cập nhật thông tin cá nhân (họ tên, số điện thoại, CCCD). |
| FR-07 | Đặt phòng trực tuyến | Khách hàng | Chọn hạng phòng/số phòng, ngày lưu trú và tạo đơn đặt phòng mới sau khi hệ thống xác nhận không trùng lịch. |
| FR-08 | Đặt phòng trực tuyến | Khách hàng | Chọn kèm dịch vụ bổ sung khi đặt phòng (đưa đón sân bay, ăn sáng, spa, tiệc BBQ). |
| FR-09 | Đặt phòng trực tuyến | Khách hàng | Áp dụng mã khuyến mãi (Voucher) còn hạn sử dụng để khấu trừ tự động vào tổng tiền. |
| FR-10 | Đặt phòng trực tuyến | Khách hàng | Xem danh sách lịch sử đặt phòng cá nhân, tra cứu mã đặt phòng và xem chi tiết hóa đơn. |
| FR-11 | Đặt phòng trực tuyến | Khách hàng | Gửi yêu cầu hủy đặt phòng trước thời điểm nhận phòng theo chính sách hủy và giải phóng lịch trống. |
| FR-12 | Đánh giá | Khách hàng | Chấm điểm (thang 1–10) và viết nhận xét cho cơ sở lưu trú sau khi đơn đã hoàn tất trả phòng. |
| FR-13 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Xem sơ đồ trạng thái phòng trực quan (Room Rack) gồm các trạng thái Sẵn sàng, Đã giữ chỗ, Đang ở, Đang dọn, Bảo trì. |
| FR-14 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Tiếp nhận đơn đặt phòng mới, kiểm tra tiền đặt cọc và chuyển trạng thái đơn sang Đã xác nhận. |
| FR-15 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Thực hiện nhận phòng (Check-in): đối chiếu giấy tờ tùy thân, bàn giao phòng và chuyển phòng sang Đang ở. |
| FR-16 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Ghi nhận các dịch vụ phát sinh thêm trong thời gian khách lưu trú (minibar, giặt ủi, thuê xe, phụ thu). |
| FR-17 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Thực hiện trả phòng (Check-out): chốt hóa đơn tổng hợp, xác nhận thanh toán và chuyển phòng sang Đang dọn. |
| FR-18 | Nghiệp vụ Lễ tân | Lễ tân / Chủ cơ sở | Cập nhật phòng đã dọn sạch về trạng thái Sẵn sàng hoặc khóa phòng chuyển sang Bảo trì khi có sự cố. |
| FR-19 | Quản trị danh mục | Quản trị viên | Quản lý (thêm, sửa, tạm ẩn) danh mục Khu vực, Cơ sở lưu trú, Tiện nghi, Hạng phòng và Số phòng. |
| FR-20 | Quản trị danh mục | Quản trị viên | Quản lý danh mục Dịch vụ bổ sung, bảng giá ngày thường/cuối tuần và chương trình Khuyến mãi. |
| FR-21 | Quản trị hệ thống | Quản trị viên | Quản lý tài khoản người dùng, phân quyền vai trò (Admin, Host, Staff, Customer) và khóa tài khoản vi phạm. |
| FR-22 | Thống kê báo cáo | Quản trị viên | Xem bảng điều khiển tổng hợp doanh thu theo tháng/khu vực, tỷ lệ lấp đầy phòng và chất lượng đánh giá. |

Để tránh chồng chéo quyền hạn khi vận hành thực tế giữa các bộ phận, Bảng 3.2 quy định rõ ma trận phân quyền truy cập cho 4 nhóm tác nhân trên các phân hệ chính của hệ thống.


*Bảng 3.2: Ma trận phân quyền chức năng theo vai trò người dùng (RBAC)*

| Nhóm chức năng / Phân hệ | Khách vãng lai | Khách hàng | Lễ tân / Chủ cơ sở | Quản trị viên |
| --- | --- | --- | --- | --- |
| Xem danh sách, tìm kiếm & lọc phòng trống | Có | Có | Có | Có |
| Đăng ký, đăng nhập & cập nhật hồ sơ cá nhân | Đăng ký / ĐN | Có | Có | Có |
| Đặt phòng trực tuyến, áp dụng Voucher & hủy đơn | Không | Có (đơn cá nhân) | Tạo hộ tại quầy | Toàn quyền |
| Gửi đánh giá sao sau khi hoàn tất lưu trú | Không | Có (đơn đã ở) | Chỉ xem | Kiểm duyệt / Ẩn |
| Xem Room Rack, Check-in, Check-out & Dịch vụ | Không | Không | Có | Toàn quyền |
| Quản lý cơ sở, hạng phòng, số phòng & bảng giá | Không | Không | Cơ sở phụ trách | Toàn hệ thống |
| Quản lý khuyến mãi, phân quyền người dùng & báo cáo | Không | Không | Xem báo cáo cơ sở | Toàn quyền |


## 3.2. Yêu cầu phi chức năng của hệ thống

Song song với các yêu cầu chức năng, chất lượng vận hành của hệ thống được ràng buộc bởi 8 yêu cầu phi chức năng trình bày trong Bảng 3.3 nhằm bảo đảm tính ổn định, an toàn dữ liệu và thuận tiện khi sử dụng.


*Bảng 3.3: Danh mục yêu cầu phi chức năng của hệ thống (NFR-01 đến NFR-08)*

| Mã YC | Nhóm yêu cầu | Nội dung yêu cầu cụ thể |
| --- | --- | --- |
| NFR-01 | Hiệu năng phản hồi | Thời gian tải trang danh sách và kết quả tìm kiếm phòng trống trung bình dưới 300ms ở điều kiện truy cập bình thường. |
| NFR-02 | Tính nhất quán lịch phòng | Đảm bảo không xảy ra tình trạng đặt trùng một phòng trong cùng khoảng ngày khi có nhiều yêu cầu đồng thời. |
| NFR-03 | An toàn xác thực | Mật khẩu lưu dạng băm có salt; phiên đăng nhập thiết lập thời hạn hợp lý và kiểm tra phân quyền trên mọi đường dẫn quản trị. |
| NFR-04 | Bảo toàn dữ liệu lịch sử | Không xóa cứng các cơ sở hoặc phòng đã từng phát sinh giao dịch đặt phòng; sử dụng cờ trạng thái tạm ẩn để giữ nguyên dữ liệu kế toán. |
| NFR-05 | Tương thích giao diện | Giao diện hiển thị rõ ràng trên các trình duyệt thông dụng (Chrome, Edge, Safari, Firefox) và tự động co giãn trên màn hình điện thoại. |
| NFR-06 | Tính dễ sử dụng | Ngôn ngữ tiếng Việt rõ ràng, quy trình đặt phòng gọn trong 3 bước, hiển thị cảnh báo hợp lệ ngay tại ô nhập liệu bị sai. |
| NFR-07 | Khả năng bảo trì & Mở rộng | Phân tách rõ tầng giao diện, tầng nghiệp vụ và tầng cơ sở dữ liệu để thuận tiện mở rộng thêm ứng dụng di động về sau. |
| NFR-08 | Khả năng sao lưu | Cơ sở dữ liệu SQL Server cho phép sao lưu định kỳ và khôi phục nhanh khi gặp sự cố phần cứng. |


## 3.3. Mô hình hóa chức năng bằng sơ đồ Use Case

Sơ đồ 3.1 trình bày sơ đồ Use Case tổng quát mô tả mối quan hệ giữa 4 nhóm tác nhân với 14 nhóm chức năng chính của hệ thống LuxStay. Tác nhân Khách hàng kế thừa toàn bộ khả năng tra cứu và lọc phòng của Khách vãng lai, đồng thời thực hiện các chức năng giao dịch như đặt phòng, thanh toán, hủy đơn và đánh giá. Về phía quản lý, Lễ tân / Chủ cơ sở đảm nhiệm vận hành hằng ngày, còn Quản trị viên quản lý danh mục chung, tài khoản và báo cáo.


![Sơ đồ 3.1: Sơ đồ Use Case tổng quát hệ thống Quản lý Khách sạn và Homestay LuxStay](diagrams/fig02_usecase_overview.png)

*Sơ đồ 3.1: Sơ đồ Use Case tổng quát hệ thống Quản lý Khách sạn và Homestay LuxStay*

Do nghiệp vụ đặt phòng và thanh toán có nhiều ràng buộc chặt chẽ nhất, Sơ đồ 3.2 phân rã chi tiết phân hệ này để thể hiện rõ các quan hệ bắt buộc (include) và mở rộng tùy chọn (extend). Mỗi khi khách hàng đặt phòng trực tuyến, hệ thống luôn phải thực hiện hai bước bắt buộc là kiểm tra phòng trống và tính tổng tiền kèm thuế VAT; riêng bước nhập mã khuyến mãi chỉ kích hoạt khi khách có Voucher.


![Sơ đồ 3.2: Sơ đồ Use Case chi tiết phân hệ Đặt phòng, Lưu trú và Thanh toán](diagrams/fig03_usecase_booking.png)

*Sơ đồ 3.2: Sơ đồ Use Case chi tiết phân hệ Đặt phòng, Lưu trú và Thanh toán*


### 3.3.1. Đặc tả chi tiết các Use Case chính

Để thống nhất kịch bản xử lý giữa phân tích và thiết kế giao diện, 10 Use Case trọng tâm của hệ thống được đặc tả đầy đủ từ Bảng 3.4 đến Bảng 3.13.


*Bảng 3.4: Đặc tả Use Case UC-01 — Xem và Tìm kiếm Homestay / Phòng trống*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-01: Xem và Tìm kiếm Homestay / Phòng trống |
| Tác nhân chính | Khách vãng lai, Khách hàng |
| Mô tả | Cho phép người dùng xem danh sách cơ sở lưu trú và tìm phòng còn trống theo khu vực, ngày nhận – trả và số khách. |
| Tiền điều kiện | Hệ thống đang hoạt động và có dữ liệu cơ sở, phòng đang ở trạng thái kích hoạt. |
| Luồng sự kiện chính | 1. Người dùng truy cập trang chủ hoặc trang tìm kiếm.<br>2. Nhập khu vực muốn đến, chọn ngày nhận phòng, ngày trả phòng và số khách.<br>3. Nhấn nút Tìm phòng.<br>4. Hệ thống kiểm tra điều kiện ngày hợp lệ (ngày trả sau ngày nhận và từ ngày hiện tại trở đi).<br>5. Hệ thống lọc các cơ sở có phòng đủ sức chứa và không bị trùng lịch với các đơn đang hiệu lực.<br>6. Hiển thị kết quả dạng thẻ gồm ảnh, khu vực, giá tham khảo mỗi đêm và điểm đánh giá. |
| Ngoại lệ | 4a. Ngày trả nhỏ hơn hoặc bằng ngày nhận: Hệ thống báo lỗi ngay dưới ô chọn ngày.<br>5a. Không còn phòng trống phù hợp: Hiển thị thông báo và gợi ý điều chỉnh ngày hoặc khu vực lân cận. |
| Hậu điều kiện | Người dùng xem được đúng danh sách phòng khả dụng trong khoảng thời gian mong muốn. |


*Bảng 3.5: Đặc tả Use Case UC-02 — Lọc theo Khu vực, Khoảng giá và Tiện nghi*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-02: Lọc theo Khu vực, Khoảng giá và Tiện nghi |
| Tác nhân chính | Khách vãng lai, Khách hàng |
| Mô tả | Thu hẹp kết quả tìm kiếm bằng nhiều bộ lọc kết hợp và sắp xếp danh sách theo giá hoặc điểm đánh giá. |
| Tiền điều kiện | Người dùng đang ở màn hình danh sách cơ sở lưu trú. |
| Luồng sự kiện chính | 1. Người dùng chọn tiêu chí lọc: loại hình (Khách sạn/Homestay/Villa), mức giá tối thiểu – tối đa và các tiện nghi mong muốn (hồ bơi, bãi biển riêng, spa, ăn sáng).<br>2. Chọn cách sắp xếp (giá tăng dần, giá giảm dần hoặc điểm đánh giá cao nhất).<br>3. Hệ thống kết hợp điều kiện lọc và cập nhật lại danh sách cơ sở kèm tổng số kết quả phù hợp. |
| Ngoại lệ | 1a. Giá tối thiểu lớn hơn giá tối đa: Hệ thống cảnh báo nhập lại khoảng giá hợp lệ. |
| Hậu điều kiện | Danh sách hiển thị thỏa mãn đồng thời mọi tiêu chí người dùng đã chọn. |


*Bảng 3.6: Đặc tả Use Case UC-03 — Đăng ký và Đăng nhập tài khoản*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-03: Đăng ký và Đăng nhập tài khoản |
| Tác nhân chính | Khách vãng lai, Khách hàng, Lễ tân, Quản trị viên |
| Mô tả | Tạo tài khoản mới cho khách hàng và xác thực quyền truy cập theo vai trò khi đăng nhập. |
| Tiền điều kiện | Người dùng chưa đăng nhập trong phiên trình duyệt hiện tại. |
| Luồng sự kiện chính | 1. Khi đăng ký: nhập họ tên, email, số điện thoại và mật khẩu; hệ thống kiểm tra email chưa tồn tại, băm mật khẩu và tạo tài khoản với vai trò Khách hàng.<br>2. Khi đăng nhập: nhập email và mật khẩu; hệ thống đối chiếu chuỗi băm mật khẩu và kiểm tra trạng thái tài khoản đang hoạt động.<br>3. Hệ thống thiết lập phiên đăng nhập an toàn và chuyển tới trang tương ứng với vai trò người dùng. |
| Ngoại lệ | 1a. Email đã tồn tại trong hệ thống: Báo lỗi và yêu cầu dùng email khác hoặc đăng nhập.<br>2a. Sai thông tin đăng nhập hoặc tài khoản đang bị khóa: Từ chối đăng nhập và hiển thị thông báo rõ ràng. |
| Hậu điều kiện | Người dùng đăng nhập thành công và chỉ truy cập được các chức năng đúng quyền hạn. |


*Bảng 3.7: Đặc tả Use Case UC-04 — Đặt phòng trực tuyến và Chọn dịch vụ bổ sung*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-04: Đặt phòng trực tuyến và Chọn dịch vụ bổ sung |
| Tác nhân chính | Khách hàng |
| Mô tả | Khách hàng chọn phòng cụ thể, chọn dịch vụ kèm theo, áp dụng mã khuyến mãi và xác nhận đặt phòng. |
| Tiền điều kiện | Khách hàng đã đăng nhập; đã chọn cơ sở, hạng phòng, số phòng và khoảng ngày hợp lệ. |
| Luồng sự kiện chính | 1. Tại trang chi tiết cơ sở, khách hàng chọn phòng trống mong muốn và kiểm tra lại ngày nhận – trả, số lượng khách.<br>2. Chọn thêm dịch vụ bổ sung tùy nhu cầu (đưa đón sân bay, spa, ăn sáng) và nhập mã khuyến mãi nếu có.<br>3. Hệ thống tính tự động tiền phòng theo từng đêm, tiền dịch vụ, mức giảm giá Voucher và thuế VAT.<br>4. Khách hàng nhấn Xác nhận đặt phòng.<br>5. Hệ thống mở giao dịch kiểm tra lần cuối phòng chưa bị đặt trùng, sinh mã đơn duy nhất, lưu đơn ở trạng thái Chờ xác nhận (Pending) cùng hóa đơn tạm tính. |
| Ngoại lệ | 2a. Mã khuyến mãi hết hạn hoặc đã hết lượt sử dụng: Thông báo không hợp lệ và giữ nguyên giá gốc.<br>5a. Phòng vừa có khách khác đặt trước đó vài giây: Hủy giao dịch và báo khách chọn phòng hoặc ngày khác. |
| Hậu điều kiện | Đơn đặt phòng và hóa đơn tạm tính được lưu đầy đủ; lịch phòng được giữ chỗ tránh trùng lặp. |


*Bảng 3.8: Đặc tả Use Case UC-05 — Thanh toán và Xem hóa đơn điện tử*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-05: Thanh toán và Xem hóa đơn điện tử |
| Tác nhân chính | Khách hàng, Lễ tân |
| Mô tả | Ghi nhận thông tin thanh toán tiền đặt cọc hoặc tất toán hóa đơn và cho phép xem, in hóa đơn. |
| Tiền điều kiện | Đơn đặt phòng và bản ghi hóa đơn tương ứng đã được khởi tạo. |
| Luồng sự kiện chính | 1. Khách hàng chọn hình thức thanh toán (chuyển khoản QR hoặc thanh toán trực tiếp tại quầy).<br>2. Sau khi xác nhận giao dịch hoặc nhận cọc tối thiểu 30%, hệ thống cập nhật trạng thái hóa đơn (Đã cọc hoặc Đã thanh toán) và chuyển đơn đặt phòng sang Đã xác nhận (Confirmed).<br>3. Hiển thị hóa đơn chi tiết đầy đủ từng khoản mục cùng nút xuất bản in PDF. |
| Ngoại lệ | 2a. Chưa nhận được tiền cọc trong thời hạn giữ chỗ: Đơn giữ trạng thái Chờ xác nhận để lễ tân liên hệ hoặc hủy tự động. |
| Hậu điều kiện | Trạng thái thanh toán của hóa đơn được đồng bộ với doanh thu hệ thống. |


*Bảng 3.9: Đặc tả Use Case UC-06 — Quản lý lịch sử đặt phòng và Hủy phòng*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-06: Quản lý lịch sử đặt phòng và Hủy phòng |
| Tác nhân chính | Khách hàng |
| Mô tả | Cho phép khách hàng theo dõi các đơn đã đặt và hủy đơn khi thay đổi kế hoạch. |
| Tiền điều kiện | Khách hàng đã đăng nhập và có đơn đặt phòng thuộc tài khoản của mình. |
| Luồng sự kiện chính | 1. Khách hàng mở mục Đơn đặt phòng của tôi và lọc theo trạng thái (Tất cả, Sắp tới, Đã hoàn tất, Đã hủy).<br>2. Chọn đơn đang ở trạng thái Pending hoặc Confirmed và nhấn Hủy đặt phòng.<br>3. Hệ thống đối chiếu mốc 48 giờ trước ngày nhận phòng để hiển thị mức hoàn cọc hoặc phí hủy theo quy định.<br>4. Khách hàng xác nhận hủy; hệ thống chuyển đơn sang Cancelled và lập tức mở lại lịch trống cho phòng. |
| Ngoại lệ | 2a. Đơn đã ở trạng thái Đang lưu trú hoặc Đã trả phòng: Ẩn chức năng hủy và không cho phép thao tác. |
| Hậu điều kiện | Đơn được hủy hợp lệ và phòng sẵn sàng tiếp nhận khách đặt mới. |


*Bảng 3.10: Đặc tả Use Case UC-07 — Gửi đánh giá sau khi hoàn tất lưu trú*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-07: Gửi đánh giá sau khi hoàn tất lưu trú |
| Tác nhân chính | Khách hàng |
| Mô tả | Thu thập điểm xếp hạng và nhận xét thực tế từ khách hàng đã lưu trú tại cơ sở. |
| Tiền điều kiện | Khách hàng có đơn đặt phòng đã hoàn tất trả phòng (CheckedOut/Completed) và chưa đánh giá đơn này. |
| Luồng sự kiện chính | 1. Tại danh sách đơn đã hoàn tất, khách hàng mở khung đánh giá.<br>2. Chọn điểm số từ 1 đến 10 sao và nhập nội dung nhận xét.<br>3. Hệ thống kiểm tra mỗi đơn chỉ được gửi tối đa một đánh giá, lưu nội dung và tính lại điểm trung bình cùng tổng lượt đánh giá của cơ sở lưu trú. |
| Ngoại lệ | 3a. Đơn chưa hoàn tất lưu trú hoặc đã đánh giá trước đó: Từ chối gửi nhằm tránh đánh giá ảo. |
| Hậu điều kiện | Nhận xét mới hiển thị trên trang chi tiết cơ sở và điểm trung bình được cập nhật. |


*Bảng 3.11: Đặc tả Use Case UC-08 — Xác nhận đơn, Check-in và Check-out tại quầy*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-08: Xác nhận đơn, Check-in và Check-out tại quầy |
| Tác nhân chính | Lễ tân / Chủ cơ sở |
| Mô tả | Thực hiện trọn vẹn quy trình đón khách, ghi nhận dịch vụ phát sinh và tất toán khi khách trả phòng. |
| Tiền điều kiện | Nhân viên đã đăng nhập bằng tài khoản có quyền Lễ tân hoặc Quản trị viên. |
| Luồng sự kiện chính | 1. Lễ tân tra cứu mã đơn của khách trên danh sách đến hôm nay hoặc sơ đồ phòng Room Rack.<br>2. Khi khách nhận phòng: kiểm tra CCCD, nhấn Check-in; hệ thống ghi giờ nhận phòng thực tế, chuyển đơn sang CheckedIn và chuyển phòng sang Occupied.<br>3. Trong thời gian khách ở: lễ tân bổ sung các dịch vụ phát sinh vào hóa đơn của đơn đang lưu trú.<br>4. Khi khách trả phòng: lễ tân nhấn Check-out; hệ thống tổng hợp tiền phòng, dịch vụ, phụ thu trả muộn (nếu có), trừ cọc đã đóng và xuất hóa đơn cuối cùng.<br>5. Xác nhận thu đủ tiền, chuyển đơn sang CheckedOut/Completed và tự động đổi phòng sang trạng thái Đang dọn (Cleaning). |
| Ngoại lệ | 2a. Phòng dự kiến chưa dọn xong khi khách đến: Cho phép lễ tân chuyển đổi sang phòng trống khác cùng hạng phòng. |
| Hậu điều kiện | Toàn bộ tiền phòng, dịch vụ và trạng thái buồng phòng được cập nhật chính xác. |


*Bảng 3.12: Đặc tả Use Case UC-11 — Quản lý Cơ sở, Hạng phòng, Phòng và Tiện nghi*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-11: Quản lý Cơ sở, Hạng phòng, Phòng và Tiện nghi |
| Tác nhân chính | Quản trị viên, Chủ cơ sở |
| Mô tả | Thêm mới, cập nhật hoặc tạm ẩn thông tin cơ sở lưu trú, hạng phòng, số phòng vật lý và tiện nghi đi kèm. |
| Tiền điều kiện | Người dùng đăng nhập với vai trò Quản trị viên hoặc Chủ cơ sở. |
| Luồng sự kiện chính | 1. Truy cập phân hệ Quản lý cơ sở và phòng.<br>2. Thêm hoặc sửa thông tin cơ sở (tên, khu vực, địa chỉ, loại hình, giá tham khảo, ảnh) và gán danh sách tiện nghi.<br>3. Khai báo các hạng phòng (diện tích, số khách tối đa, cấu hình giường, giá ngày thường/cuối tuần) và từng số phòng cụ thể.<br>4. Lưu thay đổi để cập nhật đồng bộ ra cổng đặt phòng của khách hàng. |
| Ngoại lệ | 2a. Yêu cầu xóa cơ sở hoặc phòng đã có lịch sử đặt phòng: Hệ thống không xóa mất dữ liệu mà chuyển cờ hoạt động sang Tạm ẩn. |
| Hậu điều kiện | Danh mục phòng và bảng giá mới có hiệu lực ngay trên toàn hệ thống. |


*Bảng 3.13: Đặc tả Use Case UC-14 — Thống kê doanh thu và Công suất phòng*

| Mục đặc tả | Nội dung chi tiết |
| --- | --- |
| Tên Use Case | UC-14: Thống kê doanh thu và Công suất phòng |
| Tác nhân chính | Quản trị viên |
| Mô tả | Theo dõi doanh thu, số lượt đặt phòng, tỷ lệ lấp đầy phòng và điểm đánh giá theo tháng hoặc theo khu vực. |
| Tiền điều kiện | Quản trị viên đã đăng nhập vào trang Bảng điều khiển (Dashboard). |
| Luồng sự kiện chính | 1. Chọn kỳ thống kê (tháng, quý, năm hoặc khoảng ngày) và khu vực muốn xem.<br>2. Hệ thống tổng hợp số liệu từ các hóa đơn đã thanh toán và các đơn đã lưu trú.<br>3. Tính toán tổng doanh thu phòng, doanh thu dịch vụ, tỷ lệ hủy đơn và công suất phòng trung bình.<br>4. Trình bày các chỉ số KPI, biểu đồ so sánh và danh sách cơ sở có doanh thu cao nhất. |
| Ngoại lệ | 2a. Không có dữ liệu phát sinh trong kỳ đã chọn: Hiển thị giá trị 0 kèm thông báo chưa có giao dịch. |
| Hậu điều kiện | Người quản lý nắm rõ tình hình kinh doanh để điều chỉnh chính sách giá và vận hành. |


## 3.4. Mô hình hóa hành vi và quy trình xử lý

Để mô tả rõ cách hệ thống vận hành qua từng bước nghiệp vụ và cách các đối tượng phối hợp với nhau, nhóm xây dựng 4 sơ đồ hành vi gồm: sơ đồ hoạt động quy trình đặt phòng – lưu trú, hai sơ đồ tuần tự cho nghiệp vụ đặt phòng và tìm kiếm, cùng sơ đồ chuyển đổi trạng thái.


### 3.4.1. Sơ đồ hoạt động quy trình Đặt phòng, Nhận phòng và Trả phòng

Sơ đồ 3.3 chia rõ trách nhiệm thành 3 làn: Khách hàng, Hệ thống LuxStay và Lễ tân/Quản lý. Điểm kiểm soát quan trọng nằm ở nút rẽ nhánh kiểm tra phòng trống trước khi cho phép nhập thông tin đặt phòng, cùng bước tự động chuyển trạng thái phòng sang Đang dọn (Cleaning) ngay sau khi lễ tân hoàn tất Check-out.


![Sơ đồ 3.3: Sơ đồ hoạt động quy trình Đặt phòng, Check-in và Check-out](diagrams/fig04_activity_booking.png)

*Sơ đồ 3.3: Sơ đồ hoạt động quy trình Đặt phòng, Check-in và Check-out*


### 3.4.2. Sơ đồ tuần tự xử lý Đặt phòng và Tìm kiếm phòng trống

Sơ đồ 3.4 minh họa trình tự trao đổi thông điệp giữa trình duyệt khách hàng, lớp điều khiển đặt phòng, tầng nghiệp vụ, tầng truy cập dữ liệu và SQL Server. Toàn bộ thao tác kiểm tra trùng lịch và ghi mới đơn đặt phòng, hóa đơn được đặt trong một giao dịch cô lập mức Serializable. Nếu hệ thống phát hiện có đơn khác đã chiếm khoảng ngày tương ứng, giao dịch sẽ lập tức hoàn tác (Rollback) và trả về thông báo xung đột lịch để khách chọn lại.


![Sơ đồ 3.4: Sơ đồ tuần tự nghiệp vụ Đặt phòng và kiểm soát chống trùng lịch](diagrams/fig05_sequence_booking.png)

*Sơ đồ 3.4: Sơ đồ tuần tự nghiệp vụ Đặt phòng và kiểm soát chống trùng lịch*

Đối với nghiệp vụ tìm kiếm và lọc cơ sở lưu trú (Sơ đồ 3.5), yêu cầu từ giao diện được chuyển qua tầng Repository để xây dựng truy vấn đọc không theo dõi thay đổi (AsNoTracking) kết hợp phân trang ngay tại cơ sở dữ liệu, giúp giảm tải bộ nhớ máy chủ khi nhiều khách hàng cùng tra cứu.


![Sơ đồ 3.5: Sơ đồ tuần tự nghiệp vụ Tìm kiếm và Lọc phòng trống](diagrams/fig06_sequence_search.png)

*Sơ đồ 3.5: Sơ đồ tuần tự nghiệp vụ Tìm kiếm và Lọc phòng trống*


### 3.4.3. Sơ đồ chuyển đổi trạng thái Đơn đặt phòng và Phòng

Trong vận hành khách sạn – homestay, trạng thái của Đơn đặt phòng và trạng thái vật lý của Phòng luôn gắn kết nhưng có vòng đời riêng biệt. Sơ đồ 3.6 quy định rõ các chuyển trạng thái được phép thực hiện, tránh những lỗi nghiệp vụ như trả phòng khi chưa nhận phòng hoặc giao cho khách một căn đang trong quá trình bảo trì.


![Sơ đồ 3.6: Sơ đồ trạng thái vòng đời Đơn đặt phòng (BookingStatus) và Tình trạng phòng (RoomStatus)](diagrams/fig09_state_booking.png)

*Sơ đồ 3.6: Sơ đồ trạng thái vòng đời Đơn đặt phòng (BookingStatus) và Tình trạng phòng (RoomStatus)*


## 3.5. Thiết kế kiến trúc tổng thể và sơ đồ lớp phân tích

Hệ thống được thiết kế theo mô hình kiến trúc phân tầng rõ ràng như thể hiện ở Sơ đồ 3.7. Cách tổ chức này tách biệt phần giao diện người dùng và điều phối yêu cầu web (dự án homestayweb) khỏi tầng xử lý nghiệp vụ và tầng truy cập cơ sở dữ liệu (dự án Core.Database). Nhờ giao tiếp thông qua các giao diện trừu tượng (Interfaces) và cơ chế Dependency Injection, việc thay đổi giao diện hay mở rộng thêm API cho ứng dụng di động sẽ không làm ảnh hưởng tới phần lõi dữ liệu.


![Sơ đồ 3.7: Sơ đồ kiến trúc phân tầng tổng thể Hệ thống Quản lý Khách sạn và Homestay LuxStay](diagrams/fig01_system_architecture.png)

*Sơ đồ 3.7: Sơ đồ kiến trúc phân tầng tổng thể Hệ thống Quản lý Khách sạn và Homestay LuxStay*

Ở mức chi tiết hơn, Sơ đồ 3.8 mô tả sơ đồ lớp tầng truy cập dữ liệu và điều phối nghiệp vụ. Các lớp Repository kế thừa lớp nền tảng dùng chung cho thao tác CRUD, bổ sung phương thức tìm kiếm chuyên biệt và được gom quản lý tập trung thông qua giao diện IUnitOfWork.


![Sơ đồ 3.8: Sơ đồ lớp (Class Diagram) tầng truy cập dữ liệu theo mẫu Repository và Unit of Work](diagrams/fig08_class_diagram.png)

*Sơ đồ 3.8: Sơ đồ lớp (Class Diagram) tầng truy cập dữ liệu theo mẫu Repository và Unit of Work*


## 3.6. Thiết kế cơ sở dữ liệu quan hệ (LuxStayDb)

Cơ sở dữ liệu LuxStayDb được thiết kế gồm 13 bảng quan hệ đạt chuẩn 3NF, đủ linh hoạt để quản lý song song hai mô hình: khách sạn nhiều tầng với nhiều hạng phòng khác nhau và homestay hoặc villa cho thuê nguyên căn. Sơ đồ 3.9 thể hiện toàn bộ sơ đồ thực thể kết hợp (ERD) cùng các quan hệ khóa chính, khóa ngoại giữa 13 bảng.


![Sơ đồ 3.9: Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu LuxStayDb gồm 13 bảng](diagrams/fig07_erd.png)

*Sơ đồ 3.9: Sơ đồ thực thể kết hợp (ERD) cơ sở dữ liệu LuxStayDb gồm 13 bảng*


### 3.6.1. Phân tích các mối quan hệ chính và ràng buộc toàn vẹn

- Quan hệ Khu vực – Cơ sở lưu trú (1 – N): Mỗi khu vực địa lý (Miền Bắc, Miền Trung, Miền Nam) quản lý nhiều cơ sở khách sạn hoặc homestay; mỗi cơ sở gắn với một khu vực chính để phục vụ lọc và thống kê.
- Quan hệ Cơ sở lưu trú – Tiện nghi (N – M): Được tách qua bảng trung gian HomestayAmenities dùng khóa chính kép (HomestayId, AmenityId), cho phép gán linh hoạt nhiều tiện ích cho mỗi cơ sở mà không trùng lặp dữ liệu.
- Quan hệ phân cấp Cơ sở → Hạng phòng → Phòng vật lý (1 – N – N): Giúp quản lý giá và sức chứa ở cấp Hạng phòng (RoomTypes), còn lịch trống và trạng thái dọn phòng theo dõi chi tiết đến từng số phòng cụ thể (Rooms).
- Quan hệ Người dùng, Phòng với Đơn đặt phòng và Hóa đơn: Một đơn đặt phòng luôn liên kết chặt với một khách hàng, một phòng cụ thể, có thể áp dụng tối đa một mã khuyến mãi (0..1) và phát sinh đúng một hóa đơn thanh toán (1 – 1).
- Quan hệ Đơn đặt phòng – Dịch vụ bổ sung (N – M qua BookingServices): Lưu lại đơn giá tại thời điểm sử dụng nhằm giữ nguyên độ chính xác của hóa đơn lịch sử khi bảng giá dịch vụ thay đổi.


### 3.6.2. Đặc tả chi tiết cấu trúc 13 bảng dữ liệu

Cấu trúc cột, kiểu dữ liệu, khóa chính, khóa ngoại và ràng buộc kiểm tra của toàn bộ 13 bảng trong cơ sở dữ liệu LuxStayDb được mô tả chi tiết từ Bảng 3.14 đến Bảng 3.22.


*Bảng 3.14: Đặc tả bảng Regions (Danh mục khu vực)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh duy nhất của khu vực |
| Name | NVARCHAR(100) | NOT NULL, UNIQUE | Tên khu vực (Miền Bắc, Miền Trung, Miền Nam) |
| Slug | NVARCHAR(120) | NOT NULL, UNIQUE | Chuỗi định danh đường dẫn thân thiện |
| Description | NVARCHAR(500) | NULL | Giới thiệu khái quát về khu vực du lịch |
| ImageUrl | NVARCHAR(500) | NULL | Đường dẫn ảnh đại diện của khu vực |
| DisplayOrder | INT | NOT NULL, DEFAULT 0 | Thứ tự sắp xếp hiển thị trên giao diện |


*Bảng 3.15: Đặc tả bảng Homestays (Cơ sở Khách sạn và Homestay)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh cơ sở lưu trú |
| RegionId | INT | FK → Regions(Id), NOT NULL | Liên kết khu vực địa lý chứa cơ sở |
| HostUserId | INT | FK → Users(Id), NULL | Tài khoản chủ cơ sở hoặc quản lý phụ trách |
| Name | NVARCHAR(200) | NOT NULL | Tên cơ sở lưu trú (VD: Mây Homestay – Sa Pa) |
| PropertyType | NVARCHAR(30) | NOT NULL | Phân loại: Homestay, Hotel, Villa hoặc Resort |
| Address | NVARCHAR(300) | NOT NULL | Địa chỉ cụ thể của cơ sở |
| Description | NVARCHAR(MAX) | NULL | Mô tả không gian, kiến trúc và quy định lưu trú |
| BasePrice | DECIMAL(18,2) | NOT NULL, CHECK > 0 | Mức giá tham khảo mỗi đêm (VNĐ) |
| ImageUrl | NVARCHAR(500) | NULL | Ảnh đại diện hiển thị trên danh sách |
| RatingAvg | DECIMAL(3,1) | NOT NULL, DEFAULT 0 | Điểm đánh giá trung bình từ 0.0 đến 10.0 |
| ReviewsCount | INT | NOT NULL, DEFAULT 0 | Tổng số lượt nhận xét đã xác thực |
| IsActive | BIT | NOT NULL, DEFAULT 1 | Trạng thái hiển thị (0: tạm ẩn, 1: đang hoạt động) |
| CreatedAt | DATETIME2 | NOT NULL | Ngày giờ tạo hồ sơ cơ sở |


*Bảng 3.16: Đặc tả bảng RoomTypes (Hạng phòng / Loại căn)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã hạng phòng |
| HomestayId | INT | FK → Homestays(Id), NOT NULL | Liên kết cơ sở lưu trú sở hữu hạng phòng |
| TypeName | NVARCHAR(120) | NOT NULL | Tên hạng phòng (Deluxe, Suite, Villa 2PN...) |
| MaxGuests | INT | NOT NULL, CHECK > 0 | Số khách tối đa tiêu chuẩn của hạng phòng |
| AreaSqm | DECIMAL(6,1) | NULL | Diện tích sử dụng tính theo mét vuông (m²) |
| PricePerNight | DECIMAL(18,2) | NOT NULL, CHECK > 0 | Đơn giá lưu trú ngày thường (VNĐ/đêm) |
| WeekendPrice | DECIMAL(18,2) | NULL | Đơn giá áp dụng cuối tuần (Thứ Sáu, Thứ Bảy) |
| BedConfig | NVARCHAR(100) | NULL | Thông tin bố trí giường (VD: 1 giường King) |
| Description | NVARCHAR(1000) | NULL | Mô tả nội thất và hướng nhìn của hạng phòng |


*Bảng 3.17: Đặc tả bảng Rooms (Danh sách phòng vật lý)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã phòng vật lý |
| RoomTypeId | INT | FK → RoomTypes(Id), NOT NULL | Hạng phòng tương ứng |
| RoomNumber | NVARCHAR(30) | NOT NULL | Số hiệu phòng/căn (P101, P201, V01...) |
| Floor | INT | NOT NULL, DEFAULT 1 | Vị trí tầng hoặc khu vực |
| Status | NVARCHAR(25) | NOT NULL | Available \| Reserved \| Occupied \| Cleaning \| Maintenance |
| Notes | NVARCHAR(500) | NULL | Ghi chú tình trạng dọn phòng hoặc thiết bị cần sửa |


*Bảng 3.18: Đặc tả bảng Amenities và HomestayAmenities (Tiện nghi)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Amenities.Id | INT | PK, IDENTITY(1,1) | Mã tiện nghi |
| Amenities.Name | NVARCHAR(100) | NOT NULL, UNIQUE | Tên tiện nghi (Hồ bơi vô cực, Bãi biển riêng, Spa...) |
| Amenities.IconClass | NVARCHAR(80) | NULL | Mã biểu tượng hiển thị tương ứng trên giao diện |
| Amenities.Category | NVARCHAR(50) | NULL | Phân nhóm tiện nghi (Thư giãn, Ẩm thực, Chung) |
| HomestayAmenities.HomestayId | INT | PK, FK → Homestays(Id) | Khóa chính kép phần 1 trỏ tới cơ sở |
| HomestayAmenities.AmenityId | INT | PK, FK → Amenities(Id) | Khóa chính kép phần 2 trỏ tới tiện nghi |
| HomestayAmenities.IsHighlight | BIT | NOT NULL, DEFAULT 0 | Đánh dấu tiện nghi tiêu biểu ưu tiên hiển thị |


*Bảng 3.19: Đặc tả bảng Users (Tài khoản người dùng và Phân quyền)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã định danh người dùng |
| FullName | NVARCHAR(150) | NOT NULL | Họ và tên đầy đủ |
| Email | NVARCHAR(150) | NOT NULL, UNIQUE | Email dùng để đăng nhập và nhận thông báo đơn |
| PasswordHash | NVARCHAR(500) | NOT NULL | Chuỗi mật khẩu đã băm một chiều kèm salt |
| PhoneNumber | NVARCHAR(20) | NULL | Số điện thoại liên hệ xác nhận lịch nhận phòng |
| IdentityCard | NVARCHAR(20) | NULL | Số CCCD/Hộ chiếu đối chiếu khi làm thủ tục Check-in |
| Role | NVARCHAR(20) | NOT NULL | Vai trò: Admin \| Host \| Staff \| Customer |
| IsActive | BIT | NOT NULL, DEFAULT 1 | Trạng thái hoạt động của tài khoản |
| CreatedAt | DATETIME2 | NOT NULL | Thời điểm đăng ký tài khoản |


*Bảng 3.20: Đặc tả bảng Bookings (Đơn đặt phòng)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Id | INT | PK, IDENTITY(1,1) | Mã khóa chính đơn đặt phòng |
| BookingCode | NVARCHAR(30) | NOT NULL, UNIQUE | Mã đặt phòng hiển thị cho khách (VD: LSX-261201) |
| UserId | INT | FK → Users(Id), NOT NULL | Khách hàng đứng tên đặt phòng |
| HomestayId | INT | FK → Homestays(Id), NOT NULL | Cơ sở lưu trú được đặt |
| RoomId | INT | FK → Rooms(Id), NOT NULL | Phòng vật lý được gán cho đơn |
| PromotionId | INT | FK → Promotions(Id), NULL | Mã khuyến mãi áp dụng (nếu có) |
| CheckInDate | DATE | NOT NULL | Ngày nhận phòng dự kiến |
| CheckOutDate | DATE | NOT NULL, CHECK > CheckIn | Ngày trả phòng dự kiến |
| ActualCheckIn | DATETIME2 | NULL | Thời điểm nhận phòng thực tế tại quầy |
| ActualCheckOut | DATETIME2 | NULL | Thời điểm trả phòng thực tế |
| GuestCount | INT | NOT NULL, CHECK > 0 | Số lượng khách lưu trú |
| TotalAmount | DECIMAL(18,2) | NOT NULL | Tổng giá trị đơn hàng (VNĐ) |
| Status | NVARCHAR(25) | NOT NULL | Pending \| Confirmed \| CheckedIn \| CheckedOut \| Completed \| Cancelled \| NoShow |
| SpecialRequests | NVARCHAR(500) | NULL | Ghi chú yêu cầu thêm của khách hàng |
| CreatedAt | DATETIME2 | NOT NULL | Thời điểm khởi tạo đơn đặt phòng |


*Bảng 3.21: Đặc tả bảng Services và BookingServices (Dịch vụ bổ sung)*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Services.Id | INT | PK, IDENTITY(1,1) | Mã dịch vụ bổ sung |
| Services.ServiceName | NVARCHAR(150) | NOT NULL | Tên dịch vụ (Đưa đón sân bay, Spa, Ăn sáng, Minibar...) |
| Services.Unit | NVARCHAR(30) | NOT NULL | Đơn vị tính (Lần, Người, Giờ, Phần) |
| Services.Price | DECIMAL(18,2) | NOT NULL, CHECK >= 0 | Đơn giá niêm yết hiện tại |
| BookingServices.Id | INT | PK, IDENTITY(1,1) | Mã dòng chi tiết dịch vụ đã dùng |
| BookingServices.BookingId | INT | FK → Bookings(Id), NOT NULL | Đơn đặt phòng phát sinh dịch vụ |
| BookingServices.ServiceId | INT | FK → Services(Id), NOT NULL | Dịch vụ được sử dụng |
| BookingServices.Quantity | INT | NOT NULL, CHECK > 0 | Số lượng sử dụng |
| BookingServices.UnitPrice | DECIMAL(18,2) | NOT NULL | Đơn giá chốt tại thời điểm ghi nhận |
| BookingServices.SubTotal | DECIMAL(18,2) | NOT NULL | Thành tiền từng dòng (= Số lượng × Đơn giá) |


*Bảng 3.22: Đặc tả bảng Invoices, Reviews và Promotions*

| Tên cột | Kiểu dữ liệu | Khóa / Ràng buộc | Ý nghĩa nghiệp vụ |
| --- | --- | --- | --- |
| Invoices.Id / BookingId | INT | PK / UQ FK → Bookings(Id) | Liên kết 1 – 1 giữa đơn đặt phòng và hóa đơn |
| Invoices.InvoiceNumber | NVARCHAR(35) | NOT NULL, UNIQUE | Số hiệu hóa đơn điện tử (VD: INV-2026-000125) |
| Invoices.RoomCharge / ServiceCharge | DECIMAL(18,2) | NOT NULL | Tổng tiền phòng và tổng tiền dịch vụ phát sinh |
| Invoices.DiscountAmount / TaxVAT | DECIMAL(18,2) | NOT NULL | Số tiền giảm theo Voucher và thuế GTGT (8%) |
| Invoices.FinalAmount / PaidStatus | DECIMAL / NVARCHAR | NOT NULL | Tổng thực thu và trạng thái (Unpaid/DepositPaid/Paid/Refunded) |
| Reviews.Id / HomestayId / UserId | INT | PK / FKs | Đánh giá của khách hàng gắn duy nhất với một đơn đã ở |
| Reviews.Rating / Comment | INT / NVARCHAR(1000) | CHECK 1..10 | Điểm số thang 1–10 và nội dung nhận xét |
| Promotions.Code / DiscountPct | NVARCHAR(30) / DECIMAL | UNIQUE / 0..100 | Mã khuyến mãi (VD: LUXSTAY15), tỷ lệ giảm, thời hạn và giới hạn lượt |


### 3.6.3. Quy tắc kiểm tra trùng lịch phòng và công thức tính hóa đơn

Để đảm bảo hai đơn đặt phòng không bao giờ chồng chéo trên cùng một phòng vật lý, hệ thống áp dụng điều kiện kiểm tra giao khoảng thời gian đối với mọi đơn đang ở trạng thái hiệu lực (Pending, Confirmed, CheckedIn): một yêu cầu đặt mới từ ngày Nhận_mới đến ngày Trả_mới bị xem là trùng lịch nếu tồn tại đơn cũ cùng RoomId thỏa mãn đồng thời (Ngày_Nhận_cũ < Ngày_Trả_mới) và (Ngày_Trả_cũ > Ngày_Nhận_mới). Quy tắc so sánh chặt dấu nhỏ hơn/lớn hơn này cho phép khách mới nhận phòng lúc 14:00 cùng ngày mà khách cũ trả phòng lúc 12:00.

Công thức tính tổng tiền hóa đơn cuối cùng được chuẩn hóa thống nhất giữa cổng đặt phòng trực tuyến và màn hình thu ngân tại quầy lễ tân như sau:

- Tiền phòng (RoomCharge) = Tổng đơn giá từng đêm lưu trú từ ngày nhận đến trước ngày trả (tự động áp dụng giá cuối tuần cho đêm Thứ Sáu và Thứ Bảy nếu hạng phòng có cấu hình giá riêng).
- Tiền dịch vụ (ServiceCharge) = Tổng thành tiền các dịch vụ bổ sung khách đặt trước và dịch vụ phát sinh ghi nhận thêm tại quầy.
- Giảm giá khuyến mãi (DiscountAmount) = Tiền phòng × Tỷ lệ giảm (%) của mã Voucher hợp lệ, không vượt quá mức giảm tối đa quy định.
- Thuế GTGT (TaxVAT) = (Tiền phòng + Tiền dịch vụ − Giảm giá) × 8%.
- Tổng thanh toán (FinalAmount) = Tiền phòng + Tiền dịch vụ − Giảm giá + Thuế GTGT; số tiền còn phải thu lúc Check-out bằng Tổng thanh toán trừ đi khoản đặt cọc khách đã đóng trước.

Bên cạnh quy tắc tính toán, hệ thống thiết lập các ràng buộc toàn vẹn và chỉ mục dữ liệu trọng yếu như tổng hợp trong Bảng 3.23 để giữ tốc độ truy vấn ổn định khi số lượng giao dịch tăng cao.


*Bảng 3.23: Tổng hợp các ràng buộc toàn vẹn và chỉ mục dữ liệu trọng yếu của LuxStayDb*

| Bảng áp dụng | Loại ràng buộc / Chỉ mục | Cột áp dụng | Mục đích kỹ thuật |
| --- | --- | --- | --- |
| Users | Ràng buộc duy nhất (Unique) | Email | Ngăn đăng ký trùng địa chỉ email đăng nhập |
| Bookings | Ràng buộc kiểm tra (Check) | CheckOutDate > CheckInDate | Bảo đảm ngày trả phòng luôn lớn hơn ngày nhận phòng |
| Bookings | Chỉ mục tổng hợp (Index) | RoomId, Status, CheckInDate, CheckOutDate | Tăng tốc kiểm tra trùng lịch khi nhiều khách đặt đồng thời |
| Homestays | Chỉ mục tổng hợp (Index) | RegionId, IsActive, BasePrice | Tối ưu thao tác tìm kiếm và lọc cơ sở lưu trú trên trang chủ |
| Reviews | Ràng buộc duy nhất & Check | BookingId (Unique); Rating (1..10) | Mỗi đơn hoàn tất chỉ gửi 1 đánh giá hợp lệ trong thang 1–10 |
| Invoices | Chỉ mục thống kê (Index) | PaidStatus, IssuedAt | Tăng tốc tổng hợp doanh thu theo tháng và quý trên Dashboard |


## 3.7. Thiết kế giao diện chức năng của hệ thống


### 3.7.1. Nguyên tắc thiết kế bố cục và màu sắc

Bộ khung giao diện của LuxStay được xây dựng thống nhất theo các nguyên tắc dễ quan sát, phân cấp thông tin rõ ràng và giảm tối đa số thao tác cho người dùng. Bảng màu chính kết hợp xanh navy đậm (tạo cảm giác tin cậy, chuyên nghiệp cho thanh điều hướng và tiêu đề), nền trắng sáng (giúp ảnh chụp phòng và thông số giá nổi bật) cùng điểm nhấn vàng đồng cho các nút hành động chính. Các trạng thái phòng và trạng thái đơn được mã hóa bằng màu sắc trực quan (xanh lá cho phòng trống, vàng cho phòng đang có khách, xanh dương cho phòng đã giữ chỗ, tím cho phòng đang dọn và đỏ cho phòng bảo trì).


### 3.7.2. Mô tả chi tiết 6 khung màn hình chức năng chính

Màn hình đầu tiên là Trang chủ và Cổng tìm kiếm nhanh (Hình 3.1). Phía trên cùng bố trí thanh điều hướng cố định dẫn tới các phân mục Khách sạn, Homestay, Khuyến mãi và nút Đăng nhập. Khu vực trung tâm đặt thanh tìm kiếm nổi bật cho phép chọn ngay điểm đến, ngày nhận – trả và số lượng khách; phía dưới trình bày danh sách các cơ sở tiêu biểu theo lưới 3 cột kèm ảnh thực tế, khu vực, giá mỗi đêm và điểm đánh giá.


![Hình 3.1: Khung giao diện Trang chủ và Cổng tìm kiếm nhanh Khách sạn – Homestay](diagrams/fig10_ui_homepage_wireframe.png)

*Hình 3.1: Khung giao diện Trang chủ và Cổng tìm kiếm nhanh Khách sạn – Homestay*

Khi người dùng chọn một cơ sở bất kỳ, hệ thống mở màn hình Chi tiết cơ sở lưu trú và Biểu mẫu đặt phòng (Hình 3.2). Bố cục chia hai cột cân đối: bên trái hiển thị bộ ảnh thực tế, điểm đánh giá, nhóm tiện nghi dạng thẻ và bảng chọn hạng phòng/số phòng trống theo ngày; bên phải là khung tóm tắt đặt phòng cho phép tích chọn dịch vụ bổ sung, nhập mã khuyến mãi và xem ngay bảng chiết tính chi tiết gồm tiền phòng, giảm giá và thuế VAT trước khi nhấn xác nhận.


![Hình 3.2: Khung giao diện Chi tiết cơ sở lưu trú, Chọn phòng và Biểu mẫu Đặt phòng trực tuyến](diagrams/fig13_ui_room_detail_booking.png)

*Hình 3.2: Khung giao diện Chi tiết cơ sở lưu trú, Chọn phòng và Biểu mẫu Đặt phòng trực tuyến*

Màn hình Quản lý đơn đặt phòng cá nhân (Hình 3.3) giúp khách hàng theo dõi toàn bộ lịch sử đặt phòng theo 4 thẻ lọc trạng thái (Tất cả, Sắp tới, Đã hoàn tất, Đã hủy). Với các đơn sắp tới còn đủ thời hạn 48 giờ, khách có thể xem hóa đơn hoặc hủy đặt phòng trực tuyến. Với các đơn đã hoàn tất trả phòng, khung gửi đánh giá sao và nhận xét sẽ tự động hiển thị để thu thập phản hồi xác thực.


![Hình 3.3: Khung giao diện Khách hàng: Lịch sử đặt phòng, Hủy phòng và Gửi đánh giá](diagrams/fig15_ui_customer_bookings_review.png)

*Hình 3.3: Khung giao diện Khách hàng: Lịch sử đặt phòng, Hủy phòng và Gửi đánh giá*

Đối với đội ngũ vận hành nội bộ, màn hình Bảng điều khiển quản trị (Hình 3.4) bố trí thanh menu quản lý dọc bên trái và vùng nội dung chính gồm 3 khu vực: hàng trên cùng là 4 thẻ chỉ số KPI trọng yếu (Doanh thu tháng, Công suất phòng, Lượt Check-in hôm nay, Điểm đánh giá trung bình); ở giữa là Sơ đồ trạng thái phòng trực quan (Room Rack) theo mã màu; phía dưới là bảng đơn đặt phòng mới nhất để lễ tân tiện theo dõi.


![Hình 3.4: Khung giao diện Quản trị tổng quan (Dashboard) và Sơ đồ trạng thái phòng (Room Rack)](diagrams/fig11_ui_admin_dashboard.png)

*Hình 3.4: Khung giao diện Quản trị tổng quan (Dashboard) và Sơ đồ trạng thái phòng (Room Rack)*

Tại quầy lễ tân, màn hình Xử lý Check-in / Check-out và Hóa đơn điện tử (Hình 3.5) thể hiện trực quan thanh tiến trình 5 trạng thái của đơn đặt phòng ở phía trên. Cột trái hiển thị hồ sơ lưu trú, thông tin đối chiếu CCCD, công cụ thêm nhanh dịch vụ phát sinh tại quầy và các nút điều phối nhận phòng, đổi phòng, trả phòng. Cột phải hiển thị bản xem trước hóa đơn thanh toán đã tự động trừ tiền cọc và cung cấp nút xuất PDF hoặc gửi email cho khách.


![Hình 3.5: Khung giao diện Lễ tân: Xử lý Check-in / Check-out, Dịch vụ phát sinh và Hóa đơn điện tử](diagrams/fig14_ui_checkin_checkout_invoice.png)

*Hình 3.5: Khung giao diện Lễ tân: Xử lý Check-in / Check-out, Dịch vụ phát sinh và Hóa đơn điện tử*

Cuối cùng, màn hình Đăng nhập và Quản lý phân quyền người dùng (Hình 3.6) đảm bảo kiểm soát truy cập chặt chẽ cho toàn hệ thống. Biểu mẫu đăng nhập áp dụng cơ chế bảo vệ tài khoản và tự động điều hướng theo vai trò; trong khi bảng quản lý tài khoản phía Quản trị viên cho phép xem danh sách người dùng, thay đổi phân quyền (Admin, Host, Staff, Customer) hoặc tạm khóa tài khoản khi cần thiết.


![Hình 3.6: Khung giao diện Đăng nhập tài khoản và Quản lý phân quyền người dùng (RBAC)](diagrams/fig16_ui_login_register_rbac.png)

*Hình 3.6: Khung giao diện Đăng nhập tài khoản và Quản lý phân quyền người dùng (RBAC)*


# CHƯƠNG 4: XÂY DỰNG VÀ TRIỂN KHAI HỆ THỐNG


## 4.1. Tổ chức cấu trúc giải pháp và phân tách mô-đun

Dựa trên kiến trúc phân tầng đã thiết kế ở Chương 3 (Sơ đồ 3.7), giải pháp phần mềm của hệ thống LuxStay được tổ chức theo mô hình đa dự án trên nền tảng .NET 8.0, tách bạch rõ ràng giữa tầng lõi truy cập dữ liệu và tầng ứng dụng web trình diễn. Cách phân chia này tuân thủ nguyên lý tách biệt mối quan tâm (Separation of Concerns), giúp các thành viên trong nhóm phát triển có thể cài đặt và kiểm thử độc lập từng tầng, tái sử dụng tầng dữ liệu khi mở rộng sang Web API hoặc ứng dụng di động, đồng thời hạn chế tối đa sự phụ thuộc chéo giữa giao diện và cơ sở dữ liệu.

Cụ thể, toàn bộ giải pháp bao gồm hai dự án chính liên kết một chiều: dự án ứng dụng web (homestayweb) tham chiếu tới dự án thư viện dữ liệu lõi (Core.Database), còn tầng dữ liệu lõi hoàn toàn độc lập với giao diện web. Cấu trúc phân tách các phân hệ và nhiệm vụ của từng thành phần được tổng hợp trong Bảng 4.1.


*Bảng 4.1: Tổ chức các phân hệ và nhiệm vụ trong giải pháp hệ thống LuxStay*

| Dự án / Phân hệ | Thành phần chính | Vai trò và phạm vi trách nhiệm |
| --- | --- | --- |
| Core.Database — Tầng dữ liệu (Data) | ApplicationDbContext, DbInitializer | Quản lý ngữ cảnh kết nối 13 tập thực thể với SQL Server, cấu hình ràng buộc toàn vẹn bằng Fluent API và khởi tạo dữ liệu mẫu gồm 30 cơ sở lưu trú trên 3 miền. |
| Core.Database — Mô hình thực thể (Models) | 13 lớp thực thể và các kiểu liệt kê trạng thái | Định nghĩa cấu trúc dữ liệu nghiệp vụ (Regions, Homestays, RoomTypes, Rooms, Amenities, HomestayAmenities, Users, Bookings, Services, BookingServices, Invoices, Reviews, Promotions) kèm ràng buộc hợp lệ. |
| Core.Database — Giao diện kho (Interfaces) | IRepository, IHomestayRepository, IRegionRepository, IBookingRepository, IUnitOfWork | Định nghĩa hợp đồng truy xuất dữ liệu trừu tượng phục vụ tiêm phụ thuộc (Dependency Injection) và hỗ trợ kiểm thử đơn vị bằng đối tượng giả lập. |
| Core.Database — Cài đặt kho (Repositories) | Repository, HomestayRepository, RegionRepository, BookingRepository, UnitOfWork | Triển khai các truy vấn tìm kiếm đa tiêu chí, kiểm tra giao khoảng thời gian phòng trống và điều phối giao dịch nguyên tử ACID. |
| homestayweb — Tầng dịch vụ (Services) | BookingService, PricingService, ReportService | Xử lý các quy tắc nghiệp vụ trọng tâm: chống đặt trùng phòng đồng thời, tính giá động theo cuối tuần/voucher/VAT 8%, xử lý Check-in/Check-out và tổng hợp báo cáo KPI. |
| homestayweb — Bộ điều khiển (Controllers) | Home, Homestay, Auth, Booking, Review, Admin Controllers | Tiếp nhận yêu cầu HTTP từ người dùng, kiểm tra quyền truy cập theo ma trận RBAC 4 vai trò, gọi dịch vụ nghiệp vụ tương ứng và trả về giao diện hoặc kết quả xử lý. |
| homestayweb — Giao diện & Tài nguyên (Views, ViewModels, wwwroot) | Razor Views, ViewModels/DTO, Bootstrap 5, CSS/JS | Hiển thị giao diện người dùng tương thích đa thiết bị (Responsive) theo bảng màu xanh navy đậm – nền trắng sáng – điểm nhấn vàng đồng đã thiết kế ở Chương 3. |


## 4.2. Cài đặt tầng thực thể và ràng buộc dữ liệu

Tầng mô hình thực thể trong dự án Core.Database được xây dựng theo phương pháp Code-First, ánh xạ trực tiếp từ lược đồ thực thể kết hợp 13 bảng đạt chuẩn 3NF (Sơ đồ 3.9 và các Bảng 3.14 đến Bảng 3.22 ở Chương 3) sang các lớp đối tượng quản lý bởi Entity Framework Core 8.0. Mỗi thực thể đều được trang bị đầy đủ thuộc tính kiểm tra hợp lệ đầu vào (Data Annotations) như bắt buộc nhập, giới hạn độ dài chuỗi, miền giá trị tiền tệ chính xác kiểu thập phân hai chữ số và các thuộc tính điều hướng quan hệ (Navigation Properties).

Để bảo đảm nhất quán với sơ đồ chuyển đổi trạng thái (Sơ đồ 3.6) và hạn chế lỗi nhập sai dữ liệu, hệ thống chuẩn hóa hai tập trạng thái bằng kiểu liệt kê (Enum): trạng thái phòng vật lý (RoomStatus) gồm 5 giá trị (Available, Reserved, Occupied, Cleaning, Maintenance) và trạng thái vòng đời đơn đặt phòng (BookingStatus) gồm 7 giá trị (Pending, Confirmed, CheckedIn, CheckedOut, Completed, Cancelled, NoShow). Chi tiết phân nhóm cài đặt 13 thực thể được tổng hợp trong Bảng 4.2.


*Bảng 4.2: Phân nhóm cài đặt 13 thực thể nghiệp vụ và quy tắc kiểm tra hợp lệ*

| Nhóm thực thể | Các thực thể thành phần | Ràng buộc kiểm tra và liên kết trọng tâm |
| --- | --- | --- |
| Nhóm Danh mục & Lưu trú | Region, Homestay, Amenity, HomestayAmenity | Tên cơ sở bắt buộc (tối đa 200 ký tự), phân loại Homestay/Hotel/Villa/Resort, giá cơ bản dương (> 0 VNĐ); liên kết N–M giữa cơ sở và tiện nghi thông qua bảng nối khóa chính kép (HomestayId, AmenityId). |
| Nhóm Hạng phòng & Phòng vật lý | RoomType, Room | Mỗi hạng phòng quy định sức chứa tối đa (MaxGuests > 0), diện tích, giá ngày thường và giá cuối tuần; mỗi phòng vật lý có số phòng (RoomNumber), vị trí tầng và trạng thái vận hành RoomStatus. |
| Nhóm Giao dịch Đặt phòng & Dịch vụ | Booking, Service, BookingService, Invoice | Đơn đặt phòng lưu mã duy nhất (LSX-...), ngày nhận/trả dự kiến và thực tế, số khách, tổng tiền và trạng thái BookingStatus; liên kết 1–1 với Hóa đơn (Invoice) và N–M với Dịch vụ thông qua BookingServices lưu đơn giá chốt. |
| Nhóm Người dùng, Đánh giá & Khuyến mãi | User, Review, Promotion | Email người dùng và mã khuyến mãi đảm bảo duy nhất; mật khẩu chỉ lưu chuỗi băm có salt; đánh giá thang 1–10 gắn duy nhất với đơn đã hoàn tất; mã khuyến mãi kiểm soát thời hạn và giới hạn lượt sử dụng. |


## 4.3. Thiết lập ràng buộc toàn vẹn và tối ưu ngữ cảnh cơ sở dữ liệu

Lớp ngữ cảnh cơ sở dữ liệu (ApplicationDbContext) đóng vai trò trung tâm quản lý toàn bộ 13 tập thực thể và cấu hình chi tiết lược đồ quan hệ thông qua cơ chế Fluent API, cụ thể hóa đầy đủ các ràng buộc và chỉ mục đã đề ra tại Bảng 3.23. Thay vì phụ thuộc hoàn toàn vào quy ước mặc định của ORM, hệ thống chủ động khai báo tường minh các quy tắc toàn vẹn tham chiếu, kiểu lưu trữ và chỉ mục nhằm phòng tránh lỗi phát sinh trên Microsoft SQL Server cũng như bảo vệ dữ liệu tài chính lịch sử.

- Thiết lập khóa chính kép cho quan hệ nhiều–nhiều: Bảng trung gian HomestayAmenities sử dụng cặp khóa chính (HomestayId, AmenityId), ngăn chặn tuyệt đối việc gán trùng một tiện nghi nhiều lần cho cùng một cơ sở lưu trú.
- Áp đặt ràng buộc duy nhất (Unique Index): Thiết lập chỉ mục duy nhất trên các trường định danh nghiệp vụ gồm Email tài khoản, mã đơn đặt phòng (BookingCode), số hóa đơn (InvoiceNumber), mã đánh giá theo đơn (Reviews.BookingId) và mã khuyến mãi (Promotions.Code).
- Chuẩn hóa lưu trữ trạng thái dạng chuỗi: Các kiểu liệt kê RoomStatus và BookingStatus được cấu hình chuyển đổi sang chuỗi ký tự độ dài tối đa 25 ký tự trong SQL Server, giúp bộ phận quản trị và đối soát dễ dàng đọc hiểu dữ liệu trực tiếp.
- Bảo vệ lịch sử giao dịch và tránh lỗi xóa tầng (DeleteBehavior.Restrict): Các khóa ngoại từ bảng Bookings trỏ tới Users, Homestays và Rooms đều thiết lập chính sách hạn chế xóa dây chuyền kết hợp cờ tạm ẩn IsActive (đáp ứng NFR-04), vừa tránh lỗi đa đường dẫn xóa tầng của SQL Server vừa giữ nguyên dữ liệu kế toán lịch sử.
- Đánh chỉ mục tổng hợp tối ưu truy vấn: Bổ sung 3 chỉ mục trọng yếu gồm chỉ mục trên bảng Homestays (RegionId, IsActive, BasePrice), chỉ mục kiểm tra trùng lịch trên Bookings (RoomId, Status, CheckInDate, CheckOutDate) và chỉ mục thống kê trên Invoices (PaidStatus, IssuedAt).


## 4.4. Triển khai mẫu thiết kế Repository Pattern và Unit of Work

Cụ thể hóa sơ đồ lớp tầng truy cập dữ liệu (Sơ đồ 3.8), hệ thống triển khai bộ đôi mẫu thiết kế Generic Repository và Unit of Work nhằm tách biệt hoàn toàn logic nghiệp vụ khỏi cú pháp truy vấn cơ sở dữ liệu và đảm bảo tính nguyên tử khi ghi đồng thời nhiều bảng. Lớp kho tổng quát cung cấp sẵn các thao tác cơ bản bất đồng bộ (lấy theo mã định danh, lấy danh sách, tìm theo biểu thức điều kiện, thêm mới, cập nhật, xóa), trong đó các truy vấn chỉ đọc áp dụng chế độ không theo dõi trạng thái (AsNoTracking) giúp giảm tiêu thụ bộ nhớ máy chủ và đáp ứng yêu cầu hiệu năng NFR-01.

Trên nền kho tổng quát, các kho chuyên biệt đảm nhiệm những truy vấn đặc thù của nghiệp vụ khách sạn và homestay. Nổi bật là cơ chế tìm kiếm phòng trống đa tiêu chí trong HomestayRepository (phù hợp với luồng Sơ đồ 3.5): hệ thống nạp kèm thông tin khu vực, tiện nghi và danh sách hạng phòng, áp dụng lần lượt các bộ lọc động (khu vực, loại hình, khoảng giá, tiện nghi, số khách), loại trừ phòng bảo trì và đối chiếu không trùng lịch trên các đơn đang hiệu lực, sau đó sắp xếp và phân trang ngay tại tầng cơ sở dữ liệu. Chi tiết các thành phần được trình bày trong Bảng 4.3.


*Bảng 4.3: Tổng hợp các thành phần Repository và cơ chế điều phối Unit of Work*

| Thành phần | Chức năng chính | Cơ chế tối ưu / Toàn vẹn dữ liệu |
| --- | --- | --- |
| Generic Repository | Cung cấp bộ thao tác CRUD bất đồng bộ dùng chung cho toàn bộ 13 thực thể. | Áp dụng truy vấn không theo dõi (AsNoTracking) cho các hàm đọc danh sách để giảm chi phí cấp phát bộ nhớ của Change Tracker. |
| HomestayRepository | Tìm kiếm, lọc cơ sở lưu trú theo vùng miền, loại hình, giá, tiện nghi, số khách và lịch phòng trống. | Lọc động theo điều kiện người dùng chọn, tự động loại phòng bảo trì và phân trang trực tiếp tại SQL Server. |
| BookingRepository | Kiểm tra xung đột lịch đặt phòng theo RoomId và tổng hợp dữ liệu đơn theo trạng thái/thời gian. | Khai thác trực tiếp chỉ mục tổng hợp (RoomId, Status, CheckInDate, CheckOutDate) để đạt thời gian kiểm tra dưới 10 ms. |
| RegionRepository | Truy xuất danh mục 3 vùng miền Bắc – Trung – Nam và thống kê số lượng cơ sở theo khu vực. | Phục vụ hiển thị bộ lọc trang chủ và phân nhóm báo cáo doanh thu theo địa lý. |
| UnitOfWork | Quản lý vòng đời chung của ApplicationDbContext, cung cấp BeginTransaction, SaveChanges, Commit và Rollback. | Đảm bảo mọi thao tác tạo đơn, khởi tạo hóa đơn, trừ lượt voucher và cập nhật dịch vụ thành công trọn vẹn hoặc hoàn tác toàn bộ khi có lỗi. |


## 4.5. Cấu hình hệ thống, Dependency Injection và cơ chế bảo mật phiên

Giai đoạn cấu hình ứng dụng web trong dự án homestayweb tập trung vào bốn trụ cột kỹ thuật nhằm bảo đảm yêu cầu bảo trì (NFR-07) và an toàn xác thực (NFR-03): quản lý chuỗi kết nối SQL Server tập trung qua tệp cấu hình, đăng ký dịch vụ theo cơ chế Tiêm phụ thuộc (Dependency Injection), thiết lập xác thực phiên Cookie an toàn kèm phân quyền vai trò (RBAC), và sắp xếp chuẩn xác thứ tự đường ống Middleware.

Toàn bộ các thành phần truy cập dữ liệu và dịch vụ nghiệp vụ như ApplicationDbContext, IUnitOfWork, IPricingService, IBookingService và IReportService đều được đăng ký theo vòng đời Scoped — bảo đảm mỗi yêu cầu HTTP nhận một phiên làm việc cơ sở dữ liệu độc lập, an toàn luồng và tự động giải phóng tài nguyên ngay khi phản hồi kết thúc. Các tham số cấu hình trọng tâm được tổng hợp trong Bảng 4.4.


*Bảng 4.4: Cấu hình khởi tạo, tiêm phụ thuộc và chính sách bảo mật ứng dụng*

| Nhóm cấu hình | Thiết lập áp dụng trong LuxStay | Mục đích kỹ thuật và an toàn |
| --- | --- | --- |
| Kết nối CSDL | Đọc chuỗi kết nối DefaultConnection trỏ tới LuxStayDb từ tệp cấu hình môi trường. | Tách biệt thông số máy chủ CSDL khỏi mã nguồn, thuận tiện chuyển đổi giữa máy phát triển và máy chủ vận hành. |
| Dependency Injection | Đăng ký ApplicationDbContext, IUnitOfWork, IPricingService, IBookingService, IReportService với vòng đời Scoped. | Giảm phụ thuộc cứng giữa các tầng, dùng chung một ngữ cảnh giao dịch CSDL trong suốt một yêu cầu HTTP. |
| Xác thực Cookie & RBAC | Cấu hình Cookie Authentication kèm Claims vai trò (Admin, Host, Staff, Customer), cờ HttpOnly, SameSite=Lax và thời hạn phiên 12 giờ. | Ngăn chặn đánh cắp phiên đăng nhập qua XSS, hạn chế tấn công CSRF và kiểm tra phân quyền trên mọi đường dẫn quản trị. |
| Đường ống Middleware | Thứ tự chuẩn: Xử lý ngoại lệ & HSTS → Chuyển hướng HTTPS → Tệp tĩnh → Định tuyến → Xác thực → Phân quyền → Ánh xạ Controller. | Đảm bảo mọi yêu cầu tới phân hệ quản trị và giao dịch đều được mã hóa truyền tải, xác minh danh tính và kiểm soát quyền hạn. |


## 4.6. Cài đặt nghiệp vụ trọng tâm: Chống Overbooking và Tính giá động

Hai bài toán kỹ thuật cốt lõi quyết định độ tin cậy của hệ thống quản lý khách sạn và homestay (đáp ứng NFR-02 và quy tắc ở mục 3.6.3) là: (1) ngăn chặn tuyệt đối tình trạng đặt trùng phòng khi nhiều khách hàng cùng gửi yêu cầu vào cùng một phòng tại cùng thời điểm, và (2) tính toán chính xác, thống nhất tổng tiền thanh toán giữa cổng đặt phòng trực tuyến và quầy lễ tân.


### 4.6.1. Quy trình đặt phòng nguyên tử chống trùng lịch (Anti-Overbooking)

Triển khai đúng luồng trao đổi thông điệp ở Sơ đồ 3.4, khi khách hàng nhấn xác nhận đặt phòng, dịch vụ BookingService thực thi quy trình 6 bước liên hoàn trong một giao dịch cô lập mức cao nhất (Serializable Transaction):

- Bước 1 — Kiểm tra tính hợp lệ sơ bộ: Xác minh ngày nhận phòng từ ngày hiện tại trở đi, ngày trả phòng lớn hơn ngày nhận phòng ít nhất 1 đêm và số lượng khách không vượt quá sức chứa tối đa (MaxGuests) của hạng phòng.
- Bước 2 — Khởi tạo giao dịch cô lập mức Serializable: Mở giao dịch thông qua UnitOfWork nhằm tuần tự hóa các yêu cầu truy cập đồng thời trên cùng phạm vi dữ liệu phòng, ngăn chặn hoàn toàn hiện tượng đọc bóng (Phantom Read).
- Bước 3 — Kiểm tra giao khoảng thời gian: Đối chiếu mã phòng được chọn với mọi đơn đang hiệu lực (Pending, Confirmed, CheckedIn) theo điều kiện giao cắt chặt: (Ngày_Nhận_cũ < Ngày_Trả_mới) VÀ (Ngày_Trả_cũ > Ngày_Nhận_mới), cho phép khách mới nhận phòng lúc 14:00 cùng ngày khách cũ trả phòng lúc 12:00.
- Bước 4 — Xử lý xung đột (nếu có): Nếu phát hiện đơn trùng lịch, hệ thống lập tức hủy bỏ giao dịch (Rollback) và trả về thông báo xung đột (HTTP 409) gợi ý khách chọn phòng hoặc khung ngày khác.
- Bước 5 — Tính giá và khởi tạo đồng thời Đơn đặt phòng & Hóa đơn: Gọi PricingService lập bảng kê chi tiết, sinh mã đặt phòng chuẩn (LSX-YYMMDD) và số hiệu hóa đơn (INV-YYYY-XXXXXX), lưu đồng thời bản ghi Bookings, BookingServices và Invoices trong cùng phạm vi giao dịch.
- Bước 6 — Xác nhận giao dịch (Commit): Ghi nhận vĩnh viễn dữ liệu vào SQL Server và trả về phiếu xác nhận cho khách hàng; nếu phát sinh bất kỳ ngoại lệ nào ở giữa quá trình, toàn bộ thay đổi được hoàn tác tự động.


### 4.6.2. Cơ chế tính giá động theo lịch lưu trú, dịch vụ, voucher và thuế VAT

Dịch vụ PricingService đảm nhiệm việc tính toán tự động mọi khoản mục tài chính hoàn toàn ở phía máy chủ (server-side), không phụ thuộc vào số tiền gửi lên từ trình duyệt nhằm ngăn chặn hành vi can thiệp giá ở phía người dùng. Năm thành phần tính toán chuẩn hóa theo mục 3.6.3 được trình bày chi tiết trong Bảng 4.5.


*Bảng 4.5: Quy tắc tính giá động và lập bảng kê hóa đơn trong PricingService*

| Thành phần chi phí | Quy tắc xác định và điều kiện áp dụng | Vai trò trên Hóa đơn |
| --- | --- | --- |
| Tiền phòng theo từng đêm (RoomCharge) | Duyệt từng đêm lưu trú từ ngày nhận phòng đến trước ngày trả phòng: áp dụng giá cuối tuần (WeekendPrice) cho đêm Thứ Sáu và Thứ Bảy nếu hạng phòng có cấu hình riêng, các đêm còn lại áp dụng giá ngày thường. | Khoản mục cơ sở chính của hóa đơn, phản ánh sát biến động giá cuối tuần. |
| Dịch vụ bổ sung (ServiceCharge) | Cộng dồn số lượng nhân đơn giá chốt (BookingServices.UnitPrice) của các dịch vụ khách đặt trước và dịch vụ phát sinh ghi nhận thêm tại quầy lễ tân. | Tổng hợp minh bạch từng khoản dịch vụ, không bị sai lệch khi bảng giá niêm yết thay đổi về sau. |
| Khấu trừ khuyến mãi (DiscountAmount) | Kiểm tra mã Voucher tồn tại, còn trong thời hạn hiệu lực và chưa vượt giới hạn lượt dùng; khấu trừ theo tỷ lệ phần trăm trên tiền phòng không vượt mức giảm tối đa quy định. | Khấu trừ minh bạch trước thuế và tự động cập nhật số lượt đã sử dụng. |
| Thuế GTGT (TaxVAT) | Tính bằng 8% trên giá trị sau khi cộng tiền phòng, tiền dịch vụ và trừ khoản khuyến mãi hợp lệ: (RoomCharge + ServiceCharge − DiscountAmount) × 8%. | Đảm bảo tuân thủ chuẩn chứng từ hóa đơn dịch vụ lưu trú. |
| Tổng thanh toán (FinalAmount) | Bằng Tiền phòng + Tiền dịch vụ − Giảm giá + Thuế GTGT; số tiền còn phải thu lúc Check-out bằng Tổng thanh toán trừ khoản đặt cọc khách đã đóng trước. | Giá trị quyết toán chính thức lưu trên bảng Bookings và Invoices. |


## 4.7. Xây dựng phân hệ điều khiển và giao diện người dùng

Ở tầng ứng dụng web, các bộ điều khiển (Controllers) được tổ chức khớp hoàn toàn với ma trận phân quyền 4 vai trò (Bảng 3.2) gồm Khách vãng lai, Khách hàng (Customer), Lễ tân / Chủ cơ sở (Staff / Host) và Quản trị viên (Admin). Tập dữ liệu khởi tạo mẫu gồm 30 cơ sở khách sạn và homestay tiêu biểu trải dài 3 miền Bắc – Trung – Nam được nạp tự động qua lớp DbInitializer ngay lần khởi chạy đầu tiên. Phân công chức năng các bộ điều khiển được tổng hợp trong Bảng 4.6.


*Bảng 4.6: Phân công chức năng các bộ điều khiển (Controllers) và cơ chế bảo vệ*

| Phân hệ Controller | Phạm vi quyền truy cập | Chức năng nghiệp vụ chính đảm nhiệm |
| --- | --- | --- |
| HomeController & HomestayController | Công khai (Mọi người dùng) | Hiển thị trang chủ, danh mục 3 vùng miền, bộ lọc tìm kiếm phòng trống đa tiêu chí (FR-01 đến FR-04) và trang chi tiết cơ sở, hạng phòng, tiện nghi, đánh giá. |
| AuthController | Công khai / Đã đăng nhập | Xử lý đăng ký khách hàng mới, đăng nhập xác thực mật khẩu băm có salt, cập nhật hồ sơ cá nhân, cấp phát Cookie kèm Claims vai trò và đăng xuất an toàn (FR-05, FR-06). |
| BookingController & ReviewController | Khách hàng (Customer+) | Tiếp nhận đặt phòng trực tuyến, chọn dịch vụ bổ sung, áp dụng Voucher, xem lịch sử đơn và hóa đơn, hủy phòng theo mốc 48 giờ và gửi đánh giá thang 1–10 sau khi hoàn tất lưu trú (FR-07 đến FR-12). |
| AdminController (Dashboard & Vận hành) | Lễ tân / Chủ cơ sở (Staff, Host) và Quản trị (Admin) | Hiển thị bảng điều khiển KPI doanh thu/công suất, sơ đồ phòng trực quan Room Rack, duyệt đơn, thực hiện Check-in, thêm dịch vụ phát sinh, Check-out và cập nhật buồng phòng (FR-13 đến FR-18). |
| Admin Quản trị Danh mục & Hệ thống | Chủ cơ sở (phạm vi cơ sở) / Quản trị viên (toàn hệ thống) | Thực hiện quản trị Khu vực, Cơ sở lưu trú, Hạng phòng, Phòng vật lý, Tiện nghi, Dịch vụ, Khuyến mãi, phân quyền người dùng RBAC và báo cáo tổng hợp (FR-19 đến FR-22). |

Về mặt giao diện, 6 màn hình trọng tâm đã thiết kế ở mục 3.7 (Hình 3.1 đến Hình 3.6) được hiện thực hóa trên bộ khung bố cục dùng chung (_Layout) với bảng màu thống nhất xanh navy đậm cho thanh điều hướng và tiêu đề, nền trắng sáng làm nổi bật thông tin phòng và điểm nhấn vàng đồng cho các nút hành động chính. Hệ lưới 12 cột của Bootstrap 5 kết hợp kiểm tra hợp lệ phía trình duyệt bằng JavaScript giúp giao diện hiển thị mạch lạc từ máy tính bàn tại quầy lễ tân đến điện thoại di động của khách hàng (đáp ứng NFR-05 và NFR-06).


## 4.8. Quy trình cài đặt môi trường, khởi tạo cơ sở dữ liệu và triển khai

Nhờ vận hành trên nền tảng đa hệ điều hành .NET 8.0 và sử dụng cơ chế EF Core Migrations, quá trình cài đặt môi trường phát triển, khởi tạo cơ sở dữ liệu LuxStayDb cũng như triển khai thử nghiệm hệ thống được chuẩn hóa thành 4 giai đoạn rõ ràng như trình bày trong Bảng 4.7.


*Bảng 4.7: Quy trình 4 giai đoạn cài đặt môi trường và triển khai hệ thống LuxStay*

| Giai đoạn | Công việc thực hiện | Điều kiện hoàn thành / Kết quả kiểm chứng |
| --- | --- | --- |
| Giai đoạn 1: Chuẩn bị môi trường | Cài đặt .NET 8.0 SDK, hệ quản trị Microsoft SQL Server (LocalDB, Express hoặc bản tiêu chuẩn) và công cụ dòng lệnh EF Core. | Môi trường nhận diện đúng phiên bản .NET 8.0 và dịch vụ SQL Server đang hoạt động ổn định. |
| Giai đoạn 2: Khôi phục thư viện & Cấu hình | Khôi phục toàn bộ các gói thư viện NuGet cho hai dự án Core.Database và homestayweb; cập nhật chuỗi kết nối cơ sở dữ liệu phù hợp máy chủ đích. | Quá trình khôi phục gói thành công không xung đột phiên bản; chuỗi kết nối trỏ đúng tới LuxStayDb. |
| Giai đoạn 3: Khởi tạo lược đồ CSDL & Nạp dữ liệu mẫu | Thực thi EF Core Migrations để tự động tạo mới cơ sở dữ liệu gồm 13 bảng, các khóa ngoại, ràng buộc duy nhất và chỉ mục tối ưu; chạy DbInitializer nạp 30 cơ sở lưu trú mẫu. | Cơ sở dữ liệu LuxStayDb có đủ 13 bảng chuẩn 3NF, đầy đủ quan hệ tham chiếu và dữ liệu mẫu 3 miền sẵn sàng. |
| Giai đoạn 4: Biên dịch, Khởi chạy & Nghiệm thu | Biên dịch dự án ở chế độ phát hành, kích hoạt chứng chỉ HTTPS, khởi chạy ứng dụng web và kiểm tra toàn bộ luồng nghiệp vụ khách hàng – lễ tân – quản trị. | Ứng dụng phản hồi ổn định qua HTTPS, toàn bộ 22 yêu cầu chức năng và cơ chế phân quyền hoạt động chính xác. |


# CHƯƠNG 5: KIỂM THỬ VÀ ĐÁNH GIÁ HỆ THỐNG


## 5.1. Chiến lược, phạm vi và môi trường kiểm thử

Để bảo đảm hệ thống LuxStay đáp ứng đầy đủ 22 yêu cầu chức năng (FR-01 đến FR-22) và 8 yêu cầu phi chức năng (NFR-01 đến NFR-08) đã đặc tả ở Chương 3, công tác kiểm thử được thực hiện theo chiến lược đa tầng trên môi trường .NET 8.0 kết hợp SQL Server LocalDB/Express:

- Kiểm thử đơn vị (Unit Testing với xUnit & Moq): Kiểm tra logic tính giá động ngày thường/cuối tuần, khấu trừ mã khuyến mãi (Voucher), tính thuế GTGT 8% và các quy tắc chuyển trạng thái Booking/Room.
- Kiểm thử tích hợp (Integration Testing): Kiểm tra hoạt động phối hợp giữa ApplicationDbContext, Repository, UnitOfWork và SQL Server; đặc biệt mô phỏng 2 luồng đặt phòng cùng thời điểm trên một RoomId để xác nhận cơ chế khóa Serializable chống Overbooking (NFR-02).
- Kiểm thử chức năng hộp đen (Functional Black-box Testing): Thực thi 20 kịch bản kiểm thử (TC-01 đến TC-20) bao phủ toàn bộ 4 nhóm tác nhân và 10 Use Case trọng tâm.
- Kiểm thử bảo mật (Security Testing): Thử nghiệm chèn chuỗi SQL Injection vào ô tìm kiếm, chèn mã kịch bản vào ô nhận xét đánh giá (XSS), gửi yêu cầu POST thiếu AntiForgeryToken (CSRF) và truy cập trái phép đường dẫn quản trị bằng tài khoản Customer (NFR-03).
- Kiểm thử hiệu năng chịu tải (Load Testing): Đo thời gian phản hồi trung bình (ms) ở các mức 50, 100, 200, 300 và 500 người dùng truy cập đồng thời (CCU) để đối chiếu ngưỡng SLA dưới 300 ms (NFR-01).


## 5.2. Danh sách kịch bản kiểm thử chi tiết (Test Cases)

Bảng 5.1 tổng hợp 20 kịch bản kiểm thử chức năng và bảo mật trọng tâm cùng dữ liệu đầu vào, kết quả mong đợi và trạng thái nghiệm thu sau quá trình chạy thử nghiệm hệ thống.


*Bảng 5.1: Bảng kịch bản kiểm thử chức năng và bảo mật hệ thống LuxStay (TC-01 đến TC-20)*

| Mã TC | Chức năng kiểm thử | Dữ liệu đầu vào / Thao tác | Kết quả mong đợi | Trạng thái |
| --- | --- | --- | --- | --- |
| TC-01 | Hiển thị trang chủ (FR-01) | Truy cập GET / với CSDL đã nạp 30 cơ sở mẫu | Hiển thị danh sách cơ sở lưu trú theo lưới 3 cột, định dạng giá VNĐ chuẩn, tương thích đa thiết bị. | Đạt (Pass) |
| TC-02 | Tìm kiếm phòng trống (FR-02) | Chọn Miền Bắc, CheckIn = 26/12, CheckOut = 28/12, 2 khách | Chỉ trả về các cơ sở Miền Bắc có phòng đủ sức chứa và không trùng lịch. | Đạt (Pass) |
| TC-03 | Lọc đa tiêu chí (FR-03) | Miền Trung, Loại = Homestay, Giá ≤ 2.500.000đ, Tiện nghi = Gần biển | Trả về đúng các cơ sở thỏa mãn đồng thời mọi điều kiện lọc đã chọn. | Đạt (Pass) |
| TC-04 | Kiểm tra ngày không hợp lệ | Nhập CheckIn = 28/12/2026, CheckOut = 26/12/2026 | Từ chối truy vấn và hiển thị cảnh báo lỗi ngay dưới ô chọn ngày. | Đạt (Pass) |
| TC-05 | Đăng ký tài khoản mới (FR-05) | Họ tên, Email mới, SĐT hợp lệ, Mật khẩu ≥ 8 ký tự | Tạo tài khoản Role = Customer, PasswordHash đã băm có salt, đăng nhập thành công. | Đạt (Pass) |
| TC-06 | Đăng ký trùng Email | Nhập Email đã tồn tại trong bảng Users | Báo lỗi trùng Email, không ghi thêm bản ghi trùng vào CSDL. | Đạt (Pass) |
| TC-07 | Đăng nhập sai mật khẩu (FR-06) | Email đúng, mật khẩu sai 3 lần liên tiếp | Từ chối đăng nhập, hiển thị thông báo lỗi rõ ràng và không tạo phiên. | Đạt (Pass) |
| TC-08 | Đặt phòng hợp lệ (FR-07) | Khách hàng chọn P101 (Mây Homestay), 2 đêm (26–28/12), 2 khách | Sinh mã LSX-261201, lưu Booking (Pending) & Invoice tạm tính trong 1 giao dịch. | Đạt (Pass) |
| TC-09 | Tính giá cuối tuần & VAT 8% | Đặt 2 đêm Thứ Sáu + Thứ Bảy, giá cuối tuần 3.000.000đ/đêm | Tiền phòng = 6.000.000đ, VAT 8% = 480.000đ, Tổng thanh toán = 6.480.000đ. | Đạt (Pass) |
| TC-10 | Áp dụng Voucher hợp lệ (FR-09) | Nhập mã LUXSTAY15 (giảm 15%, còn hạn và còn lượt dùng) | Tự động khấu trừ 15% tiền phòng trước thuế và cập nhật hóa đơn chính xác. | Đạt (Pass) |
| TC-11 | Mã Voucher hết hạn | Nhập mã SUMMER2025 (quá ngày hết hạn hiệu lực) | Không áp dụng giảm giá, hiển thị thông báo mã không hợp lệ và giữ nguyên giá gốc. | Đạt (Pass) |
| TC-12 | Chống Overbooking đồng thời (NFR-02) | 2 phiên cùng gửi POST đặt Room P101 trùng ngày trong cùng 10 ms | Đúng 1 đơn thành công; đơn còn lại Rollback và báo xung đột lịch HTTP 409. | Đạt (Pass) |
| TC-13 | Hủy phòng trước 48 giờ (FR-11) | Khách hàng hủy đơn Confirmed cách ngày nhận phòng 5 ngày | Booking chuyển sang Cancelled, lịch phòng được giải phóng ngay lập tức. | Đạt (Pass) |
| TC-14 | Cấm hủy khi đã Check-in | Khách hàng gửi yêu cầu hủy đơn đang ở trạng thái CheckedIn | Hệ thống từ chối thao tác và giữ nguyên trạng thái đơn. | Đạt (Pass) |
| TC-15 | Check-in & Giao phòng (FR-15) | Lễ tân đối chiếu CCCD và nhấn Check-in cho đơn đã Confirmed | Booking → CheckedIn, lưu ActualCheckIn, phòng vật lý → Occupied. | Đạt (Pass) |
| TC-16 | Thêm dịch vụ & Check-out (FR-16, FR-17) | Lễ tân thêm Spa (800.000đ) + Đưa đón (400.000đ) và nhấn Check-out | Invoice cộng đủ ServiceCharge = 1.200.000đ, PaidStatus = Paid, phòng → Cleaning. | Đạt (Pass) |
| TC-17 | Đánh giá xác thực (FR-12) | Khách gửi Review 10/10 cho đơn đã hoàn tất trả phòng | Lưu Review (1 đơn/1 đánh giá), cập nhật tự động RatingAvg và ReviewsCount. | Đạt (Pass) |
| TC-18 | Kiểm thử phân quyền RBAC (FR-21) | Tài khoản Role = Customer truy cập trực tiếp /Admin/Dashboard | Chặn truy cập và chuyển hướng về trang từ chối quyền /Auth/AccessDenied (HTTP 403). | Đạt (Pass) |
| TC-19 | Kiểm thử chống SQLi & XSS (NFR-03) | Nhập chuỗi SQL vào ô tìm kiếm và thẻ <script> vào nội dung nhận xét | EF Core tham số hóa an toàn; Razor mã hóa thẻ kịch bản thành văn bản thuần. | Đạt (Pass) |
| TC-20 | Kiểm thử chống CSRF (NFR-03) | Gửi yêu cầu POST /Admin/CheckOut không kèm AntiForgeryToken | Máy chủ từ chối yêu cầu với mã lỗi HTTP 400 Bad Request. | Đạt (Pass) |


## 5.3. Đánh giá hiệu năng và mô phỏng kết quả vận hành

Bên cạnh kiểm thử chức năng, hệ thống được chạy mô phỏng tải hỗn hợp (70% tìm kiếm và xem chi tiết, 20% thao tác Dashboard quản trị và 10% tạo đơn đặt phòng có giao dịch Serializable) trên tập dữ liệu 30 cơ sở lưu trú (120 phòng vật lý) và 10.000 bản ghi giao dịch lịch sử. Kết quả mô phỏng doanh thu – công suất phòng 12 tháng cùng biểu đồ thời gian phản hồi kiểm thử tải được minh họa tại Hình 5.1 và tổng hợp chi tiết trong Bảng 5.2.


![Hình 5.1: Biểu đồ mô phỏng Doanh thu – Công suất phòng 12 tháng và Kết quả kiểm thử tải ASP.NET Core 8](diagrams/fig12_analytics_performance.png)

*Hình 5.1: Biểu đồ mô phỏng Doanh thu – Công suất phòng 12 tháng và Kết quả kiểm thử tải ASP.NET Core 8*


*Bảng 5.2: Kết quả đo thời gian phản hồi trung bình (ms) theo số người dùng đồng thời (CCU)*

| Mức tải đồng thời (CCU) | Tìm kiếm & Lọc (AsNoTracking) | Trang quản trị Dashboard | Tạo Booking (Serializable Tx) | Tỷ lệ lỗi HTTP 5xx | Đánh giá so với NFR-01 (<300 ms) |
| --- | --- | --- | --- | --- | --- |
| 50 CCU | 42 ms | 68 ms | 75 ms | 0,00% | Đạt vượt mức |
| 100 CCU | 58 ms | 92 ms | 102 ms | 0,00% | Đạt vượt mức |
| 200 CCU | 86 ms | 134 ms | 148 ms | 0,00% | Đạt mục tiêu NFR-01 |
| 300 CCU | 118 ms | 185 ms | 210 ms | 0,00% | Đạt mục tiêu |
| 500 CCU | 165 ms | 248 ms | 295 ms | 0,00% | Đạt ngưỡng SLA (<300 ms) |

Kết quả thử nghiệm cho thấy các chỉ mục tổng hợp (Bảng 3.23) kết hợp truy vấn AsNoTracking phát huy hiệu quả rõ rệt: ngay cả ở mức tải 500 người dùng truy cập đồng thời — vượt xa nhu cầu vận hành thực tế của một chuỗi 30 đến 50 cơ sở khách sạn và homestay quy mô vừa và nhỏ — thời gian phản hồi tìm kiếm chỉ ở mức 165 ms và giao dịch tạo đơn đặt phòng hoàn tất trong 295 ms với tỷ lệ lỗi hệ thống 0% và không xảy ra bất kỳ trường hợp trùng lịch phòng nào.


## 5.4. Đánh giá mức độ hoàn thành so với mục tiêu đề ra

Đối chiếu với các mục tiêu đặt ra ở Phần Mở đầu và danh mục yêu cầu ở Chương 3, hệ thống LuxStay đã hoàn thành đầy đủ các mục tiêu về khảo sát nghiệp vụ, chuẩn hóa cơ sở dữ liệu LuxStayDb 13 bảng đạt chuẩn 3NF, xây dựng hoàn chỉnh kiến trúc phân tầng trên .NET 8.0, đáp ứng trọn vẹn 22 yêu cầu chức năng (FR-01 đến FR-22), 8 yêu cầu phi chức năng (NFR-01 đến NFR-08) và vượt qua 20/20 kịch bản kiểm thử chức năng, bảo mật và hiệu năng.


# PHẦN KẾT LUẬN


## 1. Kết quả đạt được

Sau quá trình nghiên cứu, khảo sát nghiệp vụ thực tế, phân tích thiết kế và triển khai kiểm thử, đề tài “Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay” đã đạt được những kết quả chính sau trên cả phương diện học thuật lẫn khả năng ứng dụng thực tiễn:

- Về mặt phân tích – thiết kế: Hoàn thiện bộ hồ sơ đặc tả phần mềm gồm 22 yêu cầu chức năng (FR-01 đến FR-22), ma trận phân quyền RBAC 4 vai trò, 8 yêu cầu phi chức năng (NFR-01 đến NFR-08), 14 Use Case (đặc tả chi tiết 10 Use Case trọng tâm), 9 sơ đồ UML – kiến trúc – ERD (Sơ đồ 3.1 đến Sơ đồ 3.9) và cơ sở dữ liệu LuxStayDb 13 bảng đạt chuẩn 3NF.
- Về mặt kiến trúc phần mềm: Tổ chức hệ thống phân tầng rõ ràng giữa thư viện dữ liệu lõi Core.Database và ứng dụng web homestayweb; áp dụng hiệu quả mẫu thiết kế Generic Repository, Specialized Repository, Unit of Work và Dependency Injection trên nền tảng .NET 8.0.
- Về mặt nghiệp vụ thực tiễn: Giải quyết trọn vẹn các bài toán cốt lõi của khách sạn nhỏ và homestay gồm chống đặt trùng phòng (Overbooking) bằng giao dịch Serializable, quản lý trạng thái phòng trực quan (Room Rack), tính giá động theo cuối tuần – dịch vụ – voucher – thuế GTGT 8% và thống kê doanh thu/công suất.
- Về mặt giao diện và bảo mật: Thiết kế và cài đặt 6 khung giao diện chức năng đồng bộ, tương thích đa thiết bị (Hình 3.1 đến Hình 3.6), bảo vệ dữ liệu theo các nguyên tắc an toàn web (RBAC, băm mật khẩu có salt, chống SQL Injection, XSS và CSRF) và đạt 20/20 kịch bản kiểm thử.


## 2. Những hạn chế còn tồn tại

Bên cạnh các kết quả đạt được, do giới hạn về thời gian thực hiện và phạm vi môi trường thử nghiệm học thuật, hệ thống vẫn còn một số hạn chế cần tiếp tục hoàn thiện trước khi triển khai thương mại diện rộng:

- Chức năng thanh toán trực tuyến hiện dừng ở mức mô phỏng giao dịch QR và xác nhận đặt cọc tại quầy, chưa kết nối trực tiếp cổng thanh toán thương mại như VNPay, MoMo hoặc thẻ quốc tế.
- Chưa tích hợp cơ chế đồng bộ lịch hai chiều tự động (Channel Manager qua chuẩn iCal/OTA API) với các sàn đặt phòng quốc tế như Booking.com, Agoda và Airbnb.
- Thông báo nhắc lịch Check-in/Check-out hiện hiển thị trực tiếp trên hệ thống web, chưa tích hợp gửi tự động qua Email SMTP diện rộng, SMS Brandname hoặc Zalo ZNS.
- Chưa xây dựng ứng dụng di động gốc (Native Mobile App) riêng biệt cho nhân viên buồng phòng cập nhật trạng thái dọn phòng tức thời khi di chuyển giữa các tầng.


## 3. Hướng phát triển trong tương lai

Nhờ kiến trúc tách biệt giữa tầng dữ liệu lõi và tầng trình diễn, hệ thống LuxStay có thể mở rộng thuận lợi theo các hướng phát triển sau:

- Tích hợp cổng thanh toán trực tuyến (VNPay QR, MoMo, thẻ quốc tế) kèm cơ chế tự động đối soát giao dịch và tự động hủy đơn quá hạn giữ chỗ bằng tác vụ nền (Background Worker).
- Phát triển phân hệ Channel Manager đồng bộ lịch phòng trống và bảng giá thời gian thực với Airbnb, Booking.com, Traveloka để mở rộng kênh bán hàng mà vẫn chống Overbooking xuyên kênh.
- Mở rộng tầng RESTful Web API trên nền .NET 8 dùng chung Core.Database để phục vụ ứng dụng di động (Flutter hoặc .NET MAUI) cho cả khách hàng đặt phòng lẫn nhân viên buồng phòng.
- Nghiên cứu ứng dụng học máy (Machine Learning) nhằm gợi ý cơ sở lưu trú phù hợp theo hành vi tìm kiếm và hỗ trợ đề xuất giá phòng linh hoạt theo mùa vụ.
- Kết nối khóa cửa thông minh cấp mã PIN tạm thời theo khung giờ nhận – trả phòng để hướng tới mô hình tự nhận phòng không chạm (Self Check-in).


# PHỤ LỤC


## Phụ lục A: Danh mục 30 cơ sở Homestay tiêu biểu trên hệ thống LuxStay

Bảng PL.1 liệt kê đầy đủ 30 cơ sở lưu trú mẫu được thiết kế trong hệ thống LuxStay làm tập dữ liệu khởi tạo (Seed Data) phân bổ trên cả 3 khu vực Bắc – Trung – Nam.


*Bảng PL.1: Danh sách 30 cơ sở lưu trú mẫu của hệ thống LuxStay*

| ID | Tên cơ sở lưu trú | Khu vực | Giá cơ bản/đêm (VNĐ) | Điểm (10) | Lượt đánh giá |
| --- | --- | --- | --- | --- | --- |
| 1 | Mây Homestay – Sa Pa | Miền Bắc | 2.500.000 | 9.0 | 142 |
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


## Phụ lục B: Đặc tả chỉ mục tối ưu CSDL và tiêu chí tổng hợp báo cáo doanh thu

Để đảm bảo tốc độ kiểm tra phòng trống và tổng hợp báo cáo thống kê theo khu vực đạt hiệu năng cao trên SQL Server, hệ thống thiết lập chỉ mục tổng hợp (Non-Clustered Covering Index) trên bảng Bookings gồm các cột khóa (RoomId, Status, CheckInDate, CheckOutDate) kèm các cột bao phủ (BookingCode, UserId, TotalAmount). Báo cáo tổng hợp doanh thu theo khu vực liên kết 4 bảng (Regions, Homestays, Bookings, Invoices), chỉ ghi nhận các đơn đã nhận phòng/trả phòng/hoàn tất và hóa đơn đã đặt cọc hoặc thanh toán đủ. Các chỉ tiêu tính toán được chuẩn hóa trong Bảng PL.2.


*Bảng PL.2: Đặc tả các chỉ tiêu tổng hợp báo cáo doanh thu và công suất theo khu vực*

| Chỉ tiêu báo cáo | Nguồn dữ liệu liên kết | Phương pháp tổng hợp và điều kiện lọc |
| --- | --- | --- |
| Khu vực địa lý | Bảng Regions | Phân nhóm thống kê theo 3 khu vực: Miền Bắc, Miền Trung và Miền Nam. |
| Tổng số đơn hợp lệ | Bảng Bookings | Đếm số mã đơn duy nhất có trạng thái CheckedIn, CheckedOut hoặc Completed trong kỳ báo cáo. |
| Tổng số đêm phòng bán | Bảng Bookings | Cộng tổng số đêm lưu trú giữa ngày nhận phòng và ngày trả phòng của các đơn hợp lệ. |
| Doanh thu tiền phòng | Bảng Invoices | Tổng hợp khoản tiền phòng (RoomCharge) từ các hóa đơn trạng thái DepositPaid hoặc Paid. |
| Doanh thu dịch vụ bổ sung | Bảng Invoices | Tổng hợp khoản dịch vụ phát sinh (ServiceCharge) gồm ăn sáng, spa, đưa đón và tiện ích tại quầy. |
| Tổng thực thu | Bảng Invoices | Tổng giá trị quyết toán cuối cùng (FinalAmount) sau khuyến mãi và thuế GTGT 8%, sắp xếp giảm dần. |
| Điểm đánh giá trung bình | Bảng Homestays | Tính trung bình cộng điểm xếp hạng chất lượng (thang 1–10) của các cơ sở thuộc từng khu vực. |


## Phụ lục C: Danh mục định tuyến (Routes & Endpoints) toàn hệ thống

Bảng PL.3 tổng hợp danh mục các đường dẫn định tuyến (URL Routes) và phân quyền truy cập tương ứng giữa các bộ điều khiển trong ứng dụng web LuxStay.


*Bảng PL.3: Danh mục đường dẫn URL và quyền truy cập của ứng dụng LuxStay*

| HTTP Method | Đường dẫn (Route) | Controller / Action | Quyền truy cập | Chức năng chính |
| --- | --- | --- | --- | --- |
| GET | / | HomeController.Index | Công khai | Trang chủ & danh sách 30 cơ sở Khách sạn – Homestay tiêu biểu |
| GET | /Homestay/Search | HomestayController.Search | Công khai | Tìm kiếm và lọc phòng trống đa tiêu chí theo ngày, giá, tiện nghi |
| GET | /Homestay/Details/{id} | HomestayController.Details | Công khai | Xem chi tiết cơ sở lưu trú, hạng phòng, tiện nghi và đánh giá |
| GET/POST | /Auth/Register | AuthController.Register | Công khai | Đăng ký tài khoản khách hàng mới |
| GET/POST | /Auth/Login | AuthController.Login | Công khai | Đăng nhập xác thực Cookie + Claims theo vai trò |
| POST | /Auth/Logout | AuthController.Logout | Đã đăng nhập | Đăng xuất và xóa phiên đăng nhập |
| GET/POST | /Booking/Create | BookingController.Create | Customer+ | Tạo đơn đặt phòng chống trùng lịch + Dịch vụ + Voucher |
| GET | /Booking/MyBookings | BookingController.MyBookings | Customer+ | Xem lịch sử đặt phòng và hóa đơn cá nhân |
| POST | /Booking/Cancel/{id} | BookingController.Cancel | Customer+ | Hủy đơn đặt phòng theo chính sách mốc 48 giờ |
| POST | /Review/Create | ReviewController.Create | Customer+ | Gửi đánh giá thang 1–10 cho đơn đã hoàn tất lưu trú |
| GET | /Admin/Dashboard | AdminController.Dashboard | Host, Staff, Admin | Bảng điều khiển KPI, doanh thu và sơ đồ phòng Room Rack |
| POST | /Admin/CheckIn/{id} | AdminController.CheckIn | Host, Staff, Admin | Thực hiện nhận phòng và chuyển phòng sang Occupied |
| POST | /Admin/CheckOut/{id} | AdminController.CheckOut | Host, Staff, Admin | Tất toán dịch vụ phát sinh, xuất hóa đơn, chuyển phòng Cleaning |
| GET/POST | /Admin/Homestays | AdminHomestayController | Host, Admin | Quản lý cơ sở lưu trú, hạng phòng, phòng vật lý và tiện nghi |
| GET/POST | /Admin/Promotions | AdminPromotionController | Admin | Quản lý mã khuyến mãi, mức giảm và giới hạn lượt dùng |
| GET/POST | /Admin/Users | AdminUserController | Admin | Quản lý tài khoản người dùng và phân quyền vai trò RBAC |


# TÀI LIỆU THAM KHẢO


**Tiếng Việt**

[1] Nguyễn Văn Ba (2021), Phát triển hệ thống hướng đối tượng với UML 2.0 và C++, Nhà xuất bản Đại học Quốc gia Hà Nội.

[2] Cục Du lịch Quốc gia Việt Nam (2025), Báo cáo thường niên Du lịch Việt Nam và xu hướng chuyển đổi số ngành lưu trú, Nhà xuất bản Văn hóa – Thông tin.

[3] Đặng Văn Đức (2022), Phân tích thiết kế hướng đối tượng bằng UML, Nhà xuất bản Giáo dục Việt Nam.

[4] Phạm Hữu Khang (2024), Lập trình ứng dụng Web với ASP.NET Core và SQL Server, Nhà xuất bản Khoa học và Kỹ thuật.


**Tiếng Anh**

[5] Bootstrap Team (2025), Bootstrap 5.3 Official Documentation — Responsive Grid System and UI Components, https://getbootstrap.com/docs/5.3/.

[6] Fowler, M. (2002), Patterns of Enterprise Application Architecture, Addison-Wesley Professional.

[7] Freeman, A. (2024), Pro ASP.NET Core 7 & 8: Develop Cloud-Ready Web Applications Using MVC, Blazor, and Razor Pages (10th Edition), Apress.

[8] Microsoft Learn (2025), ASP.NET Core 8.0 Official Documentation — MVC, Dependency Injection, Middleware and Security, Microsoft Corporation, https://learn.microsoft.com/en-us/aspnet/core/.

[9] Microsoft Learn (2025), Entity Framework Core 8.0 Documentation — Modeling, Migrations, Querying and Transactions, Microsoft Corporation, https://learn.microsoft.com/en-us/ef/core/.

[10] OWASP Foundation (2024), OWASP Top 10 Web Application Security Risks, https://owasp.org/www-project-top-ten/.
