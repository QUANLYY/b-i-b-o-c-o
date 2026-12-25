# BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH
## Đề tài: Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay

- **Trường:** Trường Đại học Kinh tế Công nghiệp Long An (DLA) – Khoa Công nghệ Thông tin
- **File Word (`.docx`):** [BaoCao_QuanLy_KhachSan_Homestay.docx](BaoCao_QuanLy_KhachSan_Homestay.docx)
- **File PDF (`.pdf`):** [BaoCao_QuanLy_KhachSan_Homestay.pdf](BaoCao_QuanLy_KhachSan_Homestay.pdf)
- **Tiến độ cập nhật:** Đợt 3/12 – Tổng 12 trang A4

---

## MỤC LỤC

- **LỜI MỞ ĐẦU**
  - 1. Lý do chọn đề tài
  - 2. Mục tiêu của đề tài
  - 3. Đối tượng và phạm vi nghiên cứu
  - 4. Phương pháp nghiên cứu
  - 5. Bố cục nội dung từ Chương 1 đến Chương 3
- **CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG**
  - 1.1. Tổng quan về mô hình kinh doanh Khách sạn và Homestay hiện nay

---


# LỜI MỞ ĐẦU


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

Trong khuôn khổ phần nội dung từ Chương 1 đến hết Chương 3 của báo cáo, phạm vi thực hiện tập trung vào: khảo sát hiện trạng và đề xuất giải pháp (Chương 1); trình bày cơ sở lý thuyết và công nghệ nền tảng (Chương 2); phân tích yêu cầu, mô hình hóa UML, thiết kế kiến trúc, thiết kế chi tiết cơ sở dữ liệu và thiết kế bộ khung giao diện chức năng của hệ thống (Chương 3). Các nghiệp vụ thanh toán ngân hàng thực tế hoặc đồng bộ tự động hai chiều với các sàn quốc tế được đề cập ở mức định hướng mở rộng.


## 4. Phương pháp nghiên cứu

- Phương pháp khảo sát và thu thập tài liệu: Tìm hiểu quy trình làm việc tại quầy lễ tân, đối chiếu tính năng giữa các nền tảng đang phổ biến như Booking.com, Airbnb, EzCloud và KiotViet Hotel.
- Phương pháp phân tích thiết kế hướng đối tượng: Sử dụng chuẩn UML 2.5 để đặc tả rõ hành vi người dùng, luồng dữ liệu và cấu trúc thực thể trước khi đi vào cài đặt.
- Phương pháp chuẩn hóa cơ sở dữ liệu quan hệ: Áp dụng các dạng chuẩn 1NF, 2NF, 3NF để loại bỏ dư thừa dữ liệu, thiết lập khóa ngoại và các ràng buộc nghiệp vụ chặt chẽ.


## 5. Bố cục nội dung từ Chương 1 đến Chương 3

Phần nội dung phân tích và thiết kế của báo cáo được trình bày theo trình tự logic gồm 3 chương chính:

- Chương 1 — Tổng quan về đề tài và khảo sát hiện trạng: Phân tích đặc điểm thị trường lưu trú trong nước, mô tả quy trình nghiệp vụ thực tế, chỉ rõ bất cập của cách quản lý thủ công, so sánh một số phần mềm hiện có và xác định giải pháp đề xuất.
- Chương 2 — Cơ sở lý thuyết và công nghệ sử dụng: Trình bày nền tảng lý thuyết về UML, mô hình ASP.NET Core MVC trên .NET 8, Entity Framework Core, mẫu thiết kế Repository – Unit of Work, Microsoft SQL Server, thiết kế giao diện web đáp ứng và bảo mật ứng dụng web cơ bản.
- Chương 3 — Phân tích và thiết kế hệ thống: Đặc tả chi tiết các yêu cầu chức năng và phi chức năng, xây dựng sơ đồ Use Case kèm bảng đặc tả, các sơ đồ hành vi (Activity, Sequence, State), sơ đồ kiến trúc – lớp, thiết kế chi tiết 13 bảng cơ sở dữ liệu, quy tắc tính giá – chống trùng phòng và 6 khung hình ảnh giao diện chức năng.


# CHƯƠNG 1: TỔNG QUAN VỀ ĐỀ TÀI VÀ KHẢO SÁT HIỆN TRẠNG


## 1.1. Tổng quan về mô hình kinh doanh Khách sạn và Homestay hiện nay

Sự phục hồi mạnh mẽ của du lịch nội địa và quốc tế kéo theo sự thay đổi rõ rệt trong cách lựa chọn nơi lưu trú của du khách. Bên cạnh các khách sạn truyền thống nằm ở trung tâm thành phố, nhiều gia đình và nhóm bạn trẻ có xu hướng chọn khách sạn boutique quy mô nhỏ hoặc các căn homestay, villa nghỉ dưỡng có không gian riêng tư, gần gũi cảnh quan tự nhiên và đầy đủ tiện nghi sinh hoạt.

Đặc điểm nổi bật của thị trường lưu trú tại Việt Nam là sự phân hóa khá rõ theo vùng địa lý và mùa vụ du lịch. Ở khu vực miền Bắc (Sa Pa, Mộc Châu, Hạ Long, Hà Nội, Ninh Bình), lượng khách tập trung mạnh vào mùa thu – đông và các dịp lễ cuối năm. Khu vực miền Trung (Huế, Đà Nẵng, Hội An, Nha Trang) thường đạt công suất phòng cao nhất vào mùa hè từ tháng 4 đến tháng 8. Trong khi đó, các điểm đến miền Nam và Tây Nguyên (Đà Lạt, Vũng Tàu, Mũi Né, Cần Thơ, Côn Đảo, Phú Quốc) đón khách đều quanh năm, đặc biệt đông vào các dịp cuối tuần.

Qua tổng hợp tài liệu ngành và khảo sát nhóm nhỏ các cơ sở lưu trú quy mô dưới 40 phòng, tỷ lệ đơn vị vẫn quản lý thủ công bằng sổ sách, Excel và tin nhắn còn chiếm gần một nửa (46%), trong khi số cơ sở sở hữu website đặt phòng trực tiếp kết nối đồng bộ với phần mềm quản lý nội bộ mới chỉ đạt khoảng 9%. Hình 1 dưới đây minh họa hiện trạng phương thức quản lý và biến động công suất phòng theo quý tại 3 khu vực.


![Hình 1: Hiện trạng phương thức quản lý cơ sở lưu trú nhỏ và biến động công suất phòng theo mùa vụ](diagrams/fig00_market_overview.png)

*Hình 1: Hiện trạng phương thức quản lý cơ sở lưu trú nhỏ và biến động công suất phòng theo mùa vụ*
