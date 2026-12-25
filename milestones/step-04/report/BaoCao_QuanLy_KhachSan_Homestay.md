# BÁO CÁO ĐỒ ÁN CHUYÊN NGÀNH
## Đề tài: Phân tích, thiết kế Hệ thống Quản lý Khách sạn và Homestay LuxStay

- **Trường:** Trường Đại học Kinh tế Công nghiệp Long An (DLA) – Khoa Công nghệ Thông tin
- **File Word (`.docx`):** [BaoCao_QuanLy_KhachSan_Homestay.docx](BaoCao_QuanLy_KhachSan_Homestay.docx)
- **File PDF (`.pdf`):** [BaoCao_QuanLy_KhachSan_Homestay.pdf](BaoCao_QuanLy_KhachSan_Homestay.pdf)
- **Tiến độ cập nhật:** Đợt 4/12 – Tổng 16 trang A4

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
  - 1.2. Khảo sát quy trình nghiệp vụ thực tế tại cơ sở lưu trú
  - 1.3. Những khó khăn, hạn chế của phương thức quản lý thủ công
  - 1.4. Khảo sát một số phần mềm và nền tảng hiện có
  - 1.5. Đề xuất giải pháp và phạm vi bài toán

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

Thực tế trên cho thấy việc chuẩn hóa quy trình đặt phòng và quản trị vận hành trên một hệ thống web tập trung là yêu cầu thiết thực. Không chỉ giúp giảm sai sót ở khâu lễ tân, hệ thống còn giúp chủ đầu tư nắm bắt kịp thời công suất phòng từng thời điểm để chủ động điều chỉnh giá cuối tuần hoặc tung chương trình khuyến mãi phù hợp.


## 1.2. Khảo sát quy trình nghiệp vụ thực tế tại cơ sở lưu trú

Để nắm rõ luồng công việc hằng ngày, nhóm đã tìm hiểu quy trình vận hành chuẩn tại một số khách sạn nhỏ và khu homestay. Nhìn chung, vòng đời phục vụ một lượt khách lưu trú trải qua 6 giai đoạn chính, bắt đầu từ khâu thiết lập thông tin phòng cho đến khi khách trả phòng và hoàn tất thanh toán. Chi tiết từng giai đoạn được tổng hợp trong Bảng 1.


**Bảng 1: Tổng hợp các giai đoạn nghiệp vụ tại cơ sở Khách sạn và Homestay**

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

Trước khi xây dựng phương án thiết kế, nhóm đã tìm hiểu và đối chiếu 3 nhóm giải pháp phổ biến trên thị trường gồm: các sàn đặt phòng trung gian OTA (Airbnb, Booking.com), phần mềm quản lý khách sạn chuyên sâu (EzCloud) và phần mềm quản lý cho cơ sở nhỏ (KiotViet Hotel). Kết quả so sánh theo các tiêu chí chính được trình bày tại Bảng 2.


**Bảng 2: So sánh một số nền tảng quản lý, đặt phòng phổ biến với giải pháp đề xuất**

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
